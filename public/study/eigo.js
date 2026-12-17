/* 英語 タブレット学習（2026-12-16 ひろ先生の依頼：やる気が出ない生徒向け）
   ① 1問ずつチャレンジ：問題 → 選ぶ（「これで決定」／「なんとなくで決定」）
        正解（自信あり）→ 解説なしで次へ。まちがい・なんとなく → 解説 → それでもわからなければ「もっとくわしく」
        （文法問題は図解つき）
   ② 暗記チェッカー：その年度・回の単語・熟語・連語・文法を1問ずつ → 最後にまちがえた問題を1問ずつ覚える → 再テスト
   記録はこの機種（localStorage）だけ。サーバーには送らない。 */
(function () {
  "use strict";
  var app = document.getElementById("app");
  var D = null;              // データ
  var SID = "";
  var CIRC = "①②③④⑤⑥⑦⑧⑨";
  var TYPN = { oto: "発音", tekigo: "文法（適語選択）", kakikae: "文法（書きかえ）", kaiwa: "会話文", narabe: "文法（並べかえ）", chobun: "長文" };
  var WHY = { "○": "本文と合う", "ない": "本文に書いてない", "逆": "本文と逆", "一部": "一部だけ合う", "人": "人がちがう", "時": "時がちがう", "数": "数がちがう", "話": "話がちがう" };
  var GRAMMAR = { tekigo: 1, kakikae: 1, narabe: 1 };

  /* ---------- 記録（この機種だけ） ---------- */
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  var XPK = "gtore-study-xp";
  function xp() { return load(XPK, 0); }
  function addXp(n) { save(XPK, xp() + n); }
  function level(x) { var lv = 1, need = 60; while (x >= need) { x -= need; lv++; need = 60 + lv * 20; } return { lv: lv, cur: x, need: need }; }
  function rec() { return load("gtore-study-" + SID, { q: {}, best: {}, cards: {} }); }
  function setRec(r) { save("gtore-study-" + SID, r); }
  var sound = load("gtore-study-sound", true);

  /* ---------- 音（WebAudio。ファイルは使わない） ---------- */
  var ac = null;
  function tone(seq) {
    if (!sound) return;
    try {
      ac = ac || new (window.AudioContext || window.webkitAudioContext)();
      var t = ac.currentTime;
      seq.forEach(function (s) {
        var o = ac.createOscillator(), g = ac.createGain();
        o.type = s[3] || "sine"; o.frequency.value = s[0];
        g.gain.setValueAtTime(0.0001, t + s[1]);
        g.gain.exponentialRampToValueAtTime(0.18, t + s[1] + 0.02);
        g.gain.exponentialRampToValueAtTime(0.0001, t + s[1] + s[2]);
        o.connect(g); g.connect(ac.destination); o.start(t + s[1]); o.stop(t + s[1] + s[2] + 0.05);
      });
    } catch (e) {}
  }
  var SND = {
    ok: function () { tone([[784, 0, .12], [1047, .1, .22]]); },
    combo: function () { tone([[659, 0, .1], [784, .08, .1], [1047, .16, .1], [1319, .24, .28]]); },
    ng: function () { tone([[220, 0, .25, "triangle"], [185, .15, .3, "triangle"]]); },
    tap: function () { tone([[600, 0, .05]]); },
    fan: function () { tone([[523, 0, .15], [659, .15, .15], [784, .3, .15], [1047, .45, .5]]); }
  };
  function speak(t) {
    if (!t || !window.speechSynthesis) return;
    try { speechSynthesis.cancel(); var u = new SpeechSynthesisUtterance(t); u.lang = "en-US"; u.rate = 0.85; speechSynthesis.speak(u); } catch (e) {}
  }

  /* ---------- 紙ふぶき ---------- */
  function confetti(n) {
    var c = document.createElement("canvas"); c.className = "conf"; document.body.appendChild(c);
    var w = c.width = innerWidth, h = c.height = innerHeight, x = c.getContext("2d");
    var cols = ["#ff4f6d", "#ffb020", "#2ec27e", "#26a3ff", "#8a5cff", "#e84dbb"];
    var ps = []; for (var i = 0; i < (n || 120); i++) ps.push({ x: w / 2 + (Math.random() - .5) * w * .3, y: h * .35, vx: (Math.random() - .5) * 14, vy: -Math.random() * 14 - 4, r: Math.random() * 6 + 4, c: cols[i % 6], a: Math.random() * 6 });
    var t0 = performance.now();
    (function f(t) {
      x.clearRect(0, 0, w, h);
      ps.forEach(function (p) { p.vy += .45; p.x += p.vx; p.y += p.vy; p.a += .2; x.save(); x.translate(p.x, p.y); x.rotate(p.a); x.fillStyle = p.c; x.fillRect(-p.r / 2, -p.r / 4, p.r, p.r / 2); x.restore(); });
      if (t - t0 < 2200) requestAnimationFrame(f); else c.remove();
    })(t0);
  }
  function toast(t) {
    var d = document.createElement("div"); d.className = "toast"; d.textContent = t; document.body.appendChild(d);
    setTimeout(function () { d.remove(); }, 1600);
  }

  /* ---------- 小さい道具 ---------- */
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function strip(s) { var d = document.createElement("div"); d.innerHTML = s; return d.textContent; }
  function $(s, r) { return (r || app).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || app).querySelectorAll(s)); }
  function top(title, extra) {
    var lv = level(xp());
    return '<div class="top"><button class="home" data-act="home">🏠 メニュー</button><div class="ttl">' + title + "</div>" + (extra || "") +
      '<span class="chipx xp">⭐ Lv.' + lv.lv + "</span>" +
      '<button class="chipx snd" data-act="snd" aria-label="音">' + (sound ? "🔊" : "🔇") + "</button></div>";
  }
  function bindTop() {
    $$("[data-act=home]").forEach(function (b) { b.onclick = function () { if (!session || session.done || confirm("メニューにもどりますか？（ここまでの結果は残りません）")) home(); }; });
    $$("[data-act=snd]").forEach(function (b) { b.onclick = function () { sound = !sound; save("gtore-study-sound", sound); b.textContent = sound ? "🔊" : "🔇"; }; });
  }
  var CHEER_OK = ["ナイス！", "いいね！", "すごい！", "その調子！", "バッチリ！", "天才か！？", "完ぺき！"];
  var CHEER_NG = ["おしい！解説を見ればもう大丈夫", "ここで覚えればOK！", "まちがえた所が伸びる所！", "大丈夫、次は取れる！"];
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }

  /* ================= メニュー ================= */
  var session = null;
  function home() {
    session = null;
    var r = rec(), lv = level(xp());
    var nq = 0, okq = 0;
    D.dai.forEach(function (d) { d.qs.forEach(function (q) { nq++; if (r.q[d.X + q.n] === "ok") okq++; }); });
    var nc = D.cards.length, okc = 0;
    D.cards.forEach(function (c) { if (r.cards[c.id] === "ok") okc++; });
    app.innerHTML =
      '<div class="top"><div class="ttl">' + esc(D.school) + "</div>" + '<button class="chipx snd" data-act="snd">' + (sound ? "🔊" : "🔇") + "</button></div>" +
      '<div class="hero"><div class="sc">' + esc(D.school) + " 入試</div><h1>" + esc(D.title) + "<br>タブレット学習</h1>" +
      '<div class="lv"><span class="lvn">Lv.' + lv.lv + '</span><span class="lvbar"><i style="width:' + Math.round(lv.cur / lv.need * 100) + '%"></i></span><span class="small">あと ' + (lv.need - lv.cur) + " XP</span></div></div>" +
      '<div class="modes">' +
      '<button class="mode m1" data-go="ch"><div class="ic">🎯</div><div class="mt">1問ずつチャレンジ</div><div class="md">入試問題を1問ずつ。まちがえたら、その場で解説。<br>わからなければ「もっとくわしく」。</div><div class="rec">正解した問題 ' + okq + " / " + nq + "</div></button>" +
      '<button class="mode m2" data-go="ck"><div class="ic">🧠</div><div class="mt">暗記チェッカー</div><div class="md">この回に出た 単語・熟語・連語・文法 を1問ずつ。<br>最後に、まちがえた問題を覚えて再テスト！</div><div class="rec">覚えた ' + okc + " / " + nc + "</div></button>" +
      "</div>" +
      '<div class="howto">💡 <b>自信がないときは「🤔なんとなくで決定」</b>を押そう。正解でも解説が出るので、「たまたま正解」をなくせるよ。<br>📈 正解すると XP がたまってレベルアップ。連続正解でボーナス！</div>';
    bindTop();
    $("[data-go=ch]").onclick = function () { SND.tap(); chSetup(); };
    $("[data-go=ck]").onclick = function () { SND.tap(); ckSetup(); };
    scrollTo(0, 0);
  }

  /* ================= ① 1問ずつチャレンジ ================= */
  function chSetup() {
    var r = rec();
    var sel = {};
    var h = top("1問ずつチャレンジ") + '<div class="panel"><h2>どの大問をやる？（いくつ選んでもOK）</h2><div class="picks">' +
      '<button class="pick all" data-x="*"><span class="bd">全</span><span class="pt">ぜんぶ通して<span class="pn">' + D.dai.reduce(function (a, d) { return a + d.qs.length; }, 0) + "問</span></span></button>";
    D.dai.forEach(function (d) {
      var ok = d.qs.filter(function (q) { return r.q[d.X + q.n] === "ok"; }).length;
      var st = ok === d.qs.length ? "🏆" : ok ? "⭐".repeat(Math.max(1, Math.round(ok / d.qs.length * 3))) : "";
      h += '<button class="pick" data-x="' + d.X + '"><span class="bd">' + d.X + '</span><span class="pt">' + d.title + '<span class="pn">' + TYPN[d.typ] + " ・ " + d.qs.length + "問　（正解 " + ok + "）</span></span><span class=\"st\">" + st + "</span></button>";
    });
    h += '</div><button class="go" id="start" disabled>スタート！</button></div>';
    app.innerHTML = h; bindTop();
    $$(".pick").forEach(function (b) {
      b.onclick = function () {
        SND.tap();
        var x = b.getAttribute("data-x");
        if (x === "*") { var on = !sel["*"]; sel = {}; if (on) sel["*"] = 1; }
        else { delete sel["*"]; if (sel[x]) delete sel[x]; else sel[x] = 1; }
        $$(".pick").forEach(function (p) { p.setAttribute("aria-pressed", !!sel[p.getAttribute("data-x")]); });
        $("#start").disabled = !Object.keys(sel).length;
      };
    });
    $("#start").onclick = function () {
      var list = [];
      D.dai.forEach(function (d) { if (sel["*"] || sel[d.X]) d.qs.forEach(function (q) { list.push({ d: d, q: q }); }); });
      chStart(list);
    };
    scrollTo(0, 0);
  }
  function chStart(list) {
    session = { kind: "ch", list: list, i: 0, res: [], combo: 0, gain: 0 };
    chShow();
  }
  function markText(s, me) {
    // 本文の (ア) (13) などの印を黄色に。いまの問題の印はオレンジ
    return s.replace(/[（(]\s*([ア-コ]|\d{1,2})\s*[)）]/g, function (m, k) {
      return '<span class="mk' + (me && me.indexOf(k) >= 0 ? " me" : "") + '">(' + k + ")</span>";
    });
  }
  function passageHTML(d, q, show) {
    var me = [];
    var m = strip(q.prob).match(/[（(]\s*([ア-コ]|\d{1,2})\s*[)）]/g) || [];
    m.forEach(function (x) { me.push(x.replace(/[^ア-コ0-9]/g, "")); });
    if (d.typ === "kaiwa") me.push(String(q.n));
    var hit = {};
    if (show) (q.hits || []).forEach(function (h) { hit[h[0] + "-" + h[1]] = 1; });
    var h = "";
    d.paras.forEach(function (p, pi) {
      if (p.t) h += '<div class="ph">' + esc(p.t) + "</div>";
      p.s.forEach(function (s, si) {
        h += '<span class="s' + (hit[pi + "-" + si] ? " hit" : "") + '">' + (s[2] ? '<span class="spk">' + esc(s[2]) + "</span>" : "") + markText(s[0], me) + ' <span class="ja">' + esc(s[1]) + "</span></span> ";
        if (d.typ === "kaiwa") h += "<br>";
      });
    });
    return h;
  }
  function chShow() {
    var s = session, it = s.list[s.i], d = it.d, q = it.q;
    s.sel = null; s.order = [];
    var hasP = d.paras && d.paras.length && (d.typ === "chobun" || d.typ === "kaiwa");
    var prog = '<div class="bar"><i style="width:' + (s.i / s.list.length * 100) + '%"></i></div>';
    var h = top("大問" + d.X + "　" + (s.i + 1) + " / " + s.list.length,
      '<span class="chipx fire" id="combo"' + (s.combo >= 2 ? "" : ' style="display:none"') + ">🔥 " + s.combo + "連続</span>") + prog +
      '<div class="qwrap' + (hasP ? " two" : "") + '">';
    if (hasP) h += '<div class="passage" id="psg">' + passageHTML(d, q, false) + "</div>";
    h += '<div><div class="qcard"><div class="qtag t-' + d.typ + '">大問' + d.X + " (" + q.n + ")　" + TYPN[d.typ] + "</div>";
    h += '<div class="qtext">' + q.prob + "</div>";
    if (q.order) {
      var segs = q.prob.split("<br>");
      h += '<div class="small" style="margin-bottom:6px">下の語を<b>使う順にタップ</b>。まちがえたら上の語をタップするともどせるよ。<b style="color:#ff6a3d">4番目</b>が入試の答え。</div><div class="slots" id="slots"></div><div class="tiles2" id="tiles">' +
        q.opts.map(function (o) { return '<button class="wtile" data-l="' + o.l + '"><span class="lb">' + o.l + "</span>" + o.t + "</button>"; }).join("") + "</div>";
    } else {
      var long = q.opts.some(function (o) { return strip(o.t).length > 18; });
      h += '<div class="opts' + (long || q.opts.length > 4 ? "" : " grid2") + '" id="opts">' +
        q.opts.map(function (o) { return '<button class="opt" data-l="' + o.l + '"><span class="lb">' + o.l + "</span><span>" + (o.t || "") + "</span></button>"; }).join("") + "</div>";
    }
    h += '<div class="decide"><button class="sure" id="sure" disabled>✅ これで決定！<small>自信あり</small></button><button class="maybe" id="maybe" disabled>🤔 なんとなくで決定<small>正解でも解説を見る</small></button></div>';
    h += '</div><div id="after"></div></div></div>';
    app.innerHTML = h; bindTop();
    if (hasP) { var mk = $("#psg .mk.me"); if (mk) setTimeout(function () { var P = $("#psg"); P.scrollTop = mk.offsetTop - P.clientHeight / 3; }, 50); }
    if (q.order) bindOrder(q); else bindOpts();
    $("#sure").onclick = function () { chAnswer(false); };
    $("#maybe").onclick = function () { chAnswer(true); };
    scrollTo(0, 0);
  }
  function bindOpts() {
    $$("#opts .opt").forEach(function (b) {
      b.onclick = function () {
        SND.tap();
        session.sel = b.getAttribute("data-l");
        $$("#opts .opt").forEach(function (x) { x.classList.toggle("sel", x === b); });
        $("#sure").disabled = $("#maybe").disabled = false;
      };
    });
  }
  function bindOrder(q) {
    var segs = q.prob.split("<br>");
    function draw() {
      var o = session.order, n = q.opts.length, h = "";
      for (var i = 0; i < n; i++) {
        var l = o[i], t = l ? q.opts.filter(function (x) { return x.l === l; })[0].t : "　";
        h += '<button class="slot' + (i === 3 ? " four" : "") + (l ? "" : " empty") + '" data-i="' + i + '"><span class="no">' + (i + 1) + "番目</span>" + t + "</button>";
      }
      $("#slots").innerHTML = h;
      $$("#tiles .wtile").forEach(function (b) { b.classList.toggle("used", o.indexOf(b.getAttribute("data-l")) >= 0); });
      $("#sure").disabled = $("#maybe").disabled = o.length !== n;
      $$("#slots .slot").forEach(function (b) {
        b.onclick = function () { var i = +b.getAttribute("data-i"); if (session.order[i]) { session.order.splice(i, 1); SND.tap(); draw(); } };
      });
    }
    $$("#tiles .wtile").forEach(function (b) {
      b.onclick = function () { var l = b.getAttribute("data-l"); if (session.order.indexOf(l) < 0) { session.order.push(l); SND.tap(); draw(); } };
    });
    draw();
  }
  function chAnswer(maybe) {
    var s = session, it = s.list[s.i], d = it.d, q = it.q;
    var ok;
    if (q.order) {
      ok = q.order.every(function (c, i) { return c.l === s.order[i]; });
      s.sel = s.order[3];
    } else ok = s.sel === q.ans;
    $("#sure").disabled = $("#maybe").disabled = true;
    $$(".decide button").forEach(function (b) { b.style.display = "none"; });
    if (!q.order) {
      $$("#opts .opt").forEach(function (b) {
        var l = b.getAttribute("data-l"); b.disabled = true; b.classList.remove("sel");
        if (l === q.ans) b.classList.add("ok"); else if (l === s.sel) b.classList.add("ng"); else b.classList.add("dim");
      });
    } else {
      $$("#tiles .wtile, #slots .slot").forEach(function (b) { b.disabled = true; b.onclick = null; });
      if (!ok) $("#slots").style.animation = "shake .4s";
    }
    var r = rec(); r.q[d.X + q.n] = ok && !maybe ? "ok" : ok ? "mb" : "ng"; setRec(r);
    s.res.push({ d: d, q: q, ok: ok, maybe: maybe });
    var gain = 0, h = "";
    if (ok) {
      s.combo++;
      gain = maybe ? 5 : 10 + Math.min(s.combo - 1, 5) * 2;
      s.gain += gain; addXp(gain);
      if (s.combo >= 3 && !maybe) SND.combo(); else SND.ok();
      if (s.combo === 5 || s.combo === 10) { confetti(80); toast("🔥 " + s.combo + "連続正解！"); }
      h = '<div class="judge ' + (maybe ? "mb" : "ok") + '"><div class="big">' + (maybe ? "⭕ 正解！" : "⭕ " + pick(CHEER_OK)) + '<span class="gain">+' + gain + " XP</span></div>" +
        (maybe ? '<div class="sub">「なんとなく」だったので、解説で<b>なぜ正解か</b>をたしかめよう。</div>' : '<div class="sub">' + (s.combo >= 2 ? "🔥 " + s.combo + "連続正解！" : "自信をもって正解！") + "</div>") + "</div>";
    } else {
      s.combo = 0; SND.ng();
      h = '<div class="judge ng"><div class="big">❌ ざんねん…</div><div class="sub">' + pick(CHEER_NG) + "</div></div>";
    }
    var cb = $("#combo"); if (cb) { cb.style.display = s.combo >= 2 ? "" : "none"; cb.textContent = "🔥 " + s.combo + "連続"; }
    if (!ok || maybe) h += explain1(d, q, s.sel);
    var last = s.i + 1 >= s.list.length;
    h += '<div class="navrow"><button class="go ' + (ok && !maybe ? "" : "blue") + '" id="next">' + (last ? "結果を見る 🏁" : "次の問題へ ▶") + "</button></div>";
    var A = $("#after"); A.innerHTML = h;
    if (!ok || maybe) {
      var P = $("#psg"); if (P) { P.innerHTML = passageHTML(d, q, true); var hh = $("#psg .hit"); if (hh) P.scrollTop = hh.offsetTop - 30; }
      var mb = $("#more"); if (mb) mb.onclick = function () { SND.tap(); mb.remove(); var x = document.createElement("div"); x.innerHTML = explain2(d, q); A.insertBefore(x.firstChild, $(".navrow", A)); bindVis(A); x = $(".exp2", A); if (x) x.scrollIntoView({ behavior: "smooth", block: "start" }); };
      setTimeout(function () { var e = $(".judge", A); if (e) e.scrollIntoView({ behavior: "smooth", block: "start" }); }, 80);
    } else setTimeout(function () { $("#next").scrollIntoView({ behavior: "smooth", block: "center" }); }, 60);
    $("#next").onclick = function () { SND.tap(); s.i++; if (s.i >= s.list.length) chResult(); else chShow(); };
  }
  function optText(q, l) { var o = q.opts.filter(function (x) { return x.l === l; })[0]; return o ? o.t : ""; }
  /* スラッシュ訳：英語のかたまりの下に日本語（2026-12-16 先生の追加依頼） */
  function chunksHTML(ch, spk, hit) {
    return '<div class="sll' + (hit ? " hit" : "") + '">' + (spk ? '<span class="spk2">' + esc(spk) + "</span>" : "") + ch.map(function (c, i) {
      return (i ? '<span class="sla">/</span>' : "") + '<span class="ck' + (c[2] ? " a" : "") + '"><span class="e">' + c[0] + '</span><span class="j">' + c[1] + "</span></span>";
    }).join("") + "</div>";
  }
  function slashBox(d, q) {
    var h = "";
    if (d.paras && d.paras.length && (d.typ === "chobun" || d.typ === "kaiwa")) {
      var hit = {};
      (q.hits || []).forEach(function (x) { hit[x[0] + "-" + x[1]] = 1; });
      d.paras.forEach(function (p, pi) {
        if (p.t) h += '<div class="slp">' + esc(p.t) + "</div>";
        p.s.forEach(function (s, si) {
          var ch = (s[3] || [[s[0], s[1]]]).map(function (c) { return [markText(esc(c[0]), []), esc(c[1]), false]; });
          h += chunksHTML(ch, s[2], hit[pi + "-" + si]);
        });
      });
      return '<div class="slbox"><div class="h">📖 本文の全文スラッシュ訳<span class="small">（黄色＝答えの手がかりの文）</span></div>' + h + "</div>";
    }
    if (q.slash) {
      q.slash.forEach(function (l) { h += chunksHTML(l.ch, l.spk); });
      return '<div class="slbox"><div class="h">📖 英文のスラッシュ訳<span class="small">（赤＝答えの所）</span></div>' + h + "</div>";
    }
    return "";
  }
  function explain1(d, q, mine) {
    var h = '<div class="exp"><h3>📘 解説</h3>';
    var at = optText(q, q.ans);
    h += '<div class="ansb">答え　' + q.ans + (at && !q.order ? "　" + at : "") + "</div>";
    if (q.ask) h += '<div class="ask"><b class="h">やること</b>' + q.ask + "</div>";
    if (q.order) {
      h += '<div class="small">正しい順番（4番目がオレンジ）</div><div class="order-ans">' + q.order.map(function (c, i) {
        return '<span class="' + (i === 3 ? "f" : "") + '">' + optText(q, c.l) + (c.j ? "<small>" + c.j + "</small>" : "") + "</span>";
      }).join("") + "</div>";
      var en = q.prob.split("<br>").pop();
      h += '<div class="kon"><div class="en">' + en.replace(/\(\s*[　 ]?\s*\)/, '<span class="ins">' + q.order.map(function (c) { return optText(q, c.l); }).join(" ") + "</span>") + "</div></div>";
    }
    var longP = d.paras && d.paras.length && (d.typ === "chobun" || d.typ === "kaiwa");
    if (!longP) h += slashBox(d, q);
    (q.hits || []).slice(0, 3).forEach(function (hh, i) {
      var p = d.paras[hh[0]], s = p && p.s[hh[1]];
      if (s) h += '<div class="kon">' + (i ? "" : '<div class="h">📍 本文のここに答えの手がかり</div>') + '<div class="en">' + (s[2] ? s[2] + "：" : "") + esc(s[0]) + '</div><div class="jj">' + esc(s[1]) + "</div></div>";
    });
    if (q.ox && q.ox.length) {
      var pk = q.ox.some(function (r) { return r.hl !== (r.m === "○"); });
      if (pk) h += '<div class="small" style="margin-top:6px">「当てはまらない」問題：本文と<b>合うもの</b>を消して、<b>残ったもの</b>が答え。</div>';
      h += '<div class="oxl">' + q.ox.map(function (r) {
        var good = r.hl;
        return '<div class="oxr' + (good ? " good" : "") + (r.l === mine && !q.order ? " mine" : "") + '"><span class="m">' + (good ? "○" : "×") + "</span><div><b>" + r.l + "</b> " + r.t +
          (r.l === mine && !q.order ? '<span class="mine-l">← あなたの答え</span>' : "") + '<div class="w"><span class="tg">' + esc(WHY[r.why] || r.why || "") + "</span>" + (r.w || "") + "</div></div></div>";
      }).join("") + "</div>";
    }
    (q.miss || []).forEach(function (m) { h += '<div class="miss"><b class="h">⚠ ここで間違える</b>' + m + "</div>"; });
    if (longP) h += slashBox(d, q);
    h += '<button class="more" id="more">🔍 まだわからない → もっとくわしい解説' + (GRAMMAR[d.typ] ? "（図解つき）" : "") + "</button></div>";
    return h;
  }
  function explain2(d, q) {
    var h = '<div class="exp exp2"><h3>🔍 もっとくわしい解説' + (q.vis ? "（図で見る）" : "") + "</h3>";
    if (q.vis) h += visHTML(q.vis);
    h += '<div class="tei">' + q.teinei + "</div></div>";
    return h;
  }
  function chResult() {
    var s = session; s.done = true;
    var n = s.res.length, ok = s.res.filter(function (x) { return x.ok && !x.maybe; }).length, okAll = s.res.filter(function (x) { return x.ok; }).length;
    var p = Math.round(okAll / n * 100);
    var medal = p === 100 ? "🏆" : p >= 80 ? "🥇" : p >= 60 ? "🥈" : p >= 40 ? "🥉" : "💪";
    var msg = p === 100 ? "全問正解！入試本番もこの調子！" : p >= 80 ? "すごい！あと少しで満点！" : p >= 60 ? "いい感じ！まちがえた所をもう一度やれば完ぺき" : "解説を読んだ今がチャンス。もう一度やってみよう！";
    var bad = s.res.filter(function (x) { return !x.ok || x.maybe; });
    var h = top("チャレンジ結果") + '<div class="panel result"><div class="medal">' + medal + '</div><div class="ring" style="--p:' + p + '"><b>' + okAll + '</b><span>/ ' + n + " 問正解</span></div>" +
      '<div class="msg">' + msg + '</div><div class="small">自信ありの正解 ' + ok + " 問 ・ 獲得 +" + s.gain + " XP</div>";
    if (bad.length) {
      h += '<div class="wlist">' + bad.map(function (x) {
        return '<div class="w"><span class="k' + (x.ok ? " mb" : "") + '">' + (x.ok ? "なんとなく" : "まちがい") + "</span>大問" + x.d.X + " (" + x.q.n + ")　" + x.q.ttl + "</div>";
      }).join("") + "</div>";
      h += '<button class="go orange" id="again">🔁 まちがい・なんとなくの ' + bad.length + " 問をもう一度</button>";
    }
    h += '<button class="go ghost" id="menu" style="margin-top:12px">メニューへ</button></div>';
    app.innerHTML = h; bindTop();
    if (p >= 80) { SND.fan(); confetti(150); }
    var b = $("#again"); if (b) b.onclick = function () { chStart(bad.map(function (x) { return { d: x.d, q: x.q }; })); };
    $("#menu").onclick = home;
    var r = rec(); r.best.ch = Math.max(r.best.ch || 0, p); setRec(r);
    scrollTo(0, 0);
  }

  /* ---------- 図解（文法） ---------- */
  function vb(t, role, lab, i, ans) {
    return '<span class="vb r-' + (role || "n") + (ans ? " ans" : "") + '" style="animation-delay:' + (i * 0.35) + 's"><span class="bx">' + t + "</span>" + (lab ? '<span class="lab">' + lab + "</span>" : "") + "</span>";
  }
  function visHTML(v) {
    return '<div class="vis">' + v.map(function (sc, k) {
      var h = '<div class="vsc" data-k="' + k + '"><button class="replay">▶ もう一度</button><div class="vt"><span class="no">' + (k + 1) + "</span>" + (sc.t || "") + "</div>";
      h += '<div class="vbody">' + sceneHTML(sc) + "</div>";
      if (sc.cap) h += '<div class="cap vfade" style="animation-delay:' + capDelay(sc) + 's">' + sc.cap + "</div>";
      return h + "</div>";
    }).join("") + "</div>";
  }
  function capDelay(sc) { var n = (sc.b || sc.p || sc.a || sc.items || sc.bars || sc.pts || []).length; return Math.min(4, n * 0.35 + 0.4); }
  function sceneHTML(sc) {
    var k = sc.k, h = "";
    if (k === "blocks" || k === "pat") {
      var bs = sc.b || sc.p;
      h = '<div class="vrow" data-arr=\'' + JSON.stringify(sc.arr || []) + "'>" + bs.map(function (b, i) { return vb(b[0], b[1], b[2], i, b[3]); }).join("") + "</div>";
      if (sc.arr && sc.arr.length) h = '<div class="arrwrap" style="position:relative">' + h + "</div>";
      if (sc.ex) h += '<div class="vfade" style="margin-top:8px;font-size:17px;animation-delay:' + (bs.length * 0.35) + 's">例）' + sc.ex + "</div>";
    } else if (k === "pair") {
      h = '<div class="vpair">' + (sc.la ? '<span class="lb2">' + sc.la + "</span>" : "") + '<div class="row">' + sc.a.map(function (b, i) { return vb(b[0], null, b[2], i, b[3]).replace("vb r-n", "vb k" + (b[1] || 0)); }).join("") + "</div>" +
        '<div class="eq vfade" style="animation-delay:' + (sc.a.length * 0.35) + 's">' + (sc.eq || "＝ 同じ意味 ＝") + "</div>" + (sc.lb ? '<span class="lb2">' + sc.lb + "</span>" : "") +
        '<div class="row">' + sc.b.map(function (b, i) { return vb(b[0], null, b[2], i + sc.a.length + 1, b[3]).replace("vb r-n", "vb k" + (b[1] || 0)); }).join("") + "</div></div>";
    } else if (k === "time") {
      var W = 600, pts = sc.pts || [];
      h = '<svg class="vsvg" viewBox="0 0 ' + W + ' 130">' +
        '<line x1="20" y1="80" x2="' + (W - 20) + '" y2="80" stroke="#9aa5b5" stroke-width="4" marker-end="url(#ah)"/><defs><marker id="ah" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#9aa5b5"/></marker></defs>' +
        '<text x="22" y="105" font-size="14" fill="#6a7a94">むかし</text><text x="' + (W - 70) + '" y="105" font-size="14" fill="#6a7a94">みらい</text>';
      if (sc.bar) {
        var x1 = 20 + sc.bar[0] / 100 * (W - 40), x2 = 20 + sc.bar[1] / 100 * (W - 40);
        h += '<rect x="' + x1 + '" y="66" width="' + (x2 - x1) + '" height="28" rx="14" fill="#ffb020" opacity=".85" class="vfade" style="animation-delay:.8s"/>' +
          '<text x="' + ((x1 + x2) / 2) + '" y="86" font-size="15" font-weight="800" text-anchor="middle" fill="#fff" class="vfade" style="animation-delay:1s">' + sc.bar[2] + "</text>";
      }
      pts.forEach(function (p, i) {
        var x = 20 + p[0] / 100 * (W - 40);
        h += '<g class="vfade" style="animation-delay:' + (i * 0.35) + 's"><circle cx="' + x + '" cy="80" r="9" fill="' + (p[3] || "#e0263f") + '"/><text x="' + x + '" y="30" font-size="26" text-anchor="middle">' + (p[2] || "") + '</text><text x="' + x + '" y="56" font-size="15" font-weight="800" text-anchor="middle" fill="#1d2433">' + p[1] + "</text></g>";
      });
      h += "</svg>";
    } else if (k === "tbl") {
      h = '<table class="vt2 vfade"><tr>' + sc.h.map(function (x) { return "<th>" + x + "</th>"; }).join("") + "</tr>" + sc.r.map(function (row, ri) {
        return "<tr>" + row.map(function (c, ci) { var hl = (sc.hl || []).some(function (z) { return z[0] === ri && z[1] === ci; }); return '<td class="' + (hl ? "hl" : "") + '">' + c + "</td>"; }).join("") + "</tr>";
      }).join("") + "</table>";
    } else if (k === "pic") {
      h = '<div class="vpic">' + sc.items.map(function (x, i) {
        return x.length === 1 ? '<span class="op vfade" style="animation-delay:' + (i * 0.35) + 's">' + x[0] + "</span>" : '<span class="it vfade" style="animation-delay:' + (i * 0.35) + 's"><span class="e">' + x[0] + '</span><span class="l">' + x[1] + "</span></span>";
      }).join("") + "</div>";
    } else if (k === "cmp") {
      var mx = Math.max.apply(null, sc.bars.map(function (b) { return b[1]; }));
      h = '<div class="vcmp">' + sc.bars.map(function (b, i) {
        return '<div class="r"><span>' + b[0] + '</span><span><span class="b" style="--w:' + Math.round(b[1] / mx * 100) + "%;animation-delay:" + (i * 0.4) + 's">' + (b[2] || "") + "</span></span></div>";
      }).join("") + "</div>";
    }
    return h;
  }
  function drawArrows(sc) {
    $$(".vrow[data-arr]", sc).forEach(function (row) {
      var arr = JSON.parse(row.getAttribute("data-arr") || "[]");
      if (!arr.length) return;
      var old = row.parentNode.querySelector("svg.arr"); if (old) old.remove();
      row.style.marginTop = "46px";
      var bs = $$(".vb .bx", row);
      var W = row.parentNode.clientWidth, H = row.offsetTop + row.offsetHeight;
      function pos(el) { var x = 0, y = 0, e = el; while (e && e !== row.parentNode) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; } return { x: x + el.offsetWidth / 2, y: y }; }
      var svg = '<svg class="vsvg arr" style="position:absolute;left:0;top:0;width:' + W + "px;height:" + H + 'px;pointer-events:none;overflow:visible" viewBox="0 0 ' + W + " " + H + '">';
      svg += '<defs><marker id="ah2" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="10" refY="7" orient="auto"><path d="M0,0 L14,7 L0,14 z" fill="#e84dbb"/></marker></defs>';
      arr.forEach(function (a, i) {
        var A = bs[a[0]], B = bs[a[1]]; if (!A || !B) return;
        var pa = pos(A), pb = pos(B);
        var x1 = pa.x, y1 = pa.y, x2 = pb.x, y2 = pb.y;
        var my = Math.min(y1, y2) - 26 - Math.min(40, Math.abs(x2 - x1) / 8);
        svg += '<path class="dr" style="animation-delay:' + (1 + i * 0.5) + 's" d="M' + x1 + "," + y1 + " C" + x1 + "," + my + " " + x2 + "," + my + " " + x2 + "," + (y2 - 2) + '" fill="none" stroke="#e84dbb" stroke-width="3.5" marker-end="url(#ah2)"/>';
        if (a[2]) svg += '<text class="vfade" style="animation-delay:' + (1.4 + i * 0.5) + 's" x="' + ((x1 + x2) / 2) + '" y="' + (my + 8) + '" text-anchor="middle" font-size="14" font-weight="800" fill="#b0207f" paint-order="stroke" stroke="#fbf9ff" stroke-width="4">' + a[2] + "</text>";
      });
      svg += "</svg>";
      row.parentNode.insertAdjacentHTML("afterbegin", svg);
    });
  }
  function bindVis(root) {
    $$(".vsc", root).forEach(function (sc) {
      setTimeout(function () { drawArrows(sc); }, 30);
      $(".replay", sc).onclick = function () {
        var b = $(".vbody", sc), c = $(".cap", sc);
        var hb = b.innerHTML; b.innerHTML = ""; void b.offsetWidth; b.innerHTML = hb.replace(/<svg class="vsvg arr"[\s\S]*?<\/svg>/, "");
        if (c) { c.classList.remove("vfade"); void c.offsetWidth; c.classList.add("vfade"); }
        setTimeout(function () { drawArrows(sc); }, 30);
      };
    });
  }

  /* ================= ② 暗記チェッカー ================= */
  function ckSetup() {
    var r = rec(), cats = {};
    D.cards.forEach(function (c) { cats[c.cat] = cats[c.cat] || { n: 0, ok: 0 }; cats[c.cat].n++; if (r.cards[c.id] === "ok") cats[c.cat].ok++; });
    var sel = { cat: "*", n: 10, only: false };
    var ICON = { "単語": "🔤", "熟語・連語": "🧩", "文法": "📐" };
    var h = top("暗記チェッカー") + '<div class="panel"><h2>何を覚える？</h2><div class="picks">' +
      '<button class="pick all" data-c="*" aria-pressed="true"><span class="bd">全</span><span class="pt">ぜんぶまぜる<span class="pn">' + D.cards.length + "問</span></span></button>" +
      Object.keys(cats).map(function (k) {
        return '<button class="pick" data-c="' + k + '"><span class="bd">' + (ICON[k] || "★") + '</span><span class="pt">' + k + '<span class="pn">' + cats[k].n + "問　（覚えた " + cats[k].ok + "）</span></span></button>";
      }).join("") + '</div><h2 style="margin-top:14px">何問やる？</h2><div class="seg" id="num">' +
      [10, 20, 0].map(function (n) { return '<button data-n="' + n + '" aria-pressed="' + (n === 10) + '">' + (n ? n + "問" : "ぜんぶ") + "</button>"; }).join("") +
      '<button data-only="1" aria-pressed="false">まだ覚えていない問題だけ</button></div><button class="go" id="start">スタート！</button></div>';
    app.innerHTML = h; bindTop();
    $$(".pick").forEach(function (b) { b.onclick = function () { SND.tap(); sel.cat = b.getAttribute("data-c"); $$(".pick").forEach(function (p) { p.setAttribute("aria-pressed", p === b); }); }; });
    $$("#num button[data-n]").forEach(function (b) { b.onclick = function () { SND.tap(); sel.n = +b.getAttribute("data-n"); $$("#num button[data-n]").forEach(function (p) { p.setAttribute("aria-pressed", p === b); }); }; });
    $("#num button[data-only]").onclick = function () { sel.only = !sel.only; this.setAttribute("aria-pressed", sel.only); };
    $("#start").onclick = function () {
      var r2 = rec();
      var list = D.cards.filter(function (c) { return (sel.cat === "*" || c.cat === sel.cat) && (!sel.only || r2.cards[c.id] !== "ok"); });
      if (!list.length) { toast("ぜんぶ覚えています！🎉"); return; }
      list = shuffle(list); if (sel.n) list = list.slice(0, sel.n);
      ckStart(list, 1);
    };
    scrollTo(0, 0);
  }
  function ckStart(list, round) {
    session = { kind: "ck", list: list, i: 0, wrong: [], combo: 0, gain: 0, round: round };
    ckShow();
  }
  function ckShow() {
    var s = session, c = s.list[s.i];
    var order = shuffle(c.opts.map(function (o, i) { return i; }));
    var isWord = c.cat !== "文法";
    var h = top("暗記チェッカー" + (s.round > 1 ? "（再テスト " + (s.round - 1) + "回目）" : "") + "　" + (s.i + 1) + " / " + s.list.length,
      '<span class="chipx fire" id="combo"' + (s.combo >= 2 ? "" : ' style="display:none"') + ">🔥 " + s.combo + "</span>") +
      '<div class="bar"><i style="width:' + (s.i / s.list.length * 100) + '%"></i></div>' +
      '<div class="qcard"><div class="qtag t-' + (isWord ? "kaiwa" : "tekigo") + '">' + c.cat + (isWord ? "　意味はどれ？" : "") + "</div>" +
      '<div class="kq' + (isWord ? "" : " small") + '">' + c.q + "</div>" + (c.kana ? '<div class="kqkana" id="kqk" hidden>' + esc(c.kana) + "</div>" : "") + (c.say ? '<div style="text-align:center"><button class="say" id="say">🔊 発音を聞く</button></div>' : "") +
      '<div class="opts" id="opts" style="margin-top:12px">' + order.map(function (i, k) {
        return '<button class="opt" data-i="' + i + '"><span class="lb">' + "ABCD"[k] + "</span><span>" + c.opts[i] + "</span></button>";
      }).join("") + '</div><div id="after"></div></div>';
    app.innerHTML = h; bindTop();
    var sb = $("#say"); if (sb) sb.onclick = function () { speak(c.say); };
    $$("#opts .opt").forEach(function (b) { b.onclick = function () { ckAnswer(+b.getAttribute("data-i")); }; });
    scrollTo(0, 0);
  }
  function ckAnswer(i) {
    var s = session, c = s.list[s.i], ok = i === c.a;
    $$("#opts .opt").forEach(function (b) {
      var k = +b.getAttribute("data-i");
      if (k === c.a) b.classList.add("ok"); else if (k === i) b.classList.add("ng"); else b.classList.add("dim");
      // 答えの画面：選択肢それぞれの発音（単語・熟語＝その意味の英語とカタカナ、文法＝英語の選択肢のカタカナ）
      var en = "", ka = "";
      if (c.ow && c.ow[k]) { en = c.ow[k][0]; ka = c.ow[k][1]; }
      else if (c.ok && c.ok[k]) { en = c.opts[k].replace(/<[^>]+>/g, ""); ka = c.ok[k]; }
      b.classList.add("done");
      if (ka || en) {
        var p = document.createElement("span"); p.className = "pron";
        p.innerHTML = (c.ow ? "<b>" + esc(en) + "</b>" : "") + (ka ? '<span class="kana">' + esc(ka) + "</span>" : "") + ' <span class="spk">🔊</span>';
        b.lastChild.appendChild(p);
        var say = en.replace(/[^A-Za-z' ]+/g, " ").replace(/ +/g, " ").trim();
        b.onclick = function () { speak(say); };
      } else b.onclick = null;
    });
    var r = rec(); r.cards[c.id] = ok ? "ok" : "ng"; setRec(r);
    var A = $("#after"), last = s.i + 1 >= s.list.length;
    function next() { s.i++; if (s.i >= s.list.length) ckResult(); else ckShow(); }
    if (ok) {
      s.combo++; var g = 4 + Math.min(s.combo - 1, 5); s.gain += g; addXp(g);
      if (s.combo >= 3) SND.combo(); else SND.ok();
      if (s.combo === 10) { confetti(80); toast("🔥 10連続！"); }
      A.innerHTML = '<div class="judge ok"><div class="big">⭕ ' + pick(CHEER_OK) + '<span class="gain">+' + g + " XP</span></div></div>" +
        '<div class="ptip">🔊 選択肢をタップすると発音が聞けるよ</div>' +
        '<button class="go blue" id="next" style="margin-top:10px">' + (last ? "結果を見る 🏁" : "次へ ▶") + "</button>";
      if (c.say) speak(c.say);
      $("#next").onclick = function () { SND.tap(); next(); };
    } else {
      s.combo = 0; SND.ng(); s.wrong.push(c);
      A.innerHTML = '<div class="judge ng"><div class="big">❌ 正解は…</div></div><div class="kmemo">' + c.memo + "</div>" +
        '<div class="ptip">🔊 選択肢をタップすると発音が聞けるよ</div>' +
        '<button class="go blue" id="next" style="margin-top:12px">' + (last ? "結果を見る 🏁" : "次へ ▶") + "</button>";
      if (c.say) speak(c.say);
      $("#next").onclick = function () { SND.tap(); next(); };
      setTimeout(function () { $("#next").scrollIntoView({ behavior: "smooth", block: "center" }); }, 60);
    }
    var qk = $("#kqk"); if (qk) qk.hidden = false;
    var cb = $("#combo"); if (cb) { cb.style.display = s.combo >= 2 ? "" : "none"; cb.textContent = "🔥 " + s.combo; }
  }
  function ckResult() {
    var s = session, n = s.list.length, ok = n - s.wrong.length, p = Math.round(ok / n * 100);
    var medal = p === 100 ? "🏆" : p >= 80 ? "🥇" : p >= 60 ? "🥈" : "💪";
    var h = top("暗記チェッカー 結果") + '<div class="panel result"><div class="medal">' + medal + '</div><div class="ring" style="--p:' + p + '"><b>' + ok + "</b><span>/ " + n + " 問正解</span></div>";
    if (!s.wrong.length) {
      s.done = true;
      h += '<div class="msg">' + (s.round > 1 ? "まちがえた問題、ぜんぶ覚えた！🎉" : "全問正解！カンペキ！") + '</div><div class="small">獲得 +' + s.gain + ' XP</div><button class="go" id="again">もう一度チャレンジ</button><button class="go ghost" id="menu" style="margin-top:12px">メニューへ</button></div>';
      app.innerHTML = h; bindTop(); SND.fan(); confetti(160);
      $("#again").onclick = ckSetup; $("#menu").onclick = home;
    } else {
      h += '<div class="msg">まちがえた ' + s.wrong.length + " 問を覚えよう！</div>" +
        '<div class="wlist">' + s.wrong.map(function (c) { return '<div class="w"><span class="k">' + c.cat + "</span>" + (c.cat === "文法" ? strip(c.memo).slice(0, 40) : c.q + "　→　" + c.opts[c.a]) + "</div>"; }).join("") + "</div>" +
        '<button class="go orange" id="mem">🧠 まちがえた問題を覚える（1問ずつ）</button></div>';
      app.innerHTML = h; bindTop();
      $("#mem").onclick = function () { memorize(s.wrong.slice(), s.round); };
    }
    scrollTo(0, 0);
  }
  function memorize(list, round) {
    session = { kind: "mem", list: list, i: 0, round: round };
    (function show() {
      var s = session, c = s.list[s.i], isWord = c.cat !== "文法";
      var h = top("覚えよう " + (s.i + 1) + " / " + s.list.length) + '<div class="bar"><i style="width:' + (s.i / s.list.length * 100) + '%"></i></div>' +
        '<div class="flash"><div class="cnt">' + c.cat + "</div>" +
        '<div class="fq' + (isWord ? "" : " small") + '">' + c.q + "</div>" + (c.kana ? '<div class="kana">' + esc(c.kana) + "</div>" : "") +
        (c.say ? '<button class="say" id="say">🔊 発音を聞く</button>' : "") +
        '<div class="fa">' + (isWord ? "＝ " + c.opts[c.a] : "答え：" + c.opts[c.a]) + "</div>" + (isWord ? (c.ex ? '<div class="memo">' + c.ex + "</div>" : "") : '<div class="memo">' + c.memo + "</div>") +
        '<div class="small" style="margin-top:10px">声に出して3回言ってみよう！（目をとじて言えたら覚えた）</div></div>' +
        '<button class="go" id="ok" style="margin-top:14px">' + (s.i + 1 >= s.list.length ? "覚えた！→ 再テストへ 🔥" : "覚えた！ 次へ ▶") + "</button>";
      app.innerHTML = h; bindTop();
      if (c.say) { speak(c.say); $("#say").onclick = function () { speak(c.say); }; }
      $("#ok").onclick = function () {
        SND.tap(); s.i++;
        if (s.i >= s.list.length) { toast("再テスト！まちがえた問題だけ出るよ"); ckStart(shuffle(list), round + 1); } else show();
      };
      scrollTo(0, 0);
    })();
  }

  /* ---------- 読みこみ ---------- */
  var src = app.getAttribute("data-src");
  fetch(src).then(function (r) { return r.json(); }).then(function (d) {
    D = d; SID = d.id; home();
  }).catch(function () { app.innerHTML = '<div class="panel">読みこめませんでした。通信を確認して、もう一度開いてください。</div>'; });
})();
