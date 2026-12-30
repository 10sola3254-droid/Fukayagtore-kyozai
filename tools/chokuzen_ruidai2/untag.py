import pymupdf,sys,os,subprocess
def run(s,o):
    d=pymupdf.open(s);c=d.pdf_catalog()
    for k in('StructTreeRoot','MarkInfo'): d.xref_set_key(c,k,'null')
    for p in d: d.xref_set_key(p.xref,'StructParents','null')
    d.save(o+'.t',garbage=3);subprocess.run(['qpdf','--object-streams=generate','--compress-streams=y','--recompress-flate','--compression-level=9',o+'.t',o]);os.remove(o+'.t')
    a,b=pymupdf.open(s),pymupdf.open(o);assert len(a)==len(b)
    for p,q in zip(a,b):
        assert p.get_text()==q.get_text() and p.rect==q.rect and p.get_pixmap(dpi=40).samples==q.get_pixmap(dpi=40).samples
    print(s,os.path.getsize(s)//1024,'→',os.path.getsize(o)//1024)
run(sys.argv[1],sys.argv[2])
