"""Generate the four-segment Mandarin narration with Qwen3-TTS VoiceDesign.

Same run contract as neural_voice.py: AST-reads segments from render.py,
writes voice-0.wav.. + voice-manifest.json into a NEW output dir. The voice
is an original synthetic voice driven by a fixed natural-language instruct;
no voice cloning, no cloud calls. CPU inference (fp32).

Usage:
  python generate_qwen_tts.py --model-dir D:/r15-work/models/Qwen3-TTS-VD \
      --out D:/r15-work/gen/qwen-tts-run [--audition]
"""
from pathlib import Path
import argparse, ast, hashlib, json, time, importlib.metadata, wave

INSTRUCT = '沉稳自然的成年男声，吐字清晰，语速适中，口语化，像有经验的讲述者'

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
    p.add_argument('--audition', action='store_true', help='First scene only')
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=False)
    import numpy as np
    import soundfile as sf
    import torch
    from qwen_tts import Qwen3TTSModel
    load0 = time.monotonic()
    model = Qwen3TTSModel.from_pretrained(str(a.model_dir.resolve()),
                                          dtype=torch.float32, device_map='cpu')
    load_s = time.monotonic() - load0
    segments = load_segments()
    records = []
    for i, (text, _) in enumerate(segments[:1] if a.audition else segments):
        start = time.monotonic()
        wavs, sr = model.generate_voice_design(text=text, instruct=INSTRUCT, language='Chinese')
        samples = np.asarray(wavs[0], dtype=np.float32).reshape(-1)
        if samples.size == 0 or not np.isfinite(samples).all() or np.max(np.abs(samples)) < 1e-4:
            raise RuntimeError(f'Invalid or silent audio for scene {i}')
        peak = float(np.max(np.abs(samples)))
        if peak > .98:
            samples *= .98 / peak
        target = a.out / f'voice-{i}.wav'
        sf.write(target, samples, int(sr), subtype='PCM_16')
        with wave.open(str(target), 'rb') as w:
            secs = w.getnframes() / w.getframerate()
        records.append(dict(scene=i, text=text, seconds=secs, sample_rate=int(sr),
                            elapsed_seconds=time.monotonic() - start,
                            sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
    meta = dict(engine=f'Qwen3-TTS/{importlib.metadata.version("qwen-tts")}',
                model='Qwen3-TTS-12Hz-1.7B-VoiceDesign',
                seed=None, control=f'instruct={INSTRUCT} language=Chinese dtype=float32 device=cpu',
                sid=None, speed=1.0, audition=bool(a.audition),
                revision='https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',
                model_load_seconds=round(load_s, 3), scenes=records, review='UNREVIEWED')
    (a.out / 'voice-manifest.json').write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(meta, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
