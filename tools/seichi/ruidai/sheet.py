import sys, glob, subprocess, os
from PIL import Image
pdf = sys.argv[1]; d = "/tmp/sh"; os.makedirs(d, exist_ok=True)
for f in glob.glob(d + "/*"): os.remove(f)
subprocess.run(["pdftoppm", "-r", "55", "-png", pdf, d + "/p"])
fs = sorted(glob.glob(d + "/p*.png")); ims = [Image.open(f) for f in fs]
w, h = ims[0].size
for k in range(0, len(ims), 6):
    g = Image.new("RGB", (w * 3, h * 2), "white")
    for i, im in enumerate(ims[k:k + 6]): g.paste(im, ((i % 3) * w, (i // 3) * h))
    g.save(f"/tmp/sheet{k // 6}.png")
print(len(ims), "pages")
