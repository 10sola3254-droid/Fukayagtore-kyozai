import pymupdf,json,sys
K4,K5,OUT=sys.argv[1:4]
v4=pymupdf.open(K4); v5=pymupdf.open(K5); q=json.load(open('/home/claude/build/quotes.json'))
FONT='/home/claude/build/BIZUDPGothic-Regular.ttf'; FONTB='/home/claude/build/BIZUDPGothic-Bold.ttf'
pagemap={2:'1-問1',3:'1-問2',4:'1-問3',5:'1-問4',6:'1-問5',8:'2-問2⑴',10:'2-問2⑶',11:'2-問2⑷',
 14:'3-問1',15:'3-問2',16:'3-問3',17:'3-問4',18:'3-問5',20:'4-問1',22:'4-問3',24:'4-問4'}
qlabel={k:k.split('-')[1] for k in pagemap.values()}
L,R,BOT=31.2,564.1,805
S=1.05; GAP=6
NAVY=(0.1216,0.3059,0.4745)
out=pymupdf.open()
def setup(pg):
    pg.insert_font(fontname='bz',fontfile=FONT); pg.insert_font(fontname='bzb',fontfile=FONTB)
def header_bar(pg,y,text):
    r=pymupdf.Rect(L,y,R,y+20); pg.draw_rect(r,color=None,fill=NAVY)
    pg.insert_text((L+8,y+14.5),text,fontname='bzb',fontsize=11,color=(1,1,1))
    return y+24
def place_quotes(pg,y,boxes):
    # two columns
    colw=(R-L-GAP)/2; s=min(S,colw/max(b[3]-b[1] for b in boxes))
    i=0
    while i<len(boxes):
        row=boxes[i:i+2]; h=max((b[4]-b[2])*s for b in row)
        for j,b in enumerate(row):
            n,x0,y0,x1,y1=b; w=(x1-x0)*s; hh=(y1-y0)*s
            x=L+j*(colw+GAP)
            pg.show_pdf_page(pymupdf.Rect(x,y,x+w,y+hh),v5,n,clip=pymupdf.Rect(x0,y0,x1,y1))
        y+=h+GAP; i+=2
    return y
def place_big(pg,y,boxes):
    for b in boxes:
        n,x0,y0,x1,y1=b; s=1.5; w=(x1-x0)*s; x=(L+R)/2-w/2
        pg.show_pdf_page(pymupdf.Rect(x,y,x+w,y+(y1-y0)*s),v5,n,clip=pymupdf.Rect(x0,y0,x1,y1)); y+=(y1-y0)*s+10
    assert y<BOT
def need(boxes):
    colw=(R-L-GAP)/2; s=min(S,colw/max(b[3]-b[1] for b in boxes))
    h=0
    for i in range(0,len(boxes),2): h+=max((b[4]-b[2])*s for b in boxes[i:i+2])+GAP
    return 24+h+8
def bottom(p):
    ys=[b[3] for b in p.get_text('blocks') if b[1]<800]+[g['rect'].y1 for g in p.get_drawings() if g['rect'].y1<800]
    return max(ys)
TITLE='本文を活字で読もう（マーカー＝答えの根拠）'
extra=0
for i in range(len(v4)):
    pn=i+1
    out.insert_pdf(v4,from_page=i,to_page=i); pg=out[-1]; setup(pg)
    if pn==19:  # 大問4の前: 古文の本文と現代語訳
        y=bottom(pg)+12
        y=header_bar(pg,y,'古文の本文と現代語訳（まず全体を読んでから問題へ）')
        clip=pymupdf.Rect(38,139,557,422); s=(R-L)/clip.width
        pg.show_pdf_page(pymupdf.Rect(L,y,R,y+clip.height*s),v5,22,clip=clip)
        assert y+clip.height*s<BOT, y+clip.height*s
    key=pagemap.get(pn)
    if key and q.get(key):
        boxes=q[key]; nd=need(boxes); y=bottom(pg)+12
        if y+nd<BOT:
            y=header_bar(pg,y,TITLE); place_quotes(pg,y,boxes)
        else:
            W_,H_=pg.rect.width,pg.rect.height; np_=out.new_page(width=W_,height=H_); setup(np_)
            np_.show_pdf_page(pymupdf.Rect(0,0,W_,36),v4,1,clip=pymupdf.Rect(0,0,W_,36))
            y=header_bar(np_,48,f'{qlabel[key]} のつづき　'+TITLE); place_big(np_,y+4,boxes); extra+=1
# renumber footers
N=len(out)
for i,pg in enumerate(out):
    if i==0 and False: pass
    ws=[w for w in pg.get_text('words') if w[1]>812 and w[0]>240 and w[2]<360 and (w[4]=='-' or w[4].isdigit())]
    for w in ws: pg.add_redact_annot(pymupdf.Rect(w[:4]))
    if ws: pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    setup(pg)
    t=f'- {i+1} -'; w=pymupdf.get_text_length(t,fontsize=8)
    if not any(w[1]>800 and w[4]=='©' for w in pg.get_text('words')):
        pg.insert_text((L,826.5),'© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます',fontname='bz',fontsize=7,color=(0.35,0.35,0.35))
    pg.insert_text((297.6-w/2,826.5),t,fontname='bz',fontsize=8,color=(0.35,0.35,0.35))
out.subset_fonts(); out.save(OUT,garbage=4,deflate=True,deflate_images=True,deflate_fonts=True)
print('pages',N,'extra',extra)
