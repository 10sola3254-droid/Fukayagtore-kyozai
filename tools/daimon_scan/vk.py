import sys,subprocess,os,tempfile
import pymupdf as fitz
doc=fitz.open(sys.argv[1])
for i,p in enumerate(doc):
    z=200/72; pix=p.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY)
    f=tempfile.mktemp(suffix='.png'); pix.save(f)
    t=subprocess.run(['tesseract',f,'-','-l','jpn_vert','--psm','5'],capture_output=True,text=True).stdout
    os.remove(f)
    for l in t.splitlines():
        s=l.replace(' ','')
        if any(k in s for k in ('後の問','問いに答','各問','答えよ','三|','【三','｜三','三】')): print(i+1,s)
