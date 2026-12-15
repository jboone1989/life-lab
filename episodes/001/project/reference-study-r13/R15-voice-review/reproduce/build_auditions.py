"""Build the R15 blind-listening audition set from deliverable voice runs.

Each model block: join the four 48 kHz deliverable WAVs with fixed 0.8 s
silences, then loudness-process the whole block with one identical chain
(gain + true-peak-safe limiter, no speed change) iterated to ~-16 LUFS.
Blocks are then joined with 1.2 s silences into the audition file. Every
applied gain and measured value is reported; nothing is claimed as exact.

Usage:
  python build_auditions.py --out auditions/B.wav --label B \
      --run runs/kokoro-v1.1-zh-sid58 [--run runs/<model> ...]
  python build_auditions.py --out auditions/A.wav --label A \
      --run <baseline-run-dir>
"""
from pathlib import Path
import argparse, json, subprocess, wave, re, sys

FFMPEG = 'ffmpeg'
GAP_BLOCK = 0.8   # seconds between segments inside one model block
GAP_BLOCK_FRAMES = None
GAP_JOIN = 1.2    # seconds between model blocks
TARGET_I = -16.0
CEILING = 0.85    # alimiter sample ceiling (linear), ~-1.4 dBFS, level=disabled

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def measure(path):
    r = sh([FFMPEG, '-v', 'info', '-i', str(path),
            '-af', 'loudnorm=I=-16:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'])
    m = re.search(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr)
    if not m:
        sys.exit(f'loudnorm measure failed for {path}:\n{r.stderr[-800:]}')
    d = json.loads(m.group(0))
    return float(d['input_i']), float(d['input_tp'])

def iterate_block(block_path, out_path):
    gain = TARGET_I - measure(block_path)[0]
    history = []
    for attempt in range(6):
        r = sh([FFMPEG, '-v', 'error', '-y', '-i', str(block_path), '-af',
                f'volume={gain:.2f}dB,alimiter=limit={CEILING}:attack=3:release=80:level=disabled',
                '-c:a', 'pcm_s16le', str(out_path)])
        if r.returncode != 0:
            sys.exit(f'processing failed: {r.stderr[-500:]}')
        i, tp = measure(out_path)
        history.append(dict(gain_db=round(gain, 2), measured_i=round(i, 2),
                            measured_tp=round(tp, 2)))
        if abs(i - TARGET_I) <= 0.5:
            break
        gain += TARGET_I - i
    return history

def concat_run(run_dir, rate=48000):
    files = [Path(run_dir) / f'voice-{i}.wav' for i in range(4)]
    gap = int(rate * GAP_BLOCK)
    silence = b'\x00\x00' * gap
    frames = []
    for f in files:
        with wave.open(str(f), 'rb') as w:
            assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, rate), f
            frames.append(w.readframes(w.getnframes()))
    block = Path(run_dir).parent / f'.block-{Path(run_dir).name}.wav'
    with wave.open(str(block), 'wb') as w:
        w.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
        for k, data in enumerate(frames):
            if k:
                w.writeframes(silence)
            w.writeframes(data)
    return block

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', action='append', required=True)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--label', required=True)
    ap.add_argument('--join-only-first', action='store_true')
    a = ap.parse_args()
    a.out.parent.mkdir(parents=True, exist_ok=True)
    rate = 48000
    join_gap = b'\x00\x00' * int(rate * GAP_JOIN)
    parts, report = [], dict(label=a.label, target_i=TARGET_I, ceiling_linear=CEILING,
                             gap_block_s=GAP_BLOCK, gap_join_s=GAP_JOIN, blocks=[])
    for n, run in enumerate(a.run):
        block = concat_run(run, rate)
        processed = Path(run).parent / f'.proc-{Path(run).name}.wav'
        history = iterate_block(block, processed)
        name = Path(run).name
        report['blocks'].append(dict(run=name, index=n, iterations=history,
                                     final=history[-1]))
        print(f"[{name}] gain={history[-1]['gain_db']}dB -> I={history[-1]['measured_i']} "
              f"TP={history[-1]['measured_tp']} (target {TARGET_I})")
        parts.append(processed)
        block.unlink()
    with wave.open(str(a.out), 'wb') as w:
        w.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
        for n, p in enumerate(parts):
            if n:
                w.writeframes(join_gap)
            with wave.open(str(p), 'rb') as r:
                w.writeframes(r.readframes(r.getnframes()))
            p.unlink()
    fi, ftp = measure(a.out)
    report['file'] = dict(path=str(a.out), measured_i=round(fi, 2), measured_tp=round(ftp, 2))
    (a.out.parent / f'loudness-{a.label}.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report['file'], ensure_ascii=False))

if __name__ == '__main__':
    main()
