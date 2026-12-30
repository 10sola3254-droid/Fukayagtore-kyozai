import pymupdf,io,json,numpy as np
from PIL import Image
N=json.load(open('/home/claude/cz/pg/NAV.json'))['1/soc_mondai.pdf']
d=pymupdf.open('/home/claude/cz/pg/all/chokuzen/1/soc_mondai.pdf'); P={}
def pg(p):
    if p not in P: x=d[p-1].get_images()[0][0]; P[p]=Image.open(io.BytesIO(d.extract_image(x)['image'])).convert('L')
    return P[p]
BOT={}
def bot(p):
    if p not in BOT:
        im=pg(p);w,h=im.size;m=(np.asarray(im)[:,int(w*.03):int(w*.97)]<150).sum(1)>1; r=np.where(m)[0]; r=r[r<h*.99]
        e=r[-1]; 
        while m[e] or m[max(0,e-6):e].any(): e-=1
        BOT[p]=e/h; print(p,round(r[-1]/h,3),'→',round(BOT[p],3))
    return BOT[p]
def cut(p,y0,y1):
    im=pg(p);w,h=im.size;y1=min(y1,bot(p)-.004);a=np.asarray(im)[int(y0*h):int(y1*h)]; m=a<150; c=np.where(m[:,int(w*.02):int(w*.97)].sum(0)>2)[0]; r=np.where(m[:,int(w*.02):int(w*.97)].sum(1)>1)[0]
    x0=max(0,int(w*.02)+c[0]-8);x1=int(w*.02)+c[-1]+10; return im.crop((x0,int(y0*h)+max(0,r[0]-6),x1,int(y0*h)+r[-1]+8))
def st(*a):
    w=max(i.width for i in a);S=Image.new('L',(w,sum(i.height+10 for i in a)),255);y=0
    for i in a: S.paste(i,(0,y));y+=i.height+10
    return S
R={(m[2],m[3]):m for m in N}; O=[m for m in N if m[3]]
def q(da,n):
    m=R[(da,n)];nx=[k for k in N if k[0]==m[0] and k[1]>m[1]+.01]; return cut(m[0],m[1],min([k[1] for k in nx]+[.958]))
def lead(da): m=R[(da,0)];n=R[(da,1)]; return cut(m[0],m[1],n[1])
def save(k,im,w=800):
    im=im.point([min(255,int(255*(i/228)**1.35)) for i in range(256)])
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save('q/%s.jpg'%k,quality=50,optimize=True)
for da,n in [(m[2],m[3]) for m in O]: save('%d%d'%(da,n),q(da,n))
def part(da,n,a,b): i=q(da,n); return i.crop((0,int(i.height*a),i.width,int(i.height*b)))
for da in range(1,7): save('L%d'%da,lead(da))
import glob,os; print(sum(os.path.getsize(f) for f in glob.glob('q/*.jpg'))//1024,{os.path.basename(f):Image.open(f).size for f in sorted(glob.glob('q/*.jpg'))})
im=q(5,6); h=im.height
save('56',im)
