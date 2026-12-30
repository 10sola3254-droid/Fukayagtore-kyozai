import sys,fitz,os,subprocess,re
fitz.TOOLS.mupdf_display_errors(False)
for f in sys.argv[1:]:
    o='op/'+os.path.basename(f); os.makedirs('op',exist_ok=True)
    d=fitz.open(f); d.set_metadata({}); 
    d.xref_set_key(d.pdf_catalog(),'StructTreeRoot','null'); d.xref_set_key(d.pdf_catalog(),'MarkInfo','null')
    d.save('/tmp/a.pdf',garbage=4,deflate=True,deflate_fonts=True)
    subprocess.run(['qpdf','--object-streams=generate','--recompress-flate','--compression-level=9','/tmp/a.pdf',o])
    x=re.sub(r'\s+',' ',''.join(p.get_text() for p in fitz.open(o))); y=re.sub(r'\s+',' ',''.join(p.get_text() for p in fitz.open(f)))
    print(os.path.basename(f),d.page_count,'p',os.path.getsize(f),'→',os.path.getsize(o),x==y, '埼玉' in x)
