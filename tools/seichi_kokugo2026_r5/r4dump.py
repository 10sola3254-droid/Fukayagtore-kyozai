import sys, re, r4load
R = r4load.load(sys.argv[1])
for (d, no), q in R.items():
    w = ' / '.join(re.findall(r'\[\[(.*?)\]\]', str(q.get('where', ''))))
    print(f"■{d} {no} [{q.get('kind','')}] ans={q.get('ans')}  {q.get('title','')}")
    print('  Q:', re.sub('<.*?>', '', str(q.get('prob','')))[:160])
    for c in q.get('choices', []) or []: print('   ', re.sub('<.*?>', '', c)[:110])
    if w: print('  根拠:', w[:300])
    why = re.sub('<.*?>', '', str(q.get('why', '') or ''))
    if why: print('  why:', why[:250])
