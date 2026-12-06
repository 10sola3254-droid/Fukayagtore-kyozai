# 図の確認用：python3 gallery.py module func1 func2 ... → /tmp/gal.png
import sys, os, subprocess, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "r4"))
mod = importlib.import_module(sys.argv[1])
h = ""
for spec in sys.argv[2:]:
    svg = eval("mod." + spec if "(" in spec else f"mod.{spec}()")
    h += f'<div style="display:inline-block;border:1px solid #ccc;margin:4px;vertical-align:top">{svg}<div style="font-size:10px">{spec}</div></div>'
links = '<link rel="stylesheet" href="file:///home/claude/fnt/node_modules/@fontsource/biz-udpgothic/400.css"><link rel="stylesheet" href="file:///home/claude/fnt/node_modules/@fontsource/biz-udpgothic/700.css">'
open("/tmp/gal.html", "w").write(f"<html><head>{links}</head><body style='margin:0;width:1100px'>{h}</body></html>")
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--allow-file-access-from-files", "--virtual-time-budget=5000",
                "--window-size=1100,1400", "--screenshot=/tmp/gal.png", "file:///tmp/gal.html"], capture_output=True)
