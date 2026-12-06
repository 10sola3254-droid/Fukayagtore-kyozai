# ページごとに、どの問題のページか（見出しがないページ＝前の問題のつづき）を出す
import sys, subprocess, re
pdf = sys.argv[1]
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
for i in range(1, n + 1):
    t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", pdf, "-"], capture_output=True, text=True).stdout
    m = re.search(r"中3 数学\s+(.*)", t)
    print(i, m.group(1).strip()[:50] if m else "（つづき）" if i > 1 else "表紙")
