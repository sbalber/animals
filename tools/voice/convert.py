"""Voice conversion after kNN-VC (Baas et al. 2023, MIT): WavLM layer 6 features, nearest-neighbour matching, HiFi-GAN. Pure numpy, own implementation of the inference path."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '12'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '12')
import collections, pickle, sys, zipfile
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.special import erf
M = os.environ['VOICE_MODELS'] + '/'; P = M + 'weights.npz'
KIND = {'FloatStorage': '<f4', 'HalfStorage': '<f2', 'LongStorage': '<i8', 'IntStorage': '<i4', 'DoubleStorage': '<f8', 'BoolStorage': '?'}
def load(path):
    """Tensors from a PyTorch file through a restricted unpickler: nothing outside the list can be created."""
    z = zipfile.ZipFile(path); names = z.namelist(); root = next(n for n in names if n.endswith('data.pkl'))[:-8]
    def rebuild(st, off, size, stride, *a):
        n = 1 + sum((s - 1) * t for s, t in zip(size, stride)) if all(size) else 0
        return np.lib.stride_tricks.as_strided(st[off:off + n], size, [t * st.itemsize for t in stride]).copy()
    ok = {('torch._utils', '_rebuild_tensor_v2'): rebuild, ('torch._utils', '_rebuild_parameter'): lambda d, *a: d, ('collections', 'OrderedDict'): collections.OrderedDict, **{('torch', k): v for k, v in KIND.items()}}
    class U(pickle.Unpickler):
        def find_class(self, m, n):
            if (m, n) not in ok: raise pickle.UnpicklingError('blocked: %s.%s' % (m, n))
            return ok[(m, n)]
        def persistent_load(self, p): return np.frombuffer(z.read(root + 'data/' + p[2]), p[1])
    return U(z.open(root + 'data.pkl')).load()
def pack():
    m = load(M + 'dl/WavLM-Large.pt')['model']; g = load(M + 'dl/hifigan.pt')['generator']
    w = {'w.' + k: v.astype(np.float32) for k, v in m.items() if not (k.startswith('encoder.layers.') and int(k.split('.')[2]) > 5)}
    w |= {'g.' + k: v.astype(np.float32) for k, v in g.items()}
    for k in [k for k in w if k.endswith('weight_g')]:
        v = w.pop(k[:-1] + 'v'); G = w.pop(k); ax = tuple(i for i, s in enumerate(G.shape) if s == 1 and not (v.shape[i] == 1)) if G.size > 1 else tuple(range(v.ndim))
        w[k[:-2]] = v * G / np.sqrt((v ** 2).sum(ax, keepdims=True))
    np.savez(P, **w)
W = {}
def conv(x, w, b=None, stride=1, pad=0, dil=1):
    """x: channels x time, w: out x in x kernel"""
    k = w.shape[2]; x = np.pad(x, ((0, 0), (pad, pad))); v = sliding_window_view(x, (k - 1) * dil + 1, 1)[:, ::stride, ::dil]
    out = []; A = w.reshape(w.shape[0], -1)
    for i in range(0, v.shape[1], 20000): out.append(A @ v[:, i:i + 20000].transpose(0, 2, 1).reshape(A.shape[1], -1))
    y = np.concatenate(out, 1); return y if b is None else y + b[:, None]
def tconv(x, w, b, u):
    """transposed convolution, w: in x out x kernel, padding (k-u)/2"""
    k = w.shape[2]; T = x.shape[1]; o = np.zeros((w.shape[1], (T - 1) * u + k), np.float32)
    for j in range(k): o[:, j:j + (T - 1) * u + 1:u] += w[:, :, j].T @ x
    p = (k - u) // 2; return o[:, p:o.shape[1] - p] + b[:, None]
gelu = lambda x: (.5 * x * (1 + erf(x / np.sqrt(2)))).astype(np.float32)
def norm(x, k): return (x - x.mean(-1, keepdims=True)) / np.sqrt(x.var(-1, keepdims=True) + 1e-5) * W[k + '.weight'] + W[k + '.bias']
def lin(x, k): return x @ W[k + '.weight'].T + W[k + '.bias']
def features(wav):
    """16 kHz mono -> (frames, 1024), 50 frames a second"""
    x = wav[None].astype(np.float32)
    for i, s in enumerate([5, 2, 2, 2, 2, 2, 2]):
        k = f'w.feature_extractor.conv_layers.{i}'; x = gelu(norm(conv(x, W[k + '.0.weight'], stride=s).T, k + '.2.1').T)
    x = lin(norm(x.T, 'w.layer_norm'), 'w.post_extract_proj'); T = len(x); pw, pb = W['w.encoder.pos_conv.0.weight'], W['w.encoder.pos_conv.0.bias']
    c = np.concatenate([conv(x.T[i * 64:(i + 1) * 64], pw[i * 64:(i + 1) * 64], pad=64) for i in range(16)]) + pb[:, None]; x = x + gelu(c[:, :T]).T
    r = np.arange(T)[None] - np.arange(T)[:, None]; a = np.abs(r)
    big = np.minimum(80 + (np.log(np.maximum(a, 1) / 80) / np.log(800 / 80) * 80).astype(int), 159); bias = W['w.encoder.layers.0.self_attn.relative_attention_bias.weight'][np.where(a < 80, a, big) + 160 * (r > 0)].transpose(2, 0, 1)
    H = lambda y: y.reshape(T, 16, 64).transpose(1, 0, 2)
    for i in range(6):
        k = f'w.encoder.layers.{i}.'; y = norm(x, k + 'self_attn_layer_norm'); s = k + 'self_attn.'
        ga, gb = (1 / (1 + np.exp(-lin(H(y), s + 'grep_linear').reshape(16, T, 2, 4).sum(-1)))).transpose(2, 0, 1)[..., None]
        att = H(lin(y, s + 'q_proj')) @ H(lin(y, s + 'k_proj')).transpose(0, 2, 1) / 8 + (ga * (gb * W[s + 'grep_a'][0] - 1) + 2) * bias
        att = np.exp(att - att.max(-1, keepdims=True)); att /= att.sum(-1, keepdims=True)
        x = x + lin((att @ H(lin(y, s + 'v_proj'))).transpose(1, 0, 2).reshape(T, 1024), s + 'out_proj')
        x = x + lin(gelu(lin(norm(x, k + 'final_layer_norm'), k + 'fc1')), k + 'fc2')
    return x.astype(np.float32)
lr = lambda x, s=.1: np.where(x > 0, x, s * x)
def vocode(f):
    x = lin(f, 'g.lin_pre').T; x = conv(x, W['g.conv_pre.weight'], W['g.conv_pre.bias'], pad=3)
    for i, u in enumerate((10, 8, 2, 2)):
        x = tconv(lr(x), W[f'g.ups.{i}.weight'], W[f'g.ups.{i}.bias'], u); s = 0
        for j, k in enumerate((3, 7, 11)):
            y = x
            for n, d in enumerate((1, 3, 5)):
                q = f'g.resblocks.{i * 3 + j}.convs'; z = conv(lr(y), W[f'{q}1.{n}.weight'], W[f'{q}1.{n}.bias'], pad=(k - 1) * d // 2, dil=d)
                y = y + conv(lr(z), W[f'{q}2.{n}.weight'], W[f'{q}2.{n}.bias'], pad=(k - 1) // 2)
            s = s + y
        x = s / 3
    return np.tanh(conv(lr(x, .01), W['g.conv_post.weight'], W['g.conv_post.bias'], pad=3))[0]
def match(q, pool, k=4):
    n = lambda a: a / np.linalg.norm(a, axis=1, keepdims=True); d = n(q) @ n(pool).T; i = np.argpartition(-d, k, 1)[:, :k]; return pool[i].mean(1)
def match_pitch(q, qp, pool, pp, k=8, weight=.02):
    """Like match, but frames of the narrator whose pitch is far from the wanted melody cost more, more neighbours are averaged, and the result is smoothed a little in time. qp and pp are (pitch, periodicity) of every frame."""
    from scipy.ndimage import gaussian_filter1d
    n = lambda a: a / np.linalg.norm(a, axis=1, keepdims=True); d = n(q) @ n(pool).T; v, pv = qp[:, 1] > .75, pp[:, 1] > .75
    if v.sum() > 3:
        l, pl = 12 * np.log2(qp[:, 0]), 12 * np.log2(pp[:, 0]); aim = gaussian_filter1d(np.interp(np.arange(len(l)), np.flatnonzero(v), l[v]), 1.2) - np.median(l[v]) + np.median(pl[pv])
        d = d - np.where(pv[None], np.minimum(np.abs(aim[:, None] - pl[None]), 12) * weight, .03) * v[:, None]
    return gaussian_filter1d(pool[np.argpartition(-d, k, 1)[:, :k]].mean(1), .7, axis=0).astype(np.float32)
def init(): W.update(np.load(P))
if __name__ == '__main__' and sys.argv[1:] == ['pack']: pack()
