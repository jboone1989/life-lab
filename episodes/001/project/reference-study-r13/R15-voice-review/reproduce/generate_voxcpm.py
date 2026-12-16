"""Generate the four-segment Mandarin narration with VoxCPM2 Voice Design.

Same run contract as neural_voice.py: reads segments via AST from render.py,
writes voice-0.wav.. voice-3.wav + voice-manifest.json into a NEW output dir.
The voice is an original synthetic voice from a natural-language description;
the seed is fixed. CPU inference; no voice cloning, no cloud calls.

Usage:
  python generate_voxcpm.py --model-dir D:/r15-work/models/VoxCPM2 \
      --out D:/r15-work/gen/voxcpm2-run [--seed 42]
"""
from pathlib import Path
import argparse, ast, hashlib, json, time, importlib.metadata, wave

# ASCII parens per official docs (README_zh example uses "(音色描述)文本");
# full-width （） caused the model to READ the description aloud in 2.0.3.
VOICE_DESC = '(成熟沉稳的中文男声，吐字清晰，语速自然，口语化，像有经验的讲述者)'

def load_segments():
    tree = ast.parse((Path(__file__).resolve().parents[2] / 'render.py').read_text(encoding='utf-8'))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'segments' for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError('No segments in render.py')

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model-dir', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--cfg', type=float, default=2.0)
    p.add_argument('--timesteps', type=int, default=10)
    p.add_argument('--audition', action='store_true', help='First scene only')
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=False)
    import numpy as np
    import soundfile as sf
    import torch
    from voxcpm import VoxCPM
    load0 = time.monotonic()
    model = VoxCPM.from_pretrained(str(a.model_dir.resolve()), load_denoiser=False,
                                   optimize=False, device='cpu')
    load_s = time.monotonic() - load0
    segments = load_segments()
    records = []
    for i, (text, _) in enumerate(segments[:1] if a.audition else segments):
        start = time.monotonic()
        # voxcpm 2.0.3 wheel has no seed kwarg; determinism via global RNG.
        torch.manual_seed(a.seed)
        wav = model.generate(text=f'{VOICE_DESC}{text}', cfg_value=a.cfg,
                             inference_timesteps=a.timesteps)
        samples = np.asarray(wav, dtype=np.float32).reshape(-1)
        if samples.size == 0 or not np.isfinite(samples).all() or np.max(np.abs(samples)) < 1e-4:
            raise RuntimeError(f'Invalid or silent audio for scene {i}')
        peak = float(np.max(np.abs(samples)))
        if peak > .98:
            samples *= .98 / peak
        sr = int(model.tts_model.sample_rate)
        target = a.out / f'voice-{i}.wav'
        sf.write(target, samples, sr, subtype='PCM_16')
        with wave.open(str(target), 'rb') as w:
            secs = w.getnframes() / w.getframerate()
        records.append(dict(scene=i, text=text, seconds=secs, sample_rate=sr,
                            elapsed_seconds=time.monotonic() - start,
                            sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
    meta = dict(engine=f'VoxCPM2/VoxCPM-py {importlib.metadata.version("voxcpm")}',
                model='VoxCPM2', seed=a.seed, control=f'voice_design={VOICE_DESC} '
                f'cfg_value={a.cfg} inference_timesteps={a.timesteps} '
                f'torch.manual_seed({a.seed}) before each segment (voxcpm 2.0.3 wheel '
                f'has no seed kwarg) torch={torch.__version__} device=cpu dtype=bfloat16',
                sid=None, speed=1.0, audition=bool(a.audition),
                revision='https://huggingface.co/openbmb/VoxCPM2',
                model_load_seconds=round(load_s, 3), scenes=records, review='UNREVIEWED')
    (a.out / 'voice-manifest.json').write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(meta, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
