/* 英語タブレット学習アプリ（入試過去問 1問ずつ ＋ 暗記チェッカー）
   データは各年度の *-data.js が window.APP に入れる。ここは共通のしくみ。
   記録は生徒の端末の localStorage だけ（サーバーには送らない）。 */
(function () {
  "use strict";
  var KANA = ["ア", "イ", "ウ", "エ", "オ"];

  /* ---------- 図解の部品（データから使う） ---------- */
  var V = window.V = {
    // [[英語, 意味, 色0-4], ...]  色 1青 2緑 3紫 4赤（注目）
    blk: function (arr) {
      return '<div class="blk">' + arr.map(function (x) {
        if (typeof x === "string") return '<div class="op">' + x + "</div>";
        return '<div class="c k' + (x[2] || 0) + '"><b>' + x[0] + "</b><span>" + (x[1] || "") + "</span></div>";
      }).join("") + "</div>";
    },
    arw: function (t) { return '<div class="arw">⬇' + (t ? "<small>" + t + "</small>" : "") + "</div>"; },
    fml: function (en, ja) { return '<div class="fml"><span class="en">' + en + '</span><span class="eq">＝</span><span class="j">' + ja + "</span></div>"; },
    cmp: function (arr) {   // [[ "o"|"x"|"", 見出し, 中身], ...]
      return '<div class="cmp">' + arr.map(function (x) { return '<div class="' + x[0] + '"><div class="h">' + x[1] + "</div>" + x[2] + "</div>"; }).join("") + "</div>";
    },
    vt: function (head, rows) {   // 行の先頭が ">" なら正解の行。セル "○" "×" は色つき
      return '<table class="vt"><tr>' + head.map(function (h) { return "<th>" + h + "</th>"; }).join("") + "</tr>" +
        rows.map(function (r) {
          var ok = String(r[0]).charAt(0) === ">";
          return "<tr" + (ok ? ' class="o"' : "") + ">" + r.map(function (c, i) {
            c = i === 0 ? String(c).replace(/^>/, "") : String(c);
            var cl = c.charAt(0) === "○" ? ' class="o"' : c.charAt(0) === "×" ? ' class="x"' : "";
            return "<td" + cl + ">" + c + "</td>";
          }).join("") + "</tr>";
        }).join("") + "</table>";
    },
    pics: function (arr) {   // [[絵文字, 英語, 意味, ok?], ...]
      return '<div class="pics">' + arr.map(function (x) {
        return '<div class="' + (x[3] ? "o" : "") + '"><div class="e">' + x[0] + '</div><div class="w">' + x[1] + '</div><div class="s">' + x[2] + "</div></div>";
      }).join("") + "</div>";
    },
    tl: function (arr) {   // [[年, 説明, on?], ...]
      return '<div class="tl">' + arr.map(function (x) {
        return '<div class="pt2' + (x[2] ? " on" : "") + '"><span class="dot"></span><div class="y">' + x[0] + '</div><div class="l">' + x[1] + "</div></div>";
      }).join("") + "</div>";
    },
    stp: function (arr) {
      return arr.map(function (x, i) { return '<div class="stp"><div class="n">' + (i + 1) + '</div><div class="b">' + x + "</div></div>"; }).join("");
    },
    // スラッシュ訳：英語を " / " で区切り、区切りごとに下に日本語（先生の指示：2026-12-16）
    sl: function (en, ja, lab, ev) {
      var E = String(en).split(" / "), J = String(ja || "").split(" / ");
      return '<div class="sl' + (ev ? " ev" : "") + '">' + (lab ? '<span class="lab">' + lab + "</span>" : "") +
        E.map(function (e, i) {
          return (i ? '<span class="s">/</span>' : "") + '<span class="u"><span class="e en">' + e + '</span><span class="j">' + (J[i] || "") + "</span></span>";
        }).join("") + "</div>";
    },
    clock: function (h, m, label, color) {
      var a = (m / 60) * 360, b = ((h % 12) / 12) * 360 + (m / 60) * 30;
      var tick = "";
      for (var i = 1; i <= 12; i++) {
        var t = (i / 12) * Math.PI * 2;
        tick += '<text x="' + (50 + 37 * Math.sin(t)).toFixed(1) + '" y="' + (54 - 37 * Math.cos(t)).toFixed(1) + '" font-size="10" text-anchor="middle" font-weight="700" fill="#495057">' + i + "</text>";
      }
      return '<div style="display:inline-block;text-align:center;margin:4px 8px;vertical-align:top"><svg width="118" height="118" viewBox="0 0 100 100">' +
        '<circle cx="50" cy="50" r="46" fill="#fff" stroke="' + (color || "#4f46e5") + '" stroke-width="4"/>' + tick +
        (m >= 30 && color ? '<path d="M50 50 L50 8 A42 42 0 0 1 ' + (50 + 42 * Math.sin(a * Math.PI / 180)).toFixed(1) + " " + (50 - 42 * Math.cos(a * Math.PI / 180)).toFixed(1) + ' Z" fill="' + color + '" opacity=".18"/>' : "") +
        '<line x1="50" y1="50" x2="' + (50 + 22 * Math.sin(b * Math.PI / 180)).toFixed(1) + '" y2="' + (50 - 22 * Math.cos(b * Math.PI / 180)).toFixed(1) + '" stroke="#212529" stroke-width="5" stroke-linecap="round"/>' +
        '<line x1="50" y1="50" x2="' + (50 + 33 * Math.sin(a * Math.PI / 180)).toFixed(1) + '" y2="' + (50 - 33 * Math.cos(a * Math.PI / 180)).toFixed(1) + '" stroke="' + (color || "#495057") + '" stroke-width="3" stroke-linecap="round"/>' +
        '<circle cx="50" cy="50" r="3.5" fill="#212529"/></svg><div style="font-weight:900">' + (label || "") + "</div></div>";
    }
  };

  /* ---------- 共通 ---------- */
  var A, app, fx, KEY, store;
  function $(s, r) { return (r || document).querySelector(s); }
  function plain(t) { return String(t).split(" / ").join(" "); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {} }

  // 効果音（WebAudio。🔊で切りかえ）
  var ac = null;
  function tone(seq) {
    if (store.mute) return;
    try {
      ac = ac || new (window.AudioContext || window.webkitAudioContext)();
      var t = ac.currentTime;
      seq.forEach(function (s) {
        var o = ac.createOscillator(), g = ac.createGain();
        o.type = s[2] || "triangle"; o.frequency.value = s[0];
        g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.18, t + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t + s[1]);
        o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + s[1] + 0.02); t += s[1] * 0.8;
      });
    } catch (e) {}
  }
  var SND = {
    ok: function () { tone([[660, .12], [880, .12], [1320, .2]]); },
    ng: function () { tone([[300, .18, "sawtooth"], [220, .25, "sawtooth"]]); },
    fin: function () { tone([[523, .14], [659, .14], [784, .14], [1047, .35]]); }
  };
  function floatIcon(s) { var d = document.createElement("div"); d.className = "float"; d.textContent = s; document.body.appendChild(d); setTimeout(function () { d.remove(); }, 1000); }

  // 紙ふぶき（正解のとき・終わったとき）
  function confetti(n) {
    if (!fx) return;
    var c = fx.getContext("2d"), W = fx.width = innerWidth, H = fx.height = innerHeight, ps = [];
    var cols = ["#ff6b6b", "#ffd43b", "#51cf66", "#339af0", "#cc5de8", "#ff922b"];
    for (var i = 0; i < n; i++) ps.push({ x: W / 2 + (Math.random() - .5) * W * .3, y: H * .35, vx: (Math.random() - .5) * 14, vy: -Math.random() * 12 - 4, r: Math.random() * 6 + 4, c: cols[i % cols.length], a: Math.random() * 6 });
    var f = 0;
    (function step() {
      c.clearRect(0, 0, W, H);
      ps.forEach(function (p) { p.x += p.vx; p.y += p.vy; p.vy += .45; p.a += .2; c.fillStyle = p.c; c.save(); c.translate(p.x, p.y); c.rotate(p.a); c.fillRect(-p.r, -p.r / 2, p.r * 2, p.r); c.restore(); });
      if (++f < 70) requestAnimationFrame(step); else c.clearRect(0, 0, W, H);
    })();
  }

  function topBar(extra) {
    return '<div class="top"><button class="home" data-act="home">◀ ホーム</button><span class="ttl">' + esc(A.short || A.title) + '</span><span class="sp"></span>' +
      (extra || "") + '<button class="snd" data-act="snd" aria-label="音">' + (store.mute ? "🔇" : "🔊") + "</button></div>";
  }

  /* ---------- 問題の一覧 ---------- */
  var QS = [];
  function buildQs() {
    QS = [];
    A.daimon.forEach(function (d) {
      d.qs.forEach(function (q, i) { q.d = d; q.i = i; q.id = d.n + "-" + (i + 1); QS.push(q); });
    });
  }

  /* ---------- ホーム ---------- */
  function home() {
    var rec = store.rec || {};
    var best = store.best != null ? "ベスト：" + store.best + " / " + QS.length + "問正解" : "まだ挑戦していません";
    var cbest = store.cbest != null ? "ベスト：" + store.cbest + "%　覚えた数：" + Object.keys(store.mastered || {}).length + " / " + A.vocab.length : "まだ挑戦していません";
    var dl = A.daimon.map(function (d) {
      var r = rec[d.n];
      return '<button class="dbtn" data-act="startd" data-d="' + d.n + '">大問' + d.n + " " + esc(d.title) +
        "<small>" + d.qs.length + "問" + (r != null ? '　<span class="done">前回 ' + r + "/" + d.qs.length + "</span>" : "") + "</small></button>";
    }).join("");
    app.innerHTML = '<div class="top"><span class="sp"></span><button class="snd" data-act="snd">' + (store.mute ? "🔇" : "🔊") + "</button></div>" +
      '<div class="hero"><h1>' + esc(A.title) + "</h1><p>1問ずつ・タップで答える英語トレーニング</p>" +
      (store.xp ? '<p style="margin-top:8px"><span class="pill">⭐ これまでのポイント ' + store.xp + "</span></p>" : "") + "</div>" +
      '<div class="modes">' +
      '<div class="mode"><div class="ic">🎯</div><h2>過去問チャレンジ</h2><p>本番の問題を1問ずつ。まちがえたら解説が出るよ。<br>自信がないときは「🤔なんとなく」にチェック！</p>' +
      '<div class="best">' + best + '</div><button class="go" data-act="startall">全部の問題でスタート ▶</button>' +
      '<p style="margin-top:12px">大問をえらんで練習：</p><div class="dlist">' + dl + "</div></div>" +
      '<div class="mode"><div class="ic">🧠</div><h2>暗記チェッカー</h2><p>この年度の問題に出た 文法・熟語・連語・単語 を1問ずつチェック。<br>まちがえた問題は最後にまとめて覚えて、もう一度テスト！</p>' +
      '<div class="best">' + cbest + '</div>' +
      '<div class="dlist" style="margin-bottom:4px">' +
      [["all", "ぜんぶ"], ["文法", "文法"], ["熟語", "熟語・連語"], ["単語", "単語"]].map(function (c) {
        var n = c[0] === "all" ? A.vocab.length : A.vocab.filter(function (v) { return v.c === c[0]; }).length;
        return '<button class="dbtn" data-act="check" data-c="' + c[0] + '">' + c[1] + "<small>" + n + "問</small></button>";
      }).join("") + "</div></div></div>" +
      '<p class="note">記録はこのタブレットの中だけに残ります。</p>';
  }

  /* ---------- 過去問チャレンジ ---------- */
  var S = null;   // { list:[q], k, res:[], combo, pts, sel, maybe, done, retry }
  function startQuiz(list, label) {
    S = { list: list, k: 0, res: [], combo: 0, pts: 0, sel: null, ord: [], maybe: false, done: false, label: label };
    showQ();
  }
  function passageHTML(d, q) {
    if (!d.passage) return "";
    var ln = d.passage.lines.map(function (l) {
      if (l.p) return '<div class="para">' + l.p + "</div>";
      if (l.html) return S.done ? l.html.split('class="mq" data-q="' + (q.i + 1) + '"').join('class="mq hl" data-ev="1" data-q="' + (q.i + 1) + '"') : l.html;
      var ev = S.done && l.id && l.id.indexOf(q.i + 1) >= 0;
      if (S.ja) return '<div' + (ev ? ' data-ev="1"' : "") + ">" + V.sl(l.en, l.ja, l.spk, ev) + "</div>";
      return '<div class="ln' + (ev ? " ev" : "") + '"' + (ev ? ' data-ev="1"' : "") + ">" + (l.spk ? '<span class="spk">' + l.spk + "</span>" : "") +
        '<span class="en">' + plain(l.en) + '</span><span class="ja">' + plain(l.ja) + "</span></div>";
    }).join("");
    var words = d.words ? '<div style="margin-top:10px;font-size:14px;line-height:1.7"><b>単語ヒント</b>：' +
      d.words.map(function (w) { return '<span class="en">' + w[0] + "</span>（" + w[2] + "）"; }).join("　") + "</div>" : "";
    return '<div class="card pcol' + (S.popen ? "" : " closed") + '"><div class="passage' + (S.ja ? " showja" : "") + '" id="psg"><h3>📖 ' + d.passage.title + "</h3>" +
      '<button class="mini' + (S.ja ? " on" : "") + '" data-act="ja">スラッシュ訳を見る</button><button class="mini' + (S.wd ? " on" : "") + '" data-act="wd">単語ヒント</button>' +
      ln + (S.wd ? words : "") + "</div></div>";
  }
  function showQ() {
    var q = S.list[S.k], d = q.d;
    var pct = Math.round((S.k / S.list.length) * 100);
    var extra = '<span class="pill">' + (S.k + 1) + " / " + S.list.length + "</span>" +
      (S.combo >= 2 ? '<span class="pill fire">🔥 ' + S.combo + "連続</span>" : "") + '<span class="pill">⭐ ' + S.pts + "</span>";
    var body = "";
    var tagc = q.g ? "g" : d.passage ? "i" : "w";
    body += '<div class="card"><span class="tag">大問' + d.n + "</span><span class=\"tag " + tagc + '">' + esc(d.title) + "</span>" +
      (q.g ? '<span class="tag g">文法</span>' : "") +
      (d.passage ? '<button class="mini pbtn' + (S.popen ? " on" : "") + '" data-act="popen" style="margin-left:4px">📖 本文を' + (S.popen ? "とじる" : "読む") + "</button>" : "") +
      '<div class="qno">' + q.s + "</div>" + (d.lead && q.i === 0 && !S.done ? '<div style="font-size:14px;color:#5b6080;font-weight:700;margin-bottom:6px">' + d.lead + "</div>" : "") +
      '<div class="qtext">' + q.q + "</div>";
    if (q.order) {
      body += '<div class="slots' + (S.done ? (S.ok ? " sok" : " sng") : "") + '" id="slots">' + (S.ord.length ? S.ord.map(function (ix, j) { return '<button class="chip" data-act="unord" data-j="' + j + '"><span class="k">' + KANA[ix] + "</span>" + q.order[ix] + "</button>"; }).join("") : '<span class="ph">下の語句を、正しい順にタップしよう</span>') +
        (q.tail ? '<span class="en" style="font-size:19px;font-weight:700">' + q.tail + "</span>" : "") + "</div>" +
        (S.done ? "" : '<div class="bank">' + q.order.map(function (w, ix) {
          var used = S.ord.indexOf(ix) >= 0;
          var cls = S.done ? "" : used ? " used" : "";
          return '<button class="chip' + cls + '" data-act="ord" data-x="' + ix + '"><span class="k">' + KANA[ix] + "</span>" + w + "</button>";
        }).join("") + "</div>");
    } else {
      var short = q.ch.every(function (c) { return c.replace(/<[^>]+>/g, "").length < 22; });
      body += '<div class="choices' + (short ? " short" : "") + '">' + q.ch.map(function (c, ix) {
        var cl = "";
        if (S.done) { cl = ix === q.a ? " ok" : ix === S.sel ? " ng" : " dim"; }
        else if (ix === S.sel) cl = " sel";
        var mk = S.done ? (ix === q.a ? '<span class="mark">⭕</span>' : ix === S.sel ? '<span class="mark">❌</span>' : "") : "";
        return '<button class="ch' + cl + '" data-act="sel" data-x="' + ix + '"' + (S.done ? " disabled" : "") + '><span class="k">' + KANA[ix] + "</span><span>" + c + "</span>" + mk + "</button>";
      }).join("") + "</div>";
    }
    if (!S.done) {
      body += '<button class="maybe' + (S.maybe ? " on" : "") + '" data-act="maybe"><span class="box">' + (S.maybe ? "✔" : "") + "</span><span>🤔 なんとなくそう思う<small>自信がないときはチェック。正解でも解説が出るよ</small></span></button>" +
        '<button class="go" data-act="answer"' + ((q.order ? S.ord.length === q.order.length : S.sel != null) ? "" : " disabled") + ">これで答える！</button>";
    } else {
      body += resultHTML(q);
    }
    body += "</div>";
    var hasP = !!d.passage;
    app.innerHTML = topBar(extra) + '<div class="bar"><i style="width:' + pct + '%"></i></div>' +
      '<div class="wrap2' + (hasP ? " has-p" : "") + '">' + (hasP ? passageHTML(d, q) : "") + "<div>" + body + "</div></div>";
    if (S.done) {
      var ev = document.querySelector('#psg [data-ev]');
      var pc = document.querySelector(".pcol");
      if (ev && pc && innerWidth >= 860) pc.scrollTop = Math.max(0, ev.offsetTop - pc.offsetTop - 120);
    }
  }
  function isRight(q) {
    if (q.order) return S.ord.join(",") === q.a.join(",");
    return S.sel === q.a;
  }
  function answer() {
    var q = S.list[S.k];
    var ok = isRight(q);
    S.done = true; S.ok = ok; S.showKai = !ok || S.maybe; S.showMore = false;
    S.res.push({ q: q, ok: ok, maybe: S.maybe });
    if (ok) {
      S.combo++; var add = 10 + Math.min(S.combo - 1, 5) * 2; if (S.maybe) add = 6; S.pts += add;
      SND.ok(); confetti(S.combo >= 3 ? 90 : 45); floatIcon(S.combo >= 3 ? "🔥" : "⭕");
    } else { S.combo = 0; SND.ng(); floatIcon("❌"); }
    showQ();
    if (!ok) { var c = $(".card:last-child") || $(".card"); }
    var r = $(".res"); if (r && r.scrollIntoView) r.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  function kaiHTML(q) {
    var k = q.kai, h = '<div class="kai"><h4>💡 解説</h4>';
    h += '答え：<span class="ans">' + (q.order ? q.a.map(function (i) { return KANA[i]; }).join(" → ") : KANA[q.a] + "　" + q.ch[q.a].replace(/<[^>]+>/g, "")) + "</span>";
    if (k.done) h += '<div style="margin-top:6px" class="en"><b>' + k.done + "</b></div>";
    if (k.pt) h += '<div class="pt">' + k.pt + "</div>";
    if (q.d.passage && q.d.passage.lines.some(function (l) { return l.id && l.id.indexOf(q.i + 1) >= 0; })) {
      h += '<div style="font-weight:800;margin-top:6px">📖 本文の答えが書いてある所</div>';
      q.d.passage.lines.forEach(function (l) {
        if (l.id && l.id.indexOf(q.i + 1) >= 0) h += V.sl(l.en, l.ja, l.spk, true);
      });
    }
    if (k.ox) h += '<ul class="oxl">' + k.ox.map(function (t, i) {
      var o = q.order ? false : i === q.a;
      return '<li class="' + (o ? "o" : "x") + '"><span class="m">' + (o ? "○" : "×") + "</span><span><b>" + KANA[i] + "</b>　" + t + "</span></li>";
    }).join("") + "</ul>";
    if (k.miss) h += '<div class="miss"><b>⚠ まちがえやすい！</b>　' + k.miss + "</div>";
    h += trHTML(q);
    return h + "</div>";
  }
  // 英文の和訳（スラッシュ訳）：問題の英文・英語の選択肢、長文は本文ぜんぶ（先生の指示：2026-12-16）
  function trHTML(q, part) {
    var h = "";
    if (part === "p") return passTrHTML(q);
    if (q.tr && q.tr.length) {
      h += '<div class="trbox"><h5>📝 英文の和訳（スラッシュ訳）</h5>' + q.tr.map(function (t) { return V.sl(t[0], t[1], t[2]); }).join("") + "</div>";
    }
    return h;
  }
  function passTrHTML(q) {
    var h = "";
    if (q.d.passage) {
      h += '<details class="trbox card2" open><summary>📖 本文ぜんぶの和訳（スラッシュ訳）</summary>' + q.d.passage.lines.map(function (l) {
        if (l.p) return '<div class="para">' + l.p + "</div>";
        if (!l.en) return "";
        return V.sl(l.en, l.ja, l.spk, l.id && l.id.indexOf(q.i + 1) >= 0);
      }).join("") + "</details>";
    }
    return h;
  }
  function resultHTML(q) {
    var h = "";
    if (S.ok && !S.maybe) h += '<div class="res ok"><span class="big">⭕</span><span>正解！' + (S.combo >= 3 ? " " + S.combo + "問連続！すごい！" : " ナイス！") + "</span></div>";
    else if (S.ok) h += '<div class="res mb"><span class="big">⭕</span><span>正解！<small>でも「なんとなく」だったから、解説で理由をたしかめよう</small></span></div>';
    else h += '<div class="res ng"><span class="big">❌</span><span>おしい！<small>解説を読んで、理由をつかもう</small></span></div>';
    if (S.showKai) h += kaiHTML(q);
    if (S.showKai && q.more && !S.showMore) h += '<button class="go more" data-act="more">🔍 まだよくわからない → さらに詳しい解説</button>';
    if (S.showMore) h += '<div class="more"><h4>🔍 さらに詳しい解説' + (q.g ? "（図でわかる文法）" : "") + "</h4>" + q.more + "</div>";
    if (!S.showKai && S.ok) h += '<button class="go sub" data-act="peek" style="margin-top:10px">解説も見る（見なくてもOK）</button>';
    h += '<button class="go next" data-act="next">' + (S.k + 1 < S.list.length ? "次の問題へ ▶" : "結果を見る 🏁") + "</button>";
    if (S.showKai) h += trHTML(q, "p");
    return h;
  }
  function finish() {
    var n = S.list.length, ok = S.res.filter(function (r) { return r.ok; }).length;
    var rate = ok / n, stars = rate >= .9 ? 3 : rate >= .7 ? 2 : rate >= .4 ? 1 : 0;
    store.xp = (store.xp || 0) + S.pts;
    if (S.label === "all" && (store.best == null || ok > store.best)) store.best = ok;
    if (S.label && S.label !== "all" && S.label !== "retry") { store.rec = store.rec || {}; store.rec[S.label] = ok; }
    save();
    var msg = stars === 3 ? "すばらしい！本番もこの調子！" : stars === 2 ? "いい感じ！あと少しで満点！" : stars === 1 ? "よくがんばった！もう一度でぐんと上がるよ" : "ここからがスタート！解説を読んでもう一度やろう";
    var again = S.res.filter(function (r) { return !r.ok || r.maybe; });
    app.innerHTML = topBar('<span class="pill">⭐ ' + S.pts + "</span>") +
      '<div class="card score"><div class="stars"><span style="color:#fab005">' + "★★★".slice(0, stars) + '</span><span style="color:#dee2e6">' + "★★★".slice(stars) + "</span></div>" +
      '<div class="num">' + ok + " / " + n + '</div><div class="msg">' + msg + "</div>" +
      '<div class="rlist">' + S.res.map(function (r) {
        return '<div class="' + (r.ok ? (r.maybe ? "m" : "o") : "x") + '">大問' + r.q.d.n + " " + r.q.s + "<br>" + (r.ok ? (r.maybe ? "⭕🤔" : "⭕") : "❌") + "</div>";
      }).join("") + "</div>" +
      (again.length ? '<button class="go more" data-act="retry">❌ と 🤔 の問題（' + again.length + "問）をもう一度</button>" : "") +
      '<button class="go" data-act="check" data-c="all">🧠 暗記チェッカーへ</button>' +
      '<button class="go sub" data-act="home">ホームへ</button></div>';
    S.again = again.map(function (r) { return r.q; });
    SND.fin(); confetti(stars >= 2 ? 140 : 60);
  }

  /* ---------- 暗記チェッカー ---------- */
  var C = null;   // { items, k, miss:[], phase:"test"|"learn"|"done", sel, round }
  function catOf(v) { return v.c === "連語" ? "熟語" : v.c; }
  function makeChoices(v) {
    if (v.ch) { var cs = shuffle(v.ch.slice()); return { ch: cs, a: cs.indexOf(v.ch[v.a]), src: null }; }
    var pool = A.vocab.filter(function (x) { return x !== v && catOf(x) === catOf(v) && !x.ch && x.ja !== v.ja; });
    var src = shuffle(shuffle(pool).slice(0, 3).concat([v]));
    var ch = src.map(function (x) { return x.ja; });
    return { ch: ch, a: src.indexOf(v), src: src };
  }
  function startCheck(cat, items) {
    var list = items || A.vocab.filter(function (v) { return cat === "all" || catOf(v) === cat; });
    C = { all: list, items: shuffle(list).map(function (v) { var m = makeChoices(v); return { v: v, ch: m.ch, a: m.a, src: m.src }; }), k: 0, miss: [], phase: "test", sel: null, round: (C && items ? C.round + 1 : 1), cat: cat, ok: 0, first: !items };
    if (!items) C.firstN = list.length;
    showC();
  }
  // 発音：カタカナ（データの kana、なければ eigo-kana.js の表）と、端末の読み上げ（speechSynthesis）
  function kanaOf(v) { return window.eigoKana ? window.eigoKana(v.en, v.kana) : (v.kana || ""); }
  function sayBtn(t) { return window.speechSynthesis ? ' <button class="say" data-act="say" data-t="' + esc(String(t).replace(/<[^>]+>/g, "")) + '" aria-label="発音を聞く">🔊</button>' : ""; }
  function say(t) {
    if (!window.speechSynthesis || !t) return;
    try {
      speechSynthesis.cancel();
      var u = new SpeechSynthesisUtterance(String(t).replace(/[～〜]/g, " "));
      u.lang = "en-US"; u.rate = 0.85;
      var vs = speechSynthesis.getVoices().filter(function (x) { return /^en[-_]US/i.test(x.lang); });
      if (vs.length) u.voice = vs[0];
      speechSynthesis.speak(u);
    } catch (e) {}
  }
  function showC() {
    if (C.phase === "learn") return showLearn();
    var it = C.items[C.k], v = it.v;
    var pct = Math.round((C.k / C.items.length) * 100);
    var tag = { "文法": "g", "熟語": "i", "連語": "i", "単語": "w" }[v.c] || "";
    var h = topBar('<span class="pill">' + (C.round > 1 ? "再テスト " : "") + (C.k + 1) + " / " + C.items.length + '</span><span class="pill">✅ ' + C.ok + "</span>") +
      '<div class="bar"><i style="width:' + pct + '%"></i></div><div class="card"><span class="tag ' + tag + '">' + v.c + "</span>";
    if (v.q) h += '<div class="prompt jp">' + v.q + "</div>";
    else h += '<div class="prompt">' + v.en + (C.done ? sayBtn(v.en) : "") + '</div><div class="sub2">' + (C.done ? '<span class="kana-big">' + esc(kanaOf(v)) + "</span>" : "この意味は？") + "</div>";
    h += '<div class="choices' + (it.ch.every(function (c) { return c.length < 18; }) ? " short" : "") + '">' + it.ch.map(function (c, ix) {
      var cl = "";
      if (C.done) cl = ix === it.a ? " ok" : ix === C.sel ? " ng" : " dim";
      if (C.done) {
        // 答えを出したら、選択肢それぞれの英語と発音（先生の指示：2026-12-17）。タップで音声
        var sv = it.src ? it.src[ix] : null, en = sv ? sv.en : c, kn = sv ? kanaOf(sv) : window.eigoKana(c);
        return '<div class="ch' + cl + ' said" data-act="say" data-t="' + esc(en) + '" role="button" tabindex="0"><span class="k">' + KANA[ix] + "</span><span>" + c +
          '<span class="pr">' + (sv ? '<span class="en">' + esc(en) + "</span>　" : "") + (kn ? "<b>" + esc(kn) + "</b>" : "") + ' <i>🔊</i></span></span></div>';
      }
      return '<button class="ch' + cl + '" data-act="csel" data-x="' + ix + '"><span class="k">' + KANA[ix] + "</span><span>" + c + "</span></button>";
    }).join("") + "</div>";
    if (C.done) {
      var ok = C.sel === it.a;
      h += '<div class="res ' + (ok ? "ok" : "ng") + '"><span class="big">' + (ok ? "⭕" : "❌") + "</span><span>" + (ok ? "正解！" : "答えは " + KANA[it.a] + "「" + it.ch[it.a] + "」") +
        "<small>" + (v.q ? (v.tip || "") : v.en + "　＝　" + v.ja) + "</small></span></div>" +
        (v.ex ? '<div class="kai" style="font-size:16px"><span class="en">' + v.ex + "</span>" + sayBtn(v.ex) + "</div>" : "") +
        '<button class="go next" data-act="cnext">' + (C.k + 1 < C.items.length ? "次へ ▶" : "結果へ 🏁") + "</button>";
    }
    app.innerHTML = h + "</div>";
  }
  function cAnswer(ix) {
    var it = C.items[C.k];
    C.sel = ix; C.done = true;
    if (ix === it.a) { C.ok++; SND.ok(); floatIcon("⭕"); store.mastered = store.mastered || {}; if (C.round === 1 || true) store.mastered[it.v.en || it.v.q] = 1; }
    else { SND.ng(); C.miss.push(it.v); if (store.mastered) delete store.mastered[it.v.en || it.v.q]; }
    save(); showC();
  }
  function cNext() {
    C.done = false; C.sel = null;
    if (++C.k < C.items.length) return showC();
    // 1周終わり
    if (C.round === 1) { var r = Math.round((C.ok / C.items.length) * 100); if (store.cbest == null || r > store.cbest) store.cbest = r; save(); }
    if (!C.miss.length) {
      SND.fin(); confetti(140);
      app.innerHTML = topBar() + '<div class="card score"><div class="stars">🏆</div><div class="num">' + (C.round === 1 ? "全問正解！" : "ぜんぶ覚えた！") + '</div><div class="msg">' +
        (C.round === 1 ? C.items.length + "問ぜんぶ正解。かんぺき！" : "まちがえた問題を " + C.round + " 回目でクリア！") + "</div>" +
        '<button class="go" data-act="check" data-c="' + C.cat + '">もう一度ぜんぶ</button><button class="go sub" data-act="home">ホームへ</button></div>';
      return;
    }
    SND.fin();
    app.innerHTML = topBar() + '<div class="card score"><div class="num" style="font-size:44px">' + C.ok + " / " + C.items.length + "</div>" +
      '<div class="msg">まちがえた ' + C.miss.length + " 問を、最後に覚えよう！</div>" +
      '<div class="rlist" style="grid-template-columns:repeat(auto-fill,minmax(150px,1fr))">' + C.miss.map(function (v) { return '<div class="x">' + (v.en || v.short || "文法") + "</div>"; }).join("") + "</div>" +
      '<button class="go more" data-act="learn">📚 1問ずつ覚える ▶</button></div>';
  }
  function showLearn() {
    var v = C.miss[C.lk], n = C.miss.length;
    var h = topBar('<span class="pill">覚える ' + (C.lk + 1) + " / " + n + "</span>") +
      '<div class="bar"><i style="width:' + Math.round((C.lk / n) * 100) + '%"></i></div><div class="card flash">';
    if (v.q) {
      h += '<span class="tag g">文法</span><div class="prompt jp" style="margin-top:10px">' + v.q + '</div><div class="mean">答え：' + v.ch[v.a] + sayBtn(v.ch[v.a]) + "</div>" +
        (window.eigoKana(v.ch[v.a]) ? '<div class="kana">' + esc(window.eigoKana(v.ch[v.a])) + "</div>" : "") +
        (v.tip ? '<div class="tip">💡 ' + v.tip + "</div>" : "") + (v.ex ? '<div class="ex en">' + v.ex + sayBtn(v.ex) + "</div>" : "");
    } else {
      h += '<span class="tag ' + (v.c === "単語" ? "w" : "i") + '">' + v.c + '</span><div class="big" style="margin-top:10px">' + v.en + sayBtn(v.en) + '</div><div class="kana">' + esc(kanaOf(v)) + "</div>" +
        '<div class="mean">' + v.ja + "</div>" + (v.ex ? '<div class="ex en">' + v.ex + sayBtn(v.ex) + "</div>" : "") + (v.tip ? '<div class="tip">💡 ' + v.tip + "</div>" : "");
    }
    h += '<p style="color:#5b6080;font-weight:700;margin-top:14px">声に出して3回となえよう！</p>' +
      '<button class="go next" data-act="lnext">' + (C.lk + 1 < n ? "覚えた！次へ ▶" : "覚えた！再テストへ 🔁") + "</button></div>";
    app.innerHTML = h;
  }

  /* ---------- 操作 ---------- */
  function onClick(e) {
    var b = e.target.closest("[data-act]");
    if (!b || b.disabled) return;
    var act = b.getAttribute("data-act");
    switch (act) {
      case "home": S = null; C = null; home(); scrollTo(0, 0); break;
      case "snd": store.mute = !store.mute; save(); b.textContent = store.mute ? "🔇" : "🔊"; break;
      case "startall": startQuiz(QS.slice(), "all"); scrollTo(0, 0); break;
      case "startd": var dn = +b.getAttribute("data-d"); startQuiz(QS.filter(function (q) { return q.d.n === dn; }), dn); scrollTo(0, 0); break;
      case "retry": startQuiz(S.again.slice(), "retry"); scrollTo(0, 0); break;
      case "sel": S.sel = +b.getAttribute("data-x"); showQ(); break;
      case "ord": S.ord.push(+b.getAttribute("data-x")); showQ(); break;
      case "unord": S.ord.splice(+b.getAttribute("data-j"), 1); showQ(); break;
      case "maybe": S.maybe = !S.maybe; showQ(); break;
      case "answer": answer(); break;
      case "more": S.showMore = true; showQ(); setTimeout(function () { var m = $(".more"); if (m) m.scrollIntoView({ behavior: "smooth", block: "start" }); }, 50); break;
      case "peek": S.showKai = true; showQ(); break;
      case "next":
        if (S.k + 1 >= S.list.length) { finish(); scrollTo(0, 0); break; }
        S.k++; S.sel = null; S.ord = []; S.maybe = false; S.done = false; S.showKai = false; S.showMore = false; showQ(); scrollTo(0, 0); break;
      case "popen": S.popen = !S.popen; showQ(); break;
      case "ja": S.ja = !S.ja; showQ(); break;
      case "wd": S.wd = !S.wd; showQ(); break;
      case "check": startCheck(b.getAttribute("data-c")); scrollTo(0, 0); break;
      case "csel": cAnswer(+b.getAttribute("data-x")); break;
      case "say": say(b.getAttribute("data-t")); break;
      case "cnext": cNext(); scrollTo(0, 0); break;
      case "learn": C.phase = "learn"; C.lk = 0; showLearn(); scrollTo(0, 0); break;
      case "lnext":
        if (++C.lk < C.miss.length) { showLearn(); scrollTo(0, 0); break; }
        startCheck(C.cat, C.miss.slice()); scrollTo(0, 0); break;
    }
  }

  window.addEventListener("DOMContentLoaded", function () {
    A = window.APP; app = document.getElementById("app"); fx = document.getElementById("fx");
    KEY = "eigo-app:" + A.id; store = load();
    buildQs(); home();
    app.addEventListener("click", onClick);
  });
})();
