"""Offline integrity check; stdlib only. Does not publish or contact platforms."""
from pathlib import Path
import hashlib,json,re,sys
p=Path(__file__).resolve().parent
m=json.loads((p/'publish-manifest.json').read_text('utf-8'))
for asset in m['assets']:
    file=p/asset['path']; assert file.is_file(), file
    assert hashlib.sha256(file.read_bytes()).hexdigest()==asset['sha256'], file
    assert file.stat().st_size==asset['size_bytes'], file
for target in m['targets']:
    file=p/target['input']; content=file.read_text('utf-8')
    assert content.startswith('---\n'), file
    _,fm,body=content.split('---\n',2)
    assert 'title: '+target['title'] in fm and 'cover_image: '+target['cover'] in fm
    assert (p/target['cover']).is_file()
    assert not re.search(r'^# ',body,re.M), 'duplicate H1'
    assert not re.search(r'XIMGPH_|WECHATIMGPH_',body), 'Unexpected placeholder'
    images=re.findall(r'!\[([^\]]*)\]\(([^)]+)\)',body)
    assert [x[1] for x in images]==[x['path'] for x in target['body_images']], 'Image order mismatch'
    assert all((p/x[1]).is_file() for x in images)
    assert len(re.findall(r'^- \[S\d\d\]',body,re.M))==target['reference_count']
    assert len(set(re.findall(r'https?://[^\s)]+',body)))==13
    assert '30天行动记录' in body and '尚无直接效果检验' in body
    assert hashlib.sha256(file.read_bytes()).hexdigest()==target['sha256'], 'Article modified'
    print(f"PASS {target['platform']}: {len(images)} body images + 1 cover; 13 source URLs; metadata and file integrity")
print(f"PASS {len(m['assets'])} assets; offline only, not actual Baoyu render or platform draft")
