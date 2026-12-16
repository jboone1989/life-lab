"""Adapt a raw neural-TTS run into the R15 deliverable contract.

Reads a raw generation directory (voice-0.wav.. + voice-manifest.json from the
model runner), resamples each segment to 48 kHz mono PCM16 via FFmpeg, re-signs
voice-manifest.json against the final files, copies raw WAVs, and writes
metrics.json. No loudness processing is applied to deliverable WAVs.

Usage:
  python prepare_voice_run.py --raw RAW_DIR --out OUT_DIR
      [--model NAME] [--revision REPO_OR_URL] [--seed S]
      [--control "control instructions"] [--license-src FILE]
"""
from pathlib import Path
import argparse, hashlib, json, platform, shutil, subprocess, sys

def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--raw', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--model', required=True)
    ap.add_argument('--revision', required=True, help='exact upstream repo/URL of weights')
    ap.add_argument('--seed', default=None)
    ap.add_argument('--control', default='')
    ap.add_argument('--weights-sha256', default='')
    ap.add_argument('--license-src', type=Path, default=None)
    a = ap.parse_args()
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        sys.exit('ffmpeg not in PATH')
    raw = a.raw.resolve(); out = a.out.resolve()
    if out.exists() and any(out.iterdir()):
        sys.exit(f'refusing non-empty output dir: {out}')
    manifest = json.loads((raw / 'voice-manifest.json').read_text(encoding='utf-8'))
    if manifest.get('audition'):
        sys.exit('refusing audition-only run; need complete four-scene run')
    (out / 'raw').mkdir(parents=True)
    scenes = []
    for rec in manifest['scenes']:
        i = rec['scene']
        src, dst = raw / f'voice-{i}.wav', out / f'voice-{i}.wav'
        subprocess.run([ffmpeg, '-v', 'error', '-y', '-i', str(src),
                        '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', str(dst)], check=True)
        raw_secs = rec['seconds']
        with __import__('wave').open(str(dst), 'rb') as w:
            secs = w.getnframes() / w.getframerate()
            assert w.getnchannels() == 1 and w.getsampwidth() == 2 and w.getframerate() == 48000
        if abs(secs - raw_secs) > 0.05:
            sys.exit(f'duration drift scene {i}: raw {raw_secs} vs 48k {secs}')
        scenes.append(dict(scene=i, text=rec['text'], seconds=round(secs, 6),
                           sample_rate=48000, sha256=sha256(dst),
                           raw_sha256=rec['sha256'], raw_sample_rate=rec['sample_rate']))
    new_manifest = dict(engine=manifest['engine'], model=a.model, revision=a.revision,
                        seed=a.seed, control=a.control, sid=manifest.get('sid'),
                        speed=manifest.get('speed'), audition=False,
                        scenes=scenes, review='UNREVIEWED')
    (out / 'voice-manifest.json').write_text(
        json.dumps(new_manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for i in range(len(scenes)):
        shutil.copy2(raw / f'voice-{i}.wav', out / 'raw' / f'voice-{i}.wav')
    if a.license_src:
        shutil.copy2(a.license_src, out / 'license.md')
    metrics = dict(model=a.model, revision=a.revision, seed=a.seed, control=a.control,
                   weights_sha256=a.weights_sha256,
                   runner_engine=manifest['engine'],
                   runner_package_version=manifest.get('package_version'),
                   sid=manifest.get('sid'), speed=manifest.get('speed'),
                   hardware=dict(platform=platform.platform(), processor=platform.processor(),
                                 machine=platform.machine(), gpu='Intel Arc Graphics (integrated; CPU inference)'),
                   scenes=[dict(scene=s['scene'], seconds=s['seconds'],
                                elapsed_seconds=rec['elapsed_seconds'],
                                raw_sha256=s['raw_sha256'], processed_sha256=s['sha256'])
                           for s, rec in zip(scenes, manifest['scenes'])],
                   total_seconds=round(sum(s['seconds'] for s in scenes), 3),
                   deliverable='48kHz mono PCM16, resampled from raw; no loudness processing')
    (out / 'metrics.json').write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(dict(out=str(out), scenes=len(scenes),
                          total_seconds=metrics['total_seconds']), ensure_ascii=False))

if __name__ == '__main__':
    main()
