"""Hebrew speech from hand-written phonemes with the BlueTTS v2 bundle (MIT)."""
import json, os, numpy as np, onnxruntime as ort
V = os.environ['VOICE_MODELS'] + '/v2/'; o = ort.SessionOptions(); o.intra_op_num_threads = 4
S = {n: ort.InferenceSession(V + n + '.onnx', o, providers=['CPUExecutionProvider']) for n in ('duration_predictor', 'text_encoder', 'vector_estimator', 'vocoder')}
IDS = json.load(open(os.environ['VOICE_MODELS'] + '/vocab.json'))['char_to_id']
def voice(n): v = json.load(open(f'{V}voices/{n}.json')); return [np.array(v[k]['data'], np.float32).reshape(v[k]['dims']) for k in ('style_ttl', 'style_dp')]
def say(ph, st, speed=1., steps=16, cfg=4., seed=1):
    bad = {c for c in ph if c not in IDS}; assert not bad, bad
    rng = np.random.default_rng(seed); ids = np.array([[IDS[c] for c in ph]]); m = np.ones((1, 1, ids.shape[1]), np.float32); ttl, dp = st
    d = float(S['duration_predictor'].run(None, dict(text_ids=ids, style_dp=dp, text_mask=m))[0].reshape(-1)[0]) / speed
    emb = S['text_encoder'].run(None, dict(text_ids=ids, style_ttl=ttl, text_mask=m))[0]
    T = int(np.ceil(d * 44100 / 3072)); x = rng.standard_normal((1, 144, T)).astype(np.float32); lm = np.ones((1, 1, T), np.float32)
    for i in range(steps): x = S['vector_estimator'].run(None, dict(noisy_latent=x, text_emb=emb, style_ttl=ttl, latent_mask=lm, text_mask=m, current_step=np.array([i], np.float32), total_step=np.array([steps], np.float32), cfg_scale=np.array([cfg], np.float32)))[0]
    w = S['vocoder'].run(None, dict(latent=x))[0].reshape(-1); return w[3072:-3072] if len(w) > 9000 else w
