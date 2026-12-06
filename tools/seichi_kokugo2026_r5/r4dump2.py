import sys, re, r4load
R = r4load.load(sys.argv[1])
for (d, no), q in R.items():
    if d == (sys.argv[2] if len(sys.argv) > 2 else d):
        print(f"■{d} {no} ans={q.get('ans')} | {re.sub('<.*?>','',q.get('theme',''))}")
        for c in q.get('check') or []:
            print('   ', c[0], c[1], re.sub('<.*?>', '', c[2])[:90])
