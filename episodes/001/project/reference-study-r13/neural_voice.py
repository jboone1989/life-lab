"""Generate candidate Mandarin narration for R13; no cloud calls, no voice cloning.
Use the official sherpa-onnx Kokoro v1.1 multilingual package on CPU.
"""
from pathlib import Path
import argparse, ast, hashlib, json, time, importlib.metadata

P = Path(__file__).resolve().parent


def load_segments():
    tree = ast.parse((P / 'render.py').read_text(encoding='utf-8'))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'segments' for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError('No segments in render.py')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--model-dir', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--sid', type=int, required=True, choices=range(3,103), metavar='3..102')
    p.add_argument('--speed', type=float, default=1.0)
    p.add_argument('--threads', type=int, default=4)
    p.add_argument('--audition', action='store_true', help='First scene only, no full-render manifest')
    a = p.parse_args()
    if not .7 <= a.speed <= 1.3 or a.threads < 1:
        p.error('speed must be .7..1.3; threads must be positive')
    root = a.model_dir.resolve()
    files = ['model.onnx','voices.bin','tokens.txt','lexicon-us-en.txt','lexicon-zh.txt']
    for name in files:
        if not (root / name).is_file():
            p.error(f'Missing model component: {root/name}')
    if not (root / 'espeak-ng-data').is_dir():
        p.error('Missing espeak-ng-data')
    import sherpa_onnx
    import soundfile as sf
    import numpy as np
    config = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(
            model=str(root/'model.onnx'), voices=str(root/'voices.bin'),
            tokens=str(root/'tokens.txt'), data_dir=str(root/'espeak-ng-data'),
            lexicon=','.join(str(root/f) for f in ['lexicon-us-en.txt','lexicon-zh.txt'])),
        num_threads=a.threads, provider='cpu'))
    if not config.validate():
        raise RuntimeError('Invalid Kokoro config')
    tts = sherpa_onnx.OfflineTts(config)
    segments = load_segments()
    a.out.mkdir(parents=True, exist_ok=False)  # No mixing runs or stale audio.
    records = []
    for i,(text,_) in enumerate(segments[:1] if a.audition else segments):
        start = time.monotonic()
        audio = tts.generate(text=text, sid=a.sid, speed=a.speed)
        samples = np.asarray(audio.samples, dtype=np.float32)
        if samples.ndim != 1 or not samples.size or not np.isfinite(samples).all() or np.max(np.abs(samples)) < 1e-4:
            raise RuntimeError(f'Invalid or silent audio for scene {i}')
        # Preserve timing; only avoid digital overload. Full mix loudness is measured later.
        peak = float(np.max(np.abs(samples)))
        if peak > .98:
            samples *= .98/peak
        target = a.out / f'voice-{i}.wav'
        sf.write(target, samples, audio.sample_rate, subtype='PCM_16')
        records.append(dict(scene=i, text=text, seconds=len(samples)/audio.sample_rate,
                            sample_rate=audio.sample_rate, elapsed_seconds=time.monotonic()-start,
                            sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
    meta = dict(engine='sherpa-onnx/Kokoro-v1.1', sid=a.sid, speed=a.speed,
                package_version=importlib.metadata.version('sherpa-onnx'), audition=a.audition,
                model_sha256=hashlib.file_digest((root/'model.onnx').open('rb'),'sha256').hexdigest(),
                voices_sha256=hashlib.file_digest((root/'voices.bin').open('rb'),'sha256').hexdigest(),
                scenes=records, review='UNREVIEWED')
    (a.out/'voice-manifest.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(meta,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
