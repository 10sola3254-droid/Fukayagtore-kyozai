# -*- coding: utf-8 -*-
"""農三（東京農業大学第三高校）英語 大問1・2 リスニングページ（音声つき）を作る。

放送文は未公表のため、data/{年}-{回}.txt に「問題・公式の答えに合わせて作った練習用の英文」を書き、
Kokoro（オフラインのAI音声）で mp3 を作り、公立入試の listen/nyushi-2026-eigo.html と同じ形のページを作る。

  python3 tools/nousan_listen/build.py 2026-1          # 1冊
  python3 tools/nousan_listen/build.py all             # 7冊
  python3 tools/nousan_listen/build.py 2026-1 --no-audio   # ページだけ（times は前回の json を使う）

音声モデル（~350MB）は KOKORO_DIR（既定 /home/claude/tts）に置く：
  pip install kokoro-onnx soundfile
  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
"""
import html, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
LISTEN = os.path.join(ROOT, "public", "listen")
AUDIO = os.path.join(LISTEN, "audio")
IMGSRC = os.path.join(HERE, "imgs")
KDIR = os.environ.get("KOKORO_DIR", "/home/claude/tts")
SETS = ["2023-1", "2024-1", "2024-2", "2025-1", "2025-2", "2026-1", "2026-2"]
VOICES = {"M1": "am_michael", "M2": "am_fenrir", "F1": "af_heart", "F2": "af_bella", "N": "af_sarah"}
SPEED = 0.92
CIR = "①②③④"
NUMW = ["", "one", "two", "three", "four"]
E = html.escape


# ---------- データを読む ----------
def parse(path):
    S = {"items": [], "spk": {}}
    it = None
    qq = None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if not line.strip():
            continue
        if line.startswith("#SET"):
            _, sid, title = line.split(" ", 2)
            S["id"], S["title"] = sid, title.strip()
            continue
        if line.startswith("#SPK"):
            for kv in line.split()[1:]:
                k, v = kv.split("=")
                S["spk"][k] = v
            continue
        if line.startswith("@ITEM"):
            p = line.split()
            it = {"n": int(p[1]), "kind": p[2], "sub": " ".join(p[3:]), "turns": [], "qs": []}
            S["items"].append(it)
            qq = None
            continue
        m = re.match(r"^(Q|C|A|IMG|E|TRAP|INTRO|QQ|QC|QIMG|QA|QE|QT):\s?(.*)$", line)
        if m:
            k, v = m.group(1), m.group(2).strip()
            if k == "Q":
                en, jp = [x.strip() for x in v.split("|")]
                it["q"] = {"en": en, "jp": jp}
            elif k == "C":
                it["choices"] = [x.strip() for x in v.split("|")]
            elif k == "A":
                it["ans"] = int(v)
            elif k == "IMG":
                it["img"] = v
            elif k == "E":
                it["expl"] = [x.strip() for x in v.split(" / ")]
            elif k == "TRAP":
                it["trap"] = v
            elif k == "INTRO":
                it["intro"] = v
            elif k == "QQ":
                en, kana, jp = [x.strip() for x in v.split("||")]
                qq = {"en": en, "kana": kana, "jp": jp}
                it["qs"].append(qq)
            elif k == "QC":
                qq["choices"] = [x.strip() for x in v.split("|")]
            elif k == "QIMG":
                qq["img"] = v
            elif k == "QA":
                qq["ans"] = int(v)
            elif k == "QE":
                qq["expl"] = [x.strip() for x in v.split(" / ")]
            elif k == "QT":
                qq["trap"] = v
            continue
        m = re.match(r"^([A-Za-z.]+):\s(.*)$", line)
        if not m:
            raise SystemExit("読めない行: " + line)
        who, rest = m.group(1), m.group(2)
        parts = [x.strip() for x in rest.split("||")] + ["", "", "", "", ""]
        it["turns"].append({"who": who, "en": parts[0], "kana": parts[1], "jp": parts[2], "voc": parts[3], "hint": parts[4]})
    return S


def plain(en):
    return en.replace("[", "").replace("]", "").replace("*", "")


def check(S):
    errs = []
    def tok(t, where):
        a, b = t["en"].split(), t["kana"].split()
        if len(a) != len(b):
            errs.append("%s: 単語%d／カナ%d  %s" % (where, len(a), len(b), plain(t["en"])))
        if t["en"].count("[") != t["en"].count("]"):
            errs.append("%s: [ ] の数があわない" % where)
    for it in S["items"]:
        for i, t in enumerate(it["turns"]):
            if t["who"] not in S["spk"]:
                errs.append("話者 %s が #SPK にない" % t["who"])
            tok(t, "%s-%d" % (it["n"], i))
        for j, q in enumerate(it["qs"]):
            tok(q, "%s-Q%d" % (it["n"], j + 1))
            if "ans" not in q or not (q.get("choices") or q.get("img")):
                errs.append("%s-Q%d: 答えか選択肢がない" % (it["n"], j + 1))
        if it["kind"] == "dlg" and ("ans" not in it or not (it.get("choices") or it.get("img"))):
            errs.append("%s: 答えか選択肢がない" % it["n"])
    return errs


# ---------- 音声 ----------
_K = None
def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(os.path.join(KDIR, "kokoro-v1.0.onnx"), os.path.join(KDIR, "voices-v1.0.bin"))
    return _K


def say(text, voice):
    import numpy as np
    s, sr = kokoro().create(text, voice=voice, speed=SPEED, lang="en-us")
    s = np.asarray(s, dtype="float32")
    # 前後の無音を少しけずる
    nz = np.where(np.abs(s) > 0.01)[0]
    if len(nz):
        s = s[max(0, nz[0] - 1200): nz[-1] + 2400]
    return s, sr


def tts_text(en):
    t = plain(en)
    t = t.replace("Ms.", "Miz").replace("Mr.", "Mister").replace("No.", "Number")
    return t


def build_audio(S, it, out_mp3):
    import numpy as np, soundfile as sf
    SR = 24000
    segs, times, cur = [], {}, 0.5
    def add(arr, key, gap):
        nonlocal cur
        segs.append(np.zeros(int(SR * (cur - sum(len(x) for x in segs) / SR)), dtype="float32"))
        times[key] = [round(cur, 3), round(cur + len(arr) / SR, 3)]
        segs.append(arr)
        cur = cur + len(arr) / SR + gap
    head = label_of(S, it)["say"]
    a, _ = say(head, VOICES["N"])
    add(a, "n", 0.8)
    for i, t in enumerate(it["turns"]):
        a, _ = say(tts_text(t["en"]), VOICES[S["spk"][t["who"]]])
        last = i == len(it["turns"]) - 1
        add(a, "t%d" % i, 1.2 if last else 0.55)
    for j, q in enumerate(it["qs"]):
        a, _ = say("Question %s. %s" % (NUMW[j + 1], tts_text(q["en"])), VOICES["N"])
        add(a, "q%d" % j, 2.5)
    total = np.concatenate(segs + [np.zeros(int(SR * 1.0), dtype="float32")])
    peak = float(np.max(np.abs(total))) or 1.0
    total = total / peak * 0.89
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        wav = f.name
    sf.write(wav, total, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "24000", "-b:a", "96k", out_mp3], check=True)
    os.remove(wav)
    return times


# ---------- ページ ----------
def label_of(S, it):
    """No ボタン・見出し・読み上げの名前"""
    talks = [x for x in S["items"] if x["kind"] == "talk"]
    if it["kind"] == "dlg":
        return {"btn": "1-%d" % it["n"], "h3": "大問1　%d" % it["n"], "say": "Number %s." % NUMW[it["n"]], "no": "1-%d" % it["n"]}
    if len(talks) == 1:
        return {"btn": "大問2", "h3": "大問2（1〜4）", "say": "Listen to the passage.", "no": "2"}
    k = talks.index(it) + 1
    return {"btn": "2 No.%d" % k, "h3": "大問2　No.%d（1・2）" % k, "say": "Number %s." % NUMW[k], "no": "2-%d" % k}


def ruby(en, kana):
    out, ev = [], False
    for w, k in zip(en.split(), kana.split()):
        s = ""
        if w.startswith("["):
            ev, w = True, w[1:]
            s += '<mark class="ev">'
        end = w.endswith("]") or w.endswith("].") or w.endswith("],")
        key = "*" in w
        wc = w.replace("*", "").replace("]", "")
        r = "<ruby>%s<rt>%s</rt></ruby>" % (E(wc), E(k))
        if key:
            r = '<strong class="key">%s</strong>' % r
        s += r
        if end:
            s += "</mark>"
            ev = False
        out.append(s)
    if ev:
        out[-1] += "</mark>"
    return " ".join(out)


WHO_CLS = {"M": "m", "F": "f", "N": "narr"}


def turn_html(S, p, key, who, t, cls=None):
    c = cls or WHO_CLS.get(S["spk"].get(who, "N")[0], "m")
    h = '<div class="turn" data-p="%d" data-t="%s"><span class="who %s">%s</span><div class="s"><div class="en">%s</div>' % (p, key, c, E(who.replace("Ms.", "Ms. ").replace("Mr.", "Mr. ")), ruby(t["en"], t["kana"]))
    h += '<div class="jp">%s</div>' % E(t["jp"])
    if t.get("voc"):
        h += '<div class="voc"><span class="vl">語句</span>%s</div>' % E(t["voc"])
    if t.get("hint"):
        h += '<div class="hint"><span class="hl">ヒント</span>%s</div>' % E(t["hint"])
    return h + "</div></div>"


def choices_html(qi, q, Simg):
    h = ""
    if q.get("img"):
        h += '<img class="pics" src="audio/%s" alt="選択肢①〜④の絵">' % E(q["img"])
        h += '<div class="chs pic" data-q="%d">' % qi + "".join('<button type="button" class="ch" data-q="%d" data-k="%s">%s</button>' % (qi, c, c) for c in CIR) + "</div>"
    else:
        h += '<div class="chs" data-q="%d">' % qi + "".join('<button type="button" class="ch" data-q="%d" data-k="%s">%s %s</button>' % (qi, CIR[i], CIR[i], E(c)) for i, c in enumerate(q["choices"])) + "</div>"
    h += '<div class="checkrow"><button type="button" class="btn check" data-q="%d" disabled>答え合わせ</button><span class="result" data-q="%d" aria-live="polite"></span></div>' % (qi, qi)
    h += '<div class="expl" data-q="%d" hidden><div class="h">正解 <b>%s</b></div><ul>%s</ul>' % (qi, CIR[q["ans"] - 1], "".join("<li>%s</li>" % E(x) for x in q.get("expl", [])))
    if q.get("trap"):
        h += '<p class="tip"><span class="vl">ひっかけ注意</span>%s</p>' % E(q["trap"])
    return h + "</div>"


def player(p):
    return ('<div class="player" data-p="%d">\n    <button type="button" class="btn main play" data-p="%d">▶ 聞く</button>\n'
            '    <button type="button" class="btn again" data-p="%d" aria-label="最初から">↺ 最初から</button>\n'
            '    <input type="range" class="seek" data-p="%d" min="0" max="100" step="0.1" value="0" aria-label="再生位置">\n'
            '    <span class="time" data-p="%d">0:00</span></div>\n') % (p, p, p, p, p)


def template_parts():
    src = open(os.path.join(LISTEN, "nyushi-2026-eigo.html"), encoding="utf-8").read()
    style = re.search(r"<style>[\s\S]*?</style>", src).group(0)
    script = re.search(r"<script>\n\(function \(\) \{[\s\S]*?</script>", src).group(0)
    return style, script


def page(S, times):
    style, script = template_parts()
    year, kai = S["id"].split("-")
    sid = "nousan-%s-%s-eigo" % (year, kai)
    body, Q, P = [], [], []
    talks = [x for x in S["items"] if x["kind"] == "talk"]
    body.append('<section class="sec"><h2>【大問1】対話を聞いて答える（1〜4）</h2><p class="inst">対話を聞き、各質問に対して最も適当な答えを①〜④から1つ選びなさい。対話はそれぞれ二度くり返されます。</p></section>')
    p = 0
    for it in S["items"]:
        lab = label_of(S, it)
        if it["kind"] == "talk" and it is talks[0]:
            if len(talks) == 1:
                body.append('<section class="sec"><h2>【大問2】英文を聞いて答える（1〜4）</h2><p class="inst">英文を聞き、各質問に対して最も適当な答えを①〜④から1つ選びなさい。英文と質問はそれぞれ二度くり返されます。<b>質問は問題用紙に書かれていない</b>ので、英文のあとに流れる Question をよく聞こう。</p></section>')
            else:
                body.append('<section class="sec"><h2>【大問2】英文を聞いて答える（No.1・No.2）</h2><p class="inst">英文を聞き、各質問に対して最も適当な答えを①〜④から1つ選びなさい。英文と質問はそれぞれ二度くり返されます。<b>質問は問題用紙に書かれていない</b>ので、英文のあとに流れる Question をよく聞こう。</p></section>')
        b = '<section class="prob" id="p%d">\n<h3>%s</h3>\n' % (p, E(lab["h3"])) + player(p)
        if it.get("intro"):
            b += '<p class="inst">%s</p>' % E(it["intro"])
        if it["kind"] == "dlg":
            qi = len(Q)
            b += '<div class="qq"><p class="ql">%s</p><p class="inst">%s</p>' % (E(it["q"]["en"]), E(it["q"]["jp"]))
            b += choices_html(qi, it, True) + "</div>\n"
            Q.append({"ans": CIR[it["ans"] - 1], "accept": [CIR[it["ans"] - 1]]})
        else:
            for j, q in enumerate(it["qs"]):
                qi = len(Q)
                b += '<div class="qq"><p class="ql">%d（質問は放送で流れます）</p>' % (j + 1)
                b += choices_html(qi, q, True) + "</div>\n"
                Q.append({"ans": CIR[q["ans"] - 1], "accept": [CIR[q["ans"] - 1]]})
        b += '<details class="sc" data-p="%d"><summary>台本・和訳・ヒントを見る</summary>\n' % p
        b += '<p class="note"><mark class="ev">黄色</mark>が答えの根拠、<strong class="key">赤い太字</strong>が答えになる語です。行をタップすると、そこから流れます。</p><div class="script">\n'
        b += turn_html(S, p, "n", "放送", {"en": lab["say"], "kana": kana_head(lab["say"]), "jp": ""}, "narr") + "\n"
        for i, t in enumerate(it["turns"]):
            b += turn_html(S, p, "t%d" % i, t["who"], t) + "\n"
        for j, q in enumerate(it["qs"]):
            qt = {"en": "Question %s: %s" % (NUMW[j + 1], q["en"]), "kana": "クウェスチョン %s %s" % (KN[j + 1], q["kana"]), "jp": "質問%d：%s" % (j + 1, q["jp"])}
            b += turn_html(S, p, "q%d" % j, "質問%d" % (j + 1), qt, "q") + "\n"
        b += "</div></details></section>"
        body.append(b)
        P.append({"no": lab["no"], "label": lab["btn"], "audio": "audio/%s-%s.mp3" % (sid, "no%d" % it["n"]), "times": times.get(str(it["n"]), {})})
        p += 1
    head = ('<!doctype html>\n<html lang="ja">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<meta name="robots" content="noindex, nofollow">\n<title>%s 東京農大三 英語 リスニング（音声つき）</title>\n%s\n'
            '<style>.warn{border:1.5px solid #C07000;border-radius:8px;padding:6px 10px;font-size:13.5px;margin:8px 0}.ql{font-size:16px}</style>\n</head>\n<body>\n<div class="wrap">\n') % (E(S["title"]), style)
    top = ('  <span class="chip">私立入試対策</span><span class="chip">音声つき</span>\n'
           '  <h1>東京農業大学第三高校 %s 英語 リスニング</h1>\n  <p class="sub">大問1・大問2 放送を聞いて答える問題（解答番号 1〜8）</p>\n'
           '  <p class="warn"><b>この英文について：</b>本番の放送文は公表されていません。ここの英文は、<b>問題用紙の質問・選択肢と公式の答えに合わせて作った練習用</b>です（答えは本番と同じ）。本番の放送とは英文がちがいます。</p>\n'
           '  <div class="howto">\n    <p><b>1</b> 「▶ 聞く」で放送を聞き、答えを選ぶ（本番と同じく2回流れます）。</p>\n'
           '    <p><b>2</b> 「答え合わせ」を押す。正解・解説が出ます。</p>\n'
           '    <p><b>3</b> 「台本・和訳・ヒントを見る」で、英文（上にカタカナ・下に日本語）を読みながら、もう一度聞く。<mark class="ev">黄色</mark>が答えの根拠、<strong class="key">赤い太字</strong>が答えになる語です。</p>\n  </div>\n'
           '  <div class="settings">\n    <span class="opt">速さ</span>\n    <button type="button" class="btn rate" data-rate="0.8" aria-pressed="false">ゆっくり</button>\n'
           '    <button type="button" class="btn rate" data-rate="1" aria-pressed="true">ふつう</button>\n    <label class="opt"><input type="checkbox" id="twice" checked>本番どおり2回流す</label>\n  </div>\n') % E(S["title"])
    tail = ('\n  <p class="score" id="score">答え合わせ：0／%d問　正解：0問</p>\n  <button type="button" class="btn" id="reset">はじめからやり直す</button>\n'
            '  <p class="sub" style="margin-top:16px">音声はAIで作った読み上げです（本番の放送とは英文・声・速さがちがいます）。</p>\n</div>\n<audio id="audio" preload="none"></audio>\n\n'
            '<script>var P = %s;\nvar Q = %s;</script>\n'
            '<p class="copyright" style="margin:24px 12px 16px;font-size:11px;color:#777;text-align:center;line-height:1.6">© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます<br>※入試問題の著作権は出題者に、練習用英文・解説・構成の著作権は当教室に帰属します</p>\n'
            '%s\n</body>\n</html>\n') % (len(Q), json.dumps(P, ensure_ascii=False), json.dumps(Q, ensure_ascii=False), script)
    return head + top + "\n".join(body) + tail


KN = ["", "ワン", "トゥー", "スリー", "フォー"]
def kana_head(s):
    m = {"Number": "ナンバァ", "one.": "ワン", "two.": "トゥー", "three.": "スリー", "four.": "フォー", "Listen": "リスン", "to": "トゥ", "the": "ザ", "passage.": "パッセジ"}
    return " ".join(m.get(w, w) for w in s.split())


def run(sid, do_audio=True):
    S = parse(os.path.join(HERE, "data", sid + ".txt"))
    errs = check(S)
    if errs:
        print("\n".join(errs))
        raise SystemExit("データにまちがいがあります: " + sid)
    year, kai = sid.split("-")
    base = "nousan-%s-%s-eigo" % (year, kai)
    tj = os.path.join(HERE, "times", sid + ".json")
    times = json.load(open(tj)) if os.path.exists(tj) else {}
    if do_audio:
        for it in S["items"]:
            times[str(it["n"])] = build_audio(S, it, os.path.join(AUDIO, "%s-no%d.mp3" % (base, it["n"])))
        os.makedirs(os.path.dirname(tj), exist_ok=True)
        json.dump(times, open(tj, "w"), ensure_ascii=False, indent=1)
    for it in S["items"]:
        for q in [it] + it["qs"]:
            if q.get("img"):
                src = os.path.join(IMGSRC, q["img"])
                subprocess.run(["cp", src, os.path.join(AUDIO, q["img"])], check=True)
    out = os.path.join(LISTEN, base + ".html")
    open(out, "w", encoding="utf-8").write(page(S, times))
    print("OK", out)


if __name__ == "__main__":
    a = sys.argv[1:]
    targets = SETS if a[0] == "all" else [a[0]]
    for s in targets:
        run(s, "--no-audio" not in a)
