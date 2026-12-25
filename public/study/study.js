/* 東京農大三 英語「1問ずつ学習」（タブレット用）  データは各ページの DATA（tools/nousan_study/build.py が作る）
   ・1問ずつ解く：問題 → 答えを選ぶ（「なんとなくそう思う」も選べる） → まちがい／なんとなくなら解説 → それでもわからなければ もっとくわしい解説（文法は図解）
   ・英文と和訳：スラッシュ（／）で区切った英文の下に和訳、覚える単語
   ・覚えるチェッカー：1問ずつ → 最後にまちがえた問題を1つずつ覚える → まちがえた問題だけ再テスト（全部できるまで）
   記録はこの機種の localStorage だけ。 */
(function () {
  "use strict";
  var D = window.DATA;
  var app = document.getElementById("app");
  var CIRC = "①②③④⑤⑥";
  var KEY = "nsy:" + D.key + ":";
  var HEAD = D.year + "年度 第" + D.kai + "回 英語";
  var S = {};   // いまの画面の状態

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function $(sel) { return app.querySelector(sel); }
  function $$(sel) { return Array.prototype.slice.call(app.querySelectorAll(sel)); }
  function get(k, d) { try { var v = localStorage.getItem(KEY + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(KEY + k, JSON.stringify(v)); } catch (e) { /* 保存できなくても動く */ } }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function sec(n) { return D.secs.filter(function (s) { return s.n === n; })[0]; }
  function secLabel(s) { return "大問" + s.n + " " + (s.n === 3 ? "文法" : "長文"); }

  /* ---------- 音（正解・まちがい）。🔊 で切りかえ ---------- */
  var sound = (function () { try { return localStorage.getItem("nsy:snd") !== "0"; } catch (e) { return true; } })();
  var actx = null;
  function beep(ok) {
    if (!sound) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      var notes = ok ? [[880, 0], [1320, 0.12]] : [[220, 0], [196, 0.15]];
      notes.forEach(function (n) {
        var o = actx.createOscillator(), g = actx.createGain();
        o.type = ok ? "sine" : "square"; o.frequency.value = n[0];
        g.gain.setValueAtTime(0.0001, actx.currentTime + n[1]);
        g.gain.exponentialRampToValueAtTime(ok ? 0.25 : 0.08, actx.currentTime + n[1] + 0.02);
        g.gain.exponentialRampToValueAtTime(0.0001, actx.currentTime + n[1] + 0.22);
        o.connect(g); g.connect(actx.destination); o.start(actx.currentTime + n[1]); o.stop(actx.currentTime + n[1] + 0.25);
      });
    } catch (e) { /* 音が出なくても動く */ }
  }

  /* ---------- 画面の枠 ---------- */
  function frame(title, body, opt) {
    opt = opt || {};
    var back = opt.back ? '<button class="back" id="back">‹ ' + esc(opt.backLabel || "もどる") + "</button>" : "";
    var bar = opt.progress != null ? '<div class="bar"><i style="width:' + Math.round(opt.progress * 100) + '%"></i></div>' : "";
    app.innerHTML = '<div class="top"><div class="in">' + back + '<div class="tt">' + esc(title) + '</div><button class="snd" id="snd" aria-label="音">' + (sound ? "🔊" : "🔇") + "</button></div>" + bar + "</div>" +
      '<div class="wrap' + (opt.two ? " two" : "") + '">' + body + "</div>" + (opt.foot || "");
    $("#snd").onclick = function () { sound = !sound; try { localStorage.setItem("nsy:snd", sound ? "1" : "0"); } catch (e) { /* */ } this.textContent = sound ? "🔊" : "🔇"; };
    if (opt.back) $("#back").onclick = opt.back;
    window.scrollTo(0, 0);
  }

  /* ---------- ホーム ---------- */
  function home() {
    var all = [];
    D.secs.forEach(function (s) { all = all.concat(s.qs); });
    function best(id) { var b = get("best:" + id, null); return b ? '<span class="best">さいこう ' + b + "</span>" : ""; }
    var cats = {};
    D.chk.forEach(function (c) { cats[c.cat] = (cats[c.cat] || 0) + 1; });
    var body = "<h1>" + esc(HEAD) + "</h1><p class=\"sub\">東京農業大学第三高校　大問3（文法）〜大問5（長文）</p>" +
      '<div class="card c1"><h2><span class="em">✏️</span>1問ずつ解く</h2><p>答えを選ぶ。自信がないときは「🤔 なんとなくそう思う」にチェック。まちがえたら解説、それでもわからなければ もっとくわしい解説。</p><div class="btns">' +
      D.secs.map(function (s) { return '<button class="bt" data-q="' + s.n + '">' + secLabel(s) + " <small>" + s.qs.length + "問</small>" + best("q" + s.n) + "</button>"; }).join("") +
      '<button class="bt main" data-q="all">ぜんぶ <small>' + all.length + "問</small>" + best("qall") + "</button>" +
      (get("weak", []).length ? '<button class="bt" data-q="weak">🔁 前にまちがえた問題 <small>' + get("weak", []).length + "問</small></button>" : "") + "</div></div>" +
      '<div class="card c2"><h2><span class="em">📖</span>英文と和訳</h2><p>英文をスラッシュ（／）で区切り、下に和訳。覚える単語の表つき。</p><div class="btns">' +
      D.secs.map(function (s) { return '<button class="bt" data-r="' + s.n + '">' + secLabel(s) + "</button>"; }).join("") + "</div></div>" +
      '<div class="card c3"><h2><span class="em">🧠</span>覚えるチェッカー</h2><p>この回に出た 単語・熟語・連語・文法。1問ずつ答えて、最後にまちがえた問題を覚えて、もう一度テスト。</p><div class="btns">' +
      Object.keys(cats).map(function (c) { return '<button class="bt" data-c="' + esc(c) + '">' + esc(c) + " <small>" + cats[c] + "問</small>" + best("c" + c) + "</button>"; }).join("") +
      '<button class="bt main" data-c="all">ランダム20問</button></div></div>' +
      '<div class="howto"><b>使い方</b>　1問ずつ進むので、少しずつでOK。記録はこの機種だけに残ります。</div>';
    frame("東京農大三 英語 1問ずつ学習", body);
    $$("[data-q]").forEach(function (b) {
      b.onclick = function () {
        var k = b.getAttribute("data-q"), list;
        if (k === "all") list = all;
        else if (k === "weak") { var w = get("weak", []); list = all.filter(function (q) { return w.indexOf(q.id) >= 0; }); }
        else list = sec(Number(k)).qs;
        startQuiz(list, k);
      };
    });
    $$("[data-r]").forEach(function (b) { b.onclick = function () { reading(Number(b.getAttribute("data-r"))); }; });
    $$("[data-c]").forEach(function (b) { b.onclick = function () { startChk(b.getAttribute("data-c")); }; });
  }

  /* ---------- 本文（スラッシュ＋和訳） ---------- */
  function sentHTML(s) {
    return '<div class="sl">' + s.en.map(function (e, i) {
      return '<span class="ck"><span class="e">' + e + "</span>" + (i < s.en.length - 1 ? '<span class="sep">/</span>' : "") + '<span class="j">' + s.ja[i] + "</span></span>";
    }).join("") + "</div>";
  }
  function passageHTML(s) {
    var o = "", p = -1;
    s.sents.forEach(function (x) {
      if (x.p !== p) { p = x.p; o += '<div class="ph">' + esc(s.paras[p] || "") + "</div>"; }
      o += sentHTML(x);
    });
    if (s.note) o += '<div class="note">' + s.note + "</div>";
    return o;
  }
  function wordsHTML(ws) {
    return '<table class="wtbl">' + ws.map(function (w) { return '<tr><td class="e">' + w[0] + '</td><td class="k">' + esc(w[1]) + "</td><td>" + w[2] + "</td></tr>"; }).join("") + "</table>";
  }
  // 和訳：見せる／かくす（タップで1つずつ）
  function bindJa(root, btn) {
    var modes = ["和訳：見せる", "和訳：かくす（タップで見る）"], m = 0;
    btn.onclick = function () {
      m = 1 - m; btn.textContent = modes[m]; btn.classList.toggle("on", m === 0);
      root.classList.toggle("tapj", m === 1);
      root.querySelectorAll(".ck .j").forEach(function (j) { j.classList.remove("show"); });
    };
    root.addEventListener("click", function (e) { var j = e.target.closest(".ck .j"); if (j && root.classList.contains("tapj")) j.classList.toggle("show"); });
  }

  function reading(n) {
    var s = sec(n);
    var body = '<div class="tabs">' + D.secs.map(function (x) { return '<button data-r="' + x.n + '" class="' + (x.n === n ? "on" : "") + '">' + secLabel(x) + "</button>"; }).join("") + "</div>" +
      '<div class="tools"><button class="tg on" id="jaBtn">和訳：見せる</button></div>' +
      '<div id="rd">' + (s.ptitle ? '<div class="sec-h">📖 ' + esc(s.ptitle) + "</div>" : '<div class="sec-h">📖 ' + esc(s.paras[0]) + "</div>") +
      passageHTML(n === 3 ? { sents: s.sents, paras: [""] } : s) + "</div>" +
      '<div class="sec-h">🗂 覚える単語</div>' + wordsHTML(s.words) +
      '<div class="btns" style="margin-top:12px"><button class="bt" id="toQ">✏️ この大問を1問ずつ解く</button><button class="bt" id="toC">🧠 単語をチェック</button></div>';
    frame("英文と和訳｜" + HEAD, body, { back: home, backLabel: "ホーム" });
    bindJa($("#rd"), $("#jaBtn"));
    $$(".tabs [data-r]").forEach(function (b) { b.onclick = function () { reading(Number(b.getAttribute("data-r"))); }; });
    $("#toQ").onclick = function () { startQuiz(s.qs, String(n)); };
    $("#toC").onclick = function () { startChk("単語", n); };
  }

  /* ---------- 1問ずつ解く ---------- */
  function secOf(q) { return sec(Number(q.id.split("-")[0])); }
  function startQuiz(list, tag) {
    S = { list: list.slice(), tag: tag, i: 0, res: [], streak: 0 };
    showQ();
  }
  function showQ() {
    var q = S.list[S.i], s = secOf(q);
    S.sel = -1; S.unsure = false; S.done = false;
    var psg = s.n !== 3 ? '<details class="psg" open id="psg"><summary>📄 ' + esc(s.ptitle || "本文") + '</summary><div class="pbody"><div class="tools"><button class="tg on" id="jaBtn">和訳：見せる</button></div><div id="pt">' + passageHTML(s) + "</div></div></details>" : "";
    var body = psg + '<div id="qa"><span class="qno">' + esc(q.no) + '</span><span class="qcount">' + (S.i + 1) + " / " + S.list.length + (S.streak >= 2 ? '<span class="streak">🔥' + S.streak + "れんぞく</span>" : "") + "</span>" +
      '<div class="prob">' + q.prob + "</div>" +
      '<div class="choices">' + q.ch.map(function (c, i) { return '<button class="ch" data-i="' + i + '"><span class="sym">' + CIRC[i] + "</span><span>" + c + "</span></button>"; }).join("") + "</div>" +
      '<button class="unsure" id="unsure"><span class="bx"></span><span>🤔 なんとなくそう思う<small>自信がないときにチェック → 正解でも解説が出ます</small></span></button>' +
      (q.hint ? '<div style="margin-top:10px"><button class="hintb" id="hint">💡 ヒント：本文のどこを読む？</button></div>' : "") +
      '<div id="after"></div></div>';
    var foot = '<div class="foot"><div class="in"><button id="go" disabled>こたえる</button></div></div>';
    frame(secLabel(s) + "｜" + HEAD, body, { back: function () { if (S.i === 0 || confirmLeave()) home(); }, backLabel: "やめる", progress: S.i / S.list.length, foot: foot, two: s.n !== 3 });
    if (psg) bindJa($("#pt"), $("#jaBtn"));
    $$(".ch").forEach(function (b) {
      b.onclick = function () {
        if (S.done) return;
        S.sel = Number(b.getAttribute("data-i"));
        $$(".ch").forEach(function (x) { x.classList.toggle("sel", x === b); });
        $("#go").disabled = false;
      };
    });
    $("#unsure").onclick = function () {
      if (S.done) return;
      S.unsure = !S.unsure;
      this.classList.toggle("on", S.unsure);
      this.querySelector(".bx").textContent = S.unsure ? "✓" : "";
    };
    if (q.hint) $("#hint").onclick = function () { lightUp(q); };
    $("#go").onclick = function () { if (!S.done) answer(); else next(); };
  }
  // 解説が出たら、下のボタンを固定からはずして解説の下に置く
  function flowFoot() { [".foot", ".wrap"].forEach(function (x) { var e = app.querySelector(x); if (e) e.classList.add("flow"); }); }
  function confirmLeave() { return true; }
  function lightUp(q) {
    var pt = $("#pt"), d = $("#psg");
    if (!pt) return;
    d.open = true;
    pt.className = "hl" + q.hint;
    var m = pt.querySelector(".m" + q.hint);
    if (m) {
      var body = d.querySelector(".pbody");
      body.scrollTop = Math.max(0, m.offsetTop - body.offsetTop - 30);
      if (window.innerWidth < 1000) d.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }
  function answer() {
    var q = S.list[S.i], s = secOf(q);
    var ok = S.sel === q.a;
    S.done = true;
    S.res.push({ q: q, ok: ok, unsure: S.unsure, pick: S.sel });
    S.streak = ok ? S.streak + 1 : 0;
    beep(ok);
    $$(".ch").forEach(function (b, i) {
      b.disabled = true;
      b.classList.remove("sel");
      if (i === q.a) b.classList.add("ok");
      else if (i === S.sel) b.classList.add("ng");
    });
    $("#unsure").disabled = true;
    var h = $("#hint"); if (h) h.parentNode.removeChild(h);
    var cheer = ["すごい！", "いいね！", "その調子！", "ナイス！", "バッチリ！"];
    var j;
    if (ok && !S.unsure) j = '<div class="judge ok"><div class="big">⭕ 正解！</div><div class="msg">' + cheer[Math.floor(Math.random() * cheer.length)] + (S.streak >= 3 ? "　🔥" + S.streak + "問れんぞく！" : "") + "</div></div>";
    else if (ok) j = '<div class="judge ok2"><div class="big">⭕ 正解！</div><div class="msg">でも「なんとなく」だったので、解説で理由を確かめよう。</div></div>';
    else j = '<div class="judge ng"><div class="big">❌ ざんねん</div><div class="msg">正解は <b>' + CIRC[q.a] + " " + q.ch[q.a] + "</b>。解説を読もう。</div></div>";
    var a = j;
    if (!ok || S.unsure) {
      a += trHTML(q) + '<div class="sec-h">📘 解説</div><div class="expl"><div class="lv1">' + q.lv1 + "</div></div>" +
        '<button class="more" id="more">🤔 まだわからない → もっとくわしい解説' + (q.zu ? "（図解つき）" : "") + '</button><div id="lv2"></div>';
    }
    $("#after").innerHTML = a;
    if (q.hint) { var pt = $("#pt"); if (pt) { pt.className = "hl" + q.hint; if (!ok || S.unsure) lightUp(q); } }
    var ap = app.querySelector(".allp");
    if (ap) ap.onclick = function () { ap.parentNode.querySelector(".allpb").innerHTML = '<div class="ph" style="margin-top:8px">' + esc(s.ptitle || "本文") + "</div>" + passageHTML(s); ap.parentNode.removeChild(ap); };
    var m = $("#more");
    if (m) m.onclick = function () {
      m.parentNode.removeChild(m);
      $("#lv2").innerHTML = '<div class="sec-h k2">🔎 もっとくわしい解説</div>' + (q.zu || "") + '<div class="expl k2"><div class="lv2">' + q.lv2 + "</div></div>";
      $("#lv2").scrollIntoView({ behavior: "smooth", block: "start" });
    };
    var go = $("#go");
    flowFoot();
    go.textContent = S.i + 1 < S.list.length ? "次の問題へ ▶" : "結果を見る ▶";
    $("#after").scrollIntoView({ behavior: "smooth", block: "start" });
    // 前にまちがえた問題の記録
    var w = get("weak", []);
    if (!ok || S.unsure) { if (w.indexOf(q.id) < 0) w.push(q.id); }
    else w = w.filter(function (x) { return x !== q.id; });
    put("weak", w);
  }
  // 解説といっしょに出す「英文と和訳」（スラッシュで区切った英文の下に日本語）：先生の指示 2026-12-16
  function trHTML(q) {
    var s = secOf(q), t = q.tr || { s: [], ch: [] };
    var o = '<div class="sec-h">📝 英文と和訳</div><div class="trbox hl' + q.id.split("-")[1] + '">';
    if (t.s.length) {
      o += '<div class="trcap">' + (s.n === 3 ? "問題の英文（答えを入れた形）" : "この問題で読む本文") + "</div>";
      t.s.forEach(function (i) { var x = s.sents[i]; if (x) o += sentHTML(x); });
    }
    if (t.ch.length) {
      o += '<div class="trcap">選択肢の意味</div><table class="trch">' + t.ch.map(function (c) {
        return '<tr><td class="sy">' + c[0] + '</td><td><span class="ce">' + c[1] + "</span>" + (c[2] ? '<span class="cj">' + c[2] + "</span>" : "") + "</td></tr>";
      }).join("") + "</table>";
    }
    if (s.n !== 3) o += '<button class="tg allp" type="button">📄 本文ぜんぶのスラッシュ和訳を見る</button><div class="allpb"></div>';
    return o + "</div>";
  }
  function next() {
    S.i++;
    if (S.i < S.list.length) showQ(); else quizResult();
  }
  function stars(r) { return r >= 1 ? "★★★" : r >= 0.7 ? "★★☆" : r >= 0.4 ? "★☆☆" : "☆☆☆"; }
  function quizResult() {
    var n = S.res.length, ok = S.res.filter(function (r) { return r.ok; }).length;
    var sure = S.res.filter(function (r) { return r.ok && !r.unsure; }).length;
    var tag = "q" + S.tag;
    var prev = get("best:" + tag, null);
    var now = ok + "/" + n;
    if (S.tag !== "weak" && (!prev || ok > Number(prev.split("/")[0]))) put("best:" + tag, now);
    var again = S.res.filter(function (r) { return !r.ok || r.unsure; }).map(function (r) { return r.q; });
    var body = '<div class="score"><div class="stars">' + stars(ok / n) + '</div><div class="n">' + ok + " / " + n + "</div><div>自信をもって正解：" + sure + "問</div></div>" +
      (ok === n && !again.length ? '<div class="celebrate">🎉</div>' : "") +
      '<ul class="rlist">' + S.res.map(function (r) {
        return '<li><span class="mk2">' + (r.ok ? (r.unsure ? "🤔" : "⭕") : "❌") + "</span><span><b>" + esc(r.q.no) + "</b>　" + esc(r.q.ttl.replace(/<[^>]+>/g, "")) + "</span></li>";
      }).join("") + "</ul>" +
      '<div class="btns">' + (again.length ? '<button class="bt main" id="again">🔁 ❌・🤔の問題をもう一度（' + again.length + "問）</button>" : "") +
      '<button class="bt" id="all2">はじめからもう一度</button><button class="bt" id="home">ホームへ</button></div>';
    frame("結果｜" + HEAD, body, { back: home, backLabel: "ホーム", progress: 1 });
    if ($("#again")) $("#again").onclick = function () { startQuiz(again, "weak"); };
    $("#all2").onclick = function () { startQuiz(S.list, S.tag); };
    $("#home").onclick = home;
  }

  /* ---------- 覚えるチェッカー ---------- */
  function chkItem(c) {
    // 単語は「意味を選ぶ」。ほかの選択肢は同じ回の単語の意味から
    if (c.cat === "単語" && !c.ds) {
      var pool = D.chk.filter(function (x) { return x.cat === "単語" && x.a !== c.a && !x.ds; }).map(function (x) { return x.a; });
      return { c: c, q: '<span>' + c.q + '</span><span class="kana">' + esc(kanaLine(c.q) || c.kana || "") + "</span>", sub: "の意味は？", ch: shuffle([c.a].concat(shuffle(pool).slice(0, 3))) };
    }
    return { c: c, q: c.q, sub: "", ch: shuffle([c.a].concat(c.ds)) };
  }
  function startChk(cat, pool) {
    var items = D.chk.filter(function (c) { return cat === "all" || c.cat === cat; });
    if (pool) items = items.filter(function (c) { return c.pool === pool; });
    items = shuffle(items);
    if (cat === "all") items = items.slice(0, 20);
    S = { cat: cat, items: items, i: 0, miss: [], round: 1, tag: "c" + cat };
    showC();
  }
  function showC() {
    var it = chkItem(S.items[S.i]);
    S.cur = it; S.done = false;
    var body = '<span class="cat c' + esc(it.c.cat) + '">' + esc(it.c.cat) + '</span><span class="qcount">' + (S.round > 1 ? "再テスト " + (S.round - 1) + "回目　" : "") + (S.i + 1) + " / " + S.items.length + "</span>" +
      '<div class="cq">' + it.q + (it.sub ? ' <small style="font-size:16px;font-weight:normal">' + it.sub + "</small>" : "") + "</div>" +
      '<div class="choices" style="margin-top:12px">' + it.ch.map(function (c, i) { return '<button class="ch" data-i="' + i + '"><span class="sym">' + CIRC[i] + "</span><span>" + c + "</span></button>"; }).join("") + '</div><div id="after"></div>';
    var foot = '<div class="foot"><div class="in"><button id="go" class="hide">次へ ▶</button></div></div>';
    frame("覚えるチェッカー｜" + HEAD, body, { back: home, backLabel: "やめる", progress: S.i / S.items.length, foot: foot });
    $$(".ch").forEach(function (b) {
      b.onclick = function () {
        if (S.done) return;
        S.done = true;
        var pick = it.ch[Number(b.getAttribute("data-i"))], ok = pick === it.c.a;
        beep(ok);
        if (!ok) S.miss.push(it.c);
        $$(".ch").forEach(function (x, i) { x.disabled = true; if (it.ch[i] === it.c.a) x.classList.add("ok"); else if (x === b) x.classList.add("ng"); });
        $("#after").innerHTML = (ok ? '<div class="judge ok"><div class="big">⭕ 正解！</div></div>' : '<div class="judge ng"><div class="big">❌</div><div class="msg">答えは <b>' + it.c.a + "</b></div></div>") + memoHTML(it.c);
        var go = $("#go"); go.classList.remove("hide");
        flowFoot();
        go.textContent = S.i + 1 < S.items.length ? "次へ ▶" : "結果を見る ▶";
        go.onclick = function () { S.i++; if (S.i < S.items.length) showC(); else chkResult(); };
        app.querySelector(".foot").scrollIntoView({ behavior: "smooth", block: "nearest" });
      };
    });
  }
  // 英語の1語ずつの上に発音（カタカナ）を出す（2026-12-17 先生の指示：チェッカーの答えで発音）
  function kanaRuby(h) {
    var K = DATA.kana || {};
    return String(h).split(/(<[^>]+>)/).map(function (seg) {
      if (seg.charAt(0) === "<") return seg;
      return seg.replace(/[A-Za-z][A-Za-z'’\-]*/g, function (w) {
        if (/^[AB]$/.test(w)) return w;
        var k = K[w.replace(/’/g, "'").toLowerCase().replace(/^['-]+|['-]+$/g, "")];
        return k ? '<ruby class="kr">' + w + "<rt>" + k + "</rt></ruby>" : w;
      });
    }).join("");
  }
  function kanaLine(h) {
    var K = DATA.kana || {};
    return (String(h).replace(/<[^>]+>/g, "").match(/[A-Za-z][A-Za-z'’\-]*/g) || []).filter(function (w) { return !/^[AB]$/.test(w); })
      .map(function (w) { return K[w.replace(/’/g, "'").toLowerCase().replace(/^['-]+|['-]+$/g, "")] || ""; }).filter(Boolean).join(" ");
  }
  function memoHTML(c) {
    var w = c.cat === "単語" && !c.ds ? '<div class="w">' + kanaRuby(c.q) + "</div>" : '<div class="w" style="font-size:20px">' + kanaRuby(c.q) + "</div>";
    return '<div class="memo">' + w + '<div class="mean">' + kanaRuby(c.a) + "</div>" +
      (c.ex ? '<div class="ex">' + kanaRuby(esc(c.ex)) + "<small>" + esc(c.exja) + "</small></div>" : "") + (c.tip ? '<div class="tip">💡 ' + esc(c.tip) + "</div>" : "") + "</div>";
  }
  function chkResult() {
    var n = S.items.length, ok = n - S.miss.length;
    if (S.round === 1 && S.cat !== "all") {
      var prev = get("best:" + S.tag, null);
      if (!prev || ok > Number(prev.split("/")[0])) put("best:" + S.tag, ok + "/" + n);
    }
    var body;
    if (!S.miss.length) {
      body = '<div class="celebrate">🎉</div><div class="score"><div class="n">' + ok + " / " + n + "</div><div>" + (S.round > 1 ? "まちがえた問題を全部覚えた！" : "全問正解！") + "</div></div>" +
        '<div class="btns"><button class="bt main" id="again">もう一度</button><button class="bt" id="home">ホームへ</button></div>';
      frame("覚えるチェッカー｜" + HEAD, body, { back: home, backLabel: "ホーム", progress: 1 });
      $("#again").onclick = function () { startChk(S.cat); };
      $("#home").onclick = home;
      return;
    }
    body = '<div class="score"><div class="stars">' + stars(ok / n) + '</div><div class="n">' + ok + " / " + n + "</div></div>" +
      '<p style="text-align:center;font-size:18px">まちがえた問題が <b>' + S.miss.length + "問</b>。<br>1つずつ覚えてから、もう一度テストしよう！</p>" +
      '<div class="btns" style="justify-content:center"><button class="bt main" id="memo">🧠 まちがえた問題を覚える（' + S.miss.length + "問）</button></div>";
    frame("覚えるチェッカー｜" + HEAD, body, { back: home, backLabel: "ホーム", progress: 1 });
    $("#memo").onclick = function () { S.mi = 0; showMemo(); };
  }
  function showMemo() {
    var c = S.miss[S.mi];
    var body = '<span class="cat c' + esc(c.cat) + '">' + esc(c.cat) + '</span><span class="qcount">覚える ' + (S.mi + 1) + " / " + S.miss.length + "</span>" +
      '<div class="flash">' + memoHTML(c) + "</div><p style=\"text-align:center;color:#555\">声に出して2回読もう。</p>";
    var last = S.mi + 1 >= S.miss.length;
    var foot = '<div class="foot"><div class="in">' + (S.mi ? '<button class="sub2" id="prev">‹ 前</button>' : "") + '<button id="go">' + (last ? "覚えた！再テストへ ▶" : "覚えた！次へ ▶") + "</button></div></div>";
    frame("覚えよう｜" + HEAD, body, { back: home, backLabel: "やめる", progress: (S.mi + 1) / S.miss.length, foot: foot });
    flowFoot();
    if ($("#prev")) $("#prev").onclick = function () { S.mi--; showMemo(); };
    $("#go").onclick = function () {
      if (!last) { S.mi++; showMemo(); return; }
      S.items = shuffle(S.miss); S.miss = []; S.i = 0; S.round++;
      showC();
    };
  }

  home();
})();
