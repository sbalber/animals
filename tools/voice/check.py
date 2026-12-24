"""Objective checks for generated speech: what a recogniser hears (Whisper turbo), and how close the voice is to a reference (speaker embedding)."""
import base64, os, numpy as np, onnxruntime as ort
from numpy.lib.stride_tricks import sliding_window_view
A = os.environ['VOICE_MODELS'] + '/asr/'; o = ort.SessionOptions(); o.intra_op_num_threads = 4
def mels(n, sr, nfft, lo, hi, slaney):
    if slaney: f2m = lambda f: np.where(f < 1000, f * 3 / 200, 15 + np.log(np.maximum(f, 1) / 1000) / (np.log(6.4) / 27)); m2f = lambda m: np.where(m < 15, m * 200 / 3, 1000 * np.exp((m - 15) * np.log(6.4) / 27))
    else: f2m = lambda f: 1127 * np.log(1 + f / 700); m2f = lambda m: 700 * (np.exp(m / 1127) - 1)
    f = np.fft.rfftfreq(nfft, 1 / sr); m = np.linspace(f2m(np.float64(lo)), f2m(np.float64(hi)), n + 2)
    x, p = (f, m2f(m)) if slaney else (f2m(f), m)
    fb = np.maximum(0, np.minimum((x - p[:-2, None]) / (p[1:-1] - p[:-2])[:, None], (p[2:, None] - x) / (p[2:] - p[1:-1])[:, None]))
    return fb * (2 / (p[2:] - p[:-2]))[:, None] if slaney else fb
_a = {}
def hear(x):
    """16 kHz mono up to 30 s -> Hebrew text"""
    if 'e' not in _a:
        _a['e'] = ort.InferenceSession(A + 'turbo-encoder.int8.onnx', o, providers=['CPUExecutionProvider']); _a['d'] = ort.InferenceSession(A + 'turbo-decoder.int8.onnx', o, providers=['CPUExecutionProvider'])
        _a['t'] = {int(l.rsplit(' ', 1)[1]): base64.b64decode(l.rsplit(' ', 1)[0]) for l in open(A + 'turbo-tokens.txt').read().splitlines() if l}
    e, d = _a['e'], _a['d']; M = e.get_modelmeta().custom_metadata_map
    y = np.pad(x[:480000], (0, 480000 - min(len(x), 480000))); s = np.abs(np.fft.rfft(sliding_window_view(np.pad(y, 200, 'reflect'), 400)[::160][:3000] * np.hanning(401)[:400])) ** 2
    l = np.log10(np.maximum(s @ mels(128, 16000, 400, 0, 8000, True).T, 1e-10)); l = ((np.maximum(l, l.max() - 8) + 4) / 4).T[None].astype(np.float32)
    ck, cv = e.run(None, {e.get_inputs()[0].name: l}); lang = dict(zip(M['all_language_codes'].split(','), map(int, M['all_language_tokens'].split(','))))['he']
    toks = [int(M['sot']), lang, int(M['transcribe']), int(M['no_timestamps'])]; sh = [i.shape for i in d.get_inputs()]; L = int(M['n_text_layer']); C = int(M['n_text_ctx']); D = int(M['n_text_state'])
    k = v = np.zeros((L, 1, C, D), np.float32); inp = np.array([toks], np.int64); off = 0; out = []; names = [i.name for i in d.get_inputs()]
    while len(out) < 200:
        g, k, v = d.run(None, dict(zip(names, (inp, k, v, ck, cv, np.array([off], np.int64))))); off += inp.shape[1]; q = g[0, -1].copy(); q[int(M['eot']) + 1:] = -1e9
        if len(out) > 3:
            for i in range(len(out) - 3):  # stops loops
                if out[i:i + 3] == out[-3:]: q[out[i + 3]] = -1e9
        n = int(q.argmax())
        if n == int(M['eot']): break
        out.append(n); inp = np.array([[n]], np.int64)
    return b''.join(_a['t'].get(n, b'') for n in out).decode('utf8', 'replace').strip()
def speaker(x):
    if 's' not in _a: _a['s'] = ort.InferenceSession(A + 'spk.onnx', o, providers=['CPUExecutionProvider'])
    f = sliding_window_view(x * 32768, 400)[::160]; f = f - f.mean(1, keepdims=True); f = np.concatenate([f[:, :1] * .03, f[:, 1:] - .97 * f[:, :-1]], 1) * np.hanning(400) ** .85
    b = np.log(np.maximum(np.abs(np.fft.rfft(f, 512)) ** 2 @ mels(80, 16000, 512, 20, 8000, False).T, 1.2e-7)); b = b[b.mean(1) > np.percentile(b.mean(1), 15)]; b -= b.mean(0)
    z = _a['s'].run(None, {_a['s'].get_inputs()[0].name: b[None].astype(np.float32)})[0].reshape(-1); return z / np.linalg.norm(z)
