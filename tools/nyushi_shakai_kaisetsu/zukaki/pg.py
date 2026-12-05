import fitz,sys,re
d=fitz.open(sys.argv[1])
for i,p in enumerate(d):
    t=p.get_text()
    m=re.search(r'大問\d\s*問\d',t.replace('\n',' '))
    print(i, m.group(0) if m else '-- (続き)', 'bottom=%.0f'%max([b[3] for b in p.get_text('blocks') if b[3]<800] or [0]))
