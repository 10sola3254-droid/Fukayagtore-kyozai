import pikepdf,io,sys,zlib,collections
import numpy as np
from PIL import Image
def go(src,dst,T=205,img=1):
    p=pikepdf.open(src);c=collections.Counter()
    for o in p.objects:
        if img and isinstance(o,pikepdf.Stream) and o.get('/Subtype')=='/Image':
            im=pikepdf.PdfImage(o).as_pil_image().convert('L')
            b=im.point(lambda v:255 if v>T else 0).convert('1')
            if (np.asarray(b)==0).mean()>.15: c['gray']+=1;continue   # あみかけの図は、灰色のまま残す
            # 1ストリップで取り出す
            f=io.BytesIO();b.save(f,'TIFF',compression='group4',strip_size=b.width*b.height);t=Image.open(io.BytesIO(f.getvalue()));off=t.tag_v2[273];ln=t.tag_v2[279];assert len(off)==1,len(off)
            raw=f.getvalue()[off[0]:off[0]+ln[0]];ph=t.tag_v2[262]
            o.write(raw,filter=pikepdf.Name('/CCITTFaxDecode'),decode_parms=pikepdf.Dictionary(K=-1,Columns=b.width,Rows=b.height,BlackIs1=(ph==0) and False or ph==1))
            o.ColorSpace=pikepdf.Name('/DeviceGray');o.BitsPerComponent=1
            for k in('/SMask','/Decode','/Interpolate'):
                if k in o: del o[k]
            c['im']+=len(raw)
    import re
    R=lambda n:lambda m:(lambda v:(b'0' if v in(b'-0',b'') else v))(re.sub(rb'^(-?)0\.',rb'\1.',(b'%.*f'%(n,float(m[0])))).rstrip(b'0').rstrip(b'.') if n else b'%d'%round(float(m[0])))
    for o in p.objects:
        if isinstance(o,pikepdf.Stream) and '/Length1' not in o and o.get('/Subtype') in(None,'/Form') and o.get('/Type') in(None,'/XObject'):
            b=o.read_bytes()
            if b'beginbfchar' in b or b'begincmap' in b or b[:4]==b'%!PS' or b[:4]==b'\0\1\0\0': continue
            g=b' d1\n' in b[:80] or b' d1' in b[:80]
            if not g and not re.match(rb'[\s\d.\-/a-zA-Z]',b): continue
            n=re.sub(rb'(?<![\w.#(])-?\d*\.\d+(?![\w.])',R(0) if g else R(3),b) if (g or b'<' in b or b' re' in b or b' l' in b) else b
            if not g: # 小さい倍率は細かいまま
                L0=b.split(b'\n');L1=n.split(b'\n')
                if len(L0)==len(L1): n=b'\n'.join(a if a.endswith(b' cm') or a.endswith(b' Tm') else c_ for a,c_ in zip(L0,L1))
            c['s0']+=len(b);c['s1']+=len(n);o.write(n)
    p.remove_unreferenced_resources();p.save(dst,compress_streams=True,recompress_flate=True,object_stream_mode=pikepdf.ObjectStreamMode.generate)
    print(c)
pikepdf.settings.set_flate_compression_level(9)
if __name__=='__main__': go(sys.argv[1],sys.argv[2],img=len(sys.argv)<4)
