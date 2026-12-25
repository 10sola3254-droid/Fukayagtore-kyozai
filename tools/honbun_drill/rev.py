import json,subprocess,sys,re
def load(i):
    return json.loads(subprocess.check_output(["node","-e","global.window={};require(process.argv[1]);console.log(JSON.stringify(window.DRILL[process.argv[2]]))","../../public/drill/data/%s.js"%i,i]))
T=lambda h: re.sub(r"<[^>]+>"," ",h).replace("  "," ").strip()
ids=sys.argv[1].split(","); types=sys.argv[2] if len(sys.argv)>2 else ""
for i in ids:
    D=load(i); print("#",i,D["title"])
    for q in D["qs"]:
        if types and q["tag"] not in types: continue
        if q.get("type")=="order": print(f' {q["d"]} {q["no"]} ORD [{q["pre"]}] {" / ".join(q["words"])} [{q["post"]}]  ‖ {T(q["q"])[:70]}')
        else: print(f' {q["d"]} {q["no"]} {T(q["q"])[:150]} ‖ {" | ".join(q["ch"])}')
    if not types:
        for w in D["words"]:
            print("  W",w["t"],w.get("e") or w["q"],"|",w.get("k",""),"|",w["m"][:40],"|",T(w["ex"])[:60])
