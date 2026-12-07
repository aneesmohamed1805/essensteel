"""Recover the exact public documents and original Essen photographs once."""
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen
import fitz

base = Path(__file__).parent
manifest = json.loads((base / 'content/recovered-assets.json').read_text())
records = []
for item in manifest['documents'] + manifest['images']:
    path = base / item['destination']
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        request = Request(item['source'], headers={'User-Agent': 'Mozilla/5.0 EssenSteelWebsiteMigration'})
        with urlopen(request, timeout=90) as response:
            data = response.read()
        if path.suffix == '.pdf' and not data.startswith(b'%PDF'):
            raise ValueError('Expected PDF: ' + item['id'])
        path.write_bytes(data)
    data = path.read_bytes()
    record = dict(item, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    if path.suffix == '.pdf':
        pdf = fitz.open(path)
        record['pages'] = len(pdf)
        thumb = base / 'public/assets/documents' / (item['id'] + '.webp')
        thumb.parent.mkdir(parents=True, exist_ok=True)
        from PIL import Image
        cover_page = 1 if item['id'] == 'uk-cares' else 0
        pix = pdf[cover_page].get_pixmap(matrix=fitz.Matrix(1,1), alpha=False)
        Image.frombytes('RGB', (pix.width,pix.height), pix.samples).save(thumb, 'WEBP', quality=85)
    else:
        from PIL import Image
        with Image.open(path) as image:
            record['width'],record['height'] = image.size
    records.append(record)
(base / 'content/recovery-receipts.json').write_text(json.dumps(records, indent=2))
print('Recovered', len(records), 'assets without changing document contents')
