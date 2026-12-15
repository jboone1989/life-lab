"""Extract reusable, transparent props from the editable A02 source.
All coordinates remain in the original viewBox in SVG; PNGs are cropped for placement.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import copy, io, json
from PIL import Image
import cairosvg
P=Path(__file__).resolve().parent
NS='http://www.w3.org/2000/svg';ET.register_namespace('',NS)
source=ET.parse(P/'A02-study.svg').getroot()
ids=['window','wall-clock','wall-art','plant','chair','character','lamp','books','notebook','laptop','mug']
out=P/'layers';out.mkdir(exist_ok=True)
meta={}
for id in ids:
    elem=next(e for e in source if e.get('id')==id)
    root=ET.Element(f'{{{NS}}}svg',{k:source.get(k) for k in ('width','height','viewBox')})
    root.append(copy.deepcopy(source.find(f'{{{NS}}}defs')));root.append(copy.deepcopy(elem))
    data=ET.tostring(root,encoding='utf-8')
    (out/f'{id}.svg').write_bytes(data)
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data))).convert('RGBA');bbox=im.getbbox();assert bbox,id
    im.crop(bbox).save(out/f'{id}.png')
    meta[id]={'svg':f'layers/{id}.svg','png':f'layers/{id}.png','source_bounds':list(bbox),'size':list(im.crop(bbox).size)}
(out/'index.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
