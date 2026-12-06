import pymupdf, io, sys
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
d=pymupdf.open(src); wmax={}
for p in d:
  for inf in p.get_image_info(xrefs=True):
    x=inf['xref']
    if x: wmax[x]=max(wmax.get(x,0), inf['bbox'][2]-inf['bbox'][0])
n=0
for x,wpt in wmax.items():
  info=d.extract_image(x); W=info['width']; tw=int(wpt*260/72)
  if W<=tw*1.15 or d.xref_get_key(x,'SMask')[0]!='null': continue
  I=Image.open(io.BytesIO(info['image'])).convert('RGB')
  I=I.resize((tw,int(I.height*tw/W)),Image.LANCZOS)
  b=io.BytesIO(); I.save(b,'JPEG',quality=82,optimize=True)
  d.update_stream(x,b.getvalue(),compress=False)
  d.xref_set_key(x,'Filter','/DCTDecode'); d.xref_set_key(x,'DecodeParms','null')
  d.xref_set_key(x,'Width',str(I.width)); d.xref_set_key(x,'Height',str(I.height))
  d.xref_set_key(x,'ColorSpace','/DeviceRGB'); d.xref_set_key(x,'BitsPerComponent','8'); n+=1
print('shrunk',n,'of',len(wmax))
d.save(dst,garbage=4,deflate=True)
