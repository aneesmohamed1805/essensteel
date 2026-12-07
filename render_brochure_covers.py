"""Render the front (right-hand) panel of the eight supplied cover spreads."""
from pathlib import Path
import hashlib,json
import fitz
from PIL import Image

root=Path(__file__).parent
documents=json.loads((root/'content/client-documents.json').read_text())
records=[]
for item in documents:
    if item['category']!='brochures':continue
    source=root/'public/documents'/(item['id']+'.pdf')
    before=hashlib.sha256(source.read_bytes()).hexdigest()
    doc=fitz.open(source);page=doc[0];rect=page.rect
    if rect.width<rect.height:raise ValueError('Expected a front/back cover spread: '+item['id'])
    clip=fitz.Rect(rect.x0+rect.width/2,rect.y0,rect.x1,rect.y1)
    pix=page.get_pixmap(matrix=fitz.Matrix(1.2,1.2),clip=clip,alpha=False)
    output=root/'public/assets/documents'/(item['id']+'.webp')
    Image.frombytes('RGB',(pix.width,pix.height),pix.samples).save(output,'WEBP',quality=91)
    assert hashlib.sha256(source.read_bytes()).hexdigest()==before
    records.append(dict(id=item['id'],source=source.name,thumbnail='/assets/documents/'+item['id']+'.webp',clip=list(clip),rule='Right half of page 1, at the centre fold; PDF unchanged',pdf_sha256=before,width=pix.width,height=pix.height))
(root/'content/brochure-thumbnail-register.json').write_text(json.dumps(records,indent=2))
print('Rendered',len(records),'front-cover thumbnails; all original PDFs unchanged.')
