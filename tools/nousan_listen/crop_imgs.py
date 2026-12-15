import sys, subprocess
from PIL import Image, ImageOps
M="/home/claude/fukayagtore-kyozai/public/materials/nousan-%s-eigo-mondai.pdf"
C=[("2023-1",2,"no7",505,620),("2023-1",2,"no8",680,800),
   ("2024-1",2,"no6",368,472),("2024-1",2,"no8",690,820),
   ("2024-2",2,"no6",370,490),("2024-2",2,"no7",555,675),
   ("2025-1",2,"no6",348,472),("2025-1",2,"no8",650,775),
   ("2025-2",2,"no5",205,330),("2025-2",2,"no8",640,765),
   ("2026-1",1,"no4",722,842),("2026-1",2,"no5",205,333)]
S=200/80
for s,p,n,y0,y1 in C:
    out=f"/home/claude/nl/pages/{s}-{p}-200"
    import os
    if not os.path.exists(out+".png"):
        subprocess.run(["pdftoppm","-r","200","-f",str(p),"-l",str(p),"-png","-singlefile",M%s,out],check=True)
    im=Image.open(out+".png").convert("RGB")
    w=im.width
    c=im.crop((int(82*S),int(y0*S),int(580*S),int(y1*S)))
    g=ImageOps.autocontrast(c,cutoff=(2,1)).point(lambda v: 255 if v>205 else int(v*255/205))
    g.save(f"/home/claude/nl/img/nousan-{s}-eigo-{n}.jpg",quality=85)
    print(s,n,g.size)
