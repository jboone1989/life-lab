"""Generate the four-segment Mandarin narration with Fun-CosyVoice3-0.5B.

Zero-shot synthesis conditioned on a provably legal SYNTHETIC reference
(the Kokoro zm_009 candidate reading scene 0; its transcript is the scene-0
text itself). No real-person audio, no cloud calls. CPU inference.

Requires: repo root on sys.path plus third_party/Matcha-TTS; run with the
dedicated cosyvoice venv.

Usage:
  python generate_cosyvoice3.py --model-dir <Fun-CosyVoice3-0.5B-2512> \
      --ref-wav <kokoro-run>/voice-0.wav --repo-root <CosyVoice checkout> \
      --out D:/r15-work/gen/cosyvoice3-run [--audition]
"""
from pathlib import Path
import argparse, ast, hashlib, json, sys, time, wave

def load_segments():
    tree = ast.parse((Path(__file__).resolve().parents[2] / 'render.py').read_text(encoding='utf-8'))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'segments' for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError('No segments in render.py')

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model-dir', type=Path, required=True)
    p.add_argument('--ref-wav', type=Path, required=True)
    p.add_argument('--repo-root', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--audition', action='store_true', help='First scene only')
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=False)
    sys.path.insert(0, str(a.repo_root))
    sys.path.append(str(a.repo_root / 'third_party' / 'Matcha-TTS'))
    import numpy as np
    import soundfile as sf
    import torch
    from cosyvoice.cli.cosyvoice import AutoModel
    load0 = time.monotonic()
    model = AutoModel(model_dir=str(a.model_dir.resolve()))
    load_s = time.monotonic() - load0
    segments = load_segments()
    ref_wav = str(a.ref_wav.resolve())
    prompt_text = f'You are a helpful assistant.<|endofprompt|>{segments[0][0]}'
    records = []
    for i, (text, _) in enumerate(segments[:1] if a.audition else segments):
        start = time.monotonic()
        chunks = list(model.inference_zero_shot(text, prompt_text, ref_wav, stream=False))
        samples = np.concatenate([np.asarray(j['tts_speech']).reshape(-1) for j in chunks])
        samples = samples.astype(np.float32)
        if samples.size == 0 or not np.isfinite(samples).all() or np.max(np.abs(samples)) < 1e-4:
            raise RuntimeError(f'Invalid or silent audio for scene {i}')
        peak = float(np.max(np.abs(samples)))
        if peak > .98:
            samples *= .98 / peak
        sr = int(model.sample_rate)
        target = a.out / f'voice-{i}.wav'
        sf.write(target, samples, sr, subtype='PCM_16')
        with wave.open(str(target), 'rb') as w:
            secs = w.getnframes() / w.getframerate()
        records.append(dict(scene=i, text=text, seconds=secs, sample_rate=sr,
                            elapsed_seconds=time.monotonic() - start,
                            sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
    meta = dict(engine='Fun-CosyVoice3-0.5B-2512/CosyVoice repo',
                model='Fun-CosyVoice3-0.5B-2512',
                seed=None, control='inference_zero_shot stream=False; synthetic reference '
                f'wav={a.ref_wav.name} (Kokoro zm_009 candidate, scene-0 text as prompt_text); '
                f'torch={torch.__version__} device=cpu',
                sid='zero_shot:kokoro-zm009-ref', speed=1.0, audition=bool(a.audition),
                revision='https://modelscope.cn/models/FunAudioLLM/Fun-CosyVoice3-0.5B-2512',
                model_load_seconds=round(load_s, 3), scenes=records, review='UNREVIEWED')
    (a.out / 'voice-manifest.json').write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(meta, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
