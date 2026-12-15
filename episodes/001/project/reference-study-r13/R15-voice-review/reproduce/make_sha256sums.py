"""Walk the R15-voice-review deliverable tree and emit SHA256SUMS.

Usage: python make_sha256sums.py [--root R15-voice-review]
Skips .incomplete files. Paths are repo-relative POSIX style.
"""
from pathlib import Path
import argparse, hashlib

def digest(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    a = ap.parse_args()
    lines = []
    for p in sorted(a.root.rglob('*')):
        if p.is_file() and not p.name.endswith('.incomplete') and p.name != 'SHA256SUMS':
            rel = p.relative_to(a.root.parent).as_posix()
            lines.append(f'{digest(p)}  {rel}')
    out = a.root / 'SHA256SUMS'
    out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f'{len(lines)} files hashed -> {out}')

if __name__ == '__main__':
    main()
