/* 理科・社会 タブレット演習（rika.html・shakai.html 共通）
   過去問チャレンジ（1問ずつ）＋ 覚えるチェッカー（まちがえたものを覚えて再テスト）
   データは data/<r|s><年度>.js（window.KS["r2026"]）。作り方は tools/ks_drill/README.md */
(function(){
"use strict";
var CFG = window.KS_CFG;
var qs = new URLSearchParams(location.search);
var YEAR = CFG.years.indexOf(qs.get("y")) >= 0 ? qs.get("y") : CFG.years[0];
var SET = CFG.key + YEAR;
var D = null;
var app = document.getElementById("app"), dock = document.getElementById("dock"), dockIn = document.getElementById("dockIn");
var LS = "gtore-ks-" + CFG.key + "-";
function load(k, d){ try{ var v = localStorage.getItem(LS + k); return v ? JSON.parse(v) : d; }catch(e){ return d; } }
function save(k, v){ try{ localStorage.setItem(LS + k, JSON.stringify(v)); }catch(e){} }
var esc = function(s){ return String(s).replace(/[&<>"]/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]; }); };
/* {上/下} → 分数（割り算は分数で書く） */
function fm(s){ return esc(s).replace(/\{([^{}\/]+)\/([^{}]+)\}/g, '<span class="fr"><span>$1</span><span>$2</span></span>'); }
function shuffle(a){ a = a.slice(); for (var i = a.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
function pick(a){ return a[Math.floor(Math.random() * a.length)]; }

/* ---------- 音・XP ---------- */
var sound = load("sound", true), actx = null;
function beep(kind){
  if (!sound) return;
  try{
    actx = actx || new (window.AudioContext || window.webkitAudioContext)();
    var notes = kind === "ok" ? [660, 880, 1175] : kind === "ng" ? [300, 220] : kind === "fin" ? [523, 659, 784, 1047] : [880];
    notes.forEach(function(f, i){
      var o = actx.createOscillator(), g = actx.createGain(), t = actx.currentTime + i * 0.09;
      o.type = kind === "ng" ? "triangle" : "sine"; o.frequency.value = f;
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.18, t + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.22);
      o.connect(g); g.connect(actx.destination); o.start(t); o.stop(t + 0.25);
    });
  }catch(e){}
}
var sndBtn = document.getElementById("snd");
function sndUI(){ sndBtn.textContent = sound ? "🔊" : "🔇"; }
sndBtn.onclick = function(){ sound = !sound; save("sound", sound); sndUI(); if (sound) beep("tap"); };
sndUI();
var xp = load("xp", 0);
function lvOf(x){ return Math.floor(Math.sqrt(x / 40)); }
function lvUI(){
  var l = lvOf(xp), a = 40 * l * l, b = 40 * (l + 1) * (l + 1);
  document.getElementById("lv").innerHTML = "Lv." + (l + 1) + " " + esc(CFG.lv[Math.min(l, CFG.lv.length - 1)]) + '<span class="bar"><i style="width:' + Math.round((xp - a) / (b - a) * 100) + '%"></i></span>';
}
function addXP(n){ var before = lvOf(xp); xp += n; save("xp", xp); lvUI(); if (lvOf(xp) > before){ setTimeout(function(){ burst("レベルアップ！", "Lv." + (lvOf(xp) + 1) + " " + CFG.lv[Math.min(lvOf(xp), CFG.lv.length - 1)], "#f5a300"); if (app.querySelector(".res")) confetti(40); beep("fin"); }, 900); } }
lvUI();
function burst(t, s, bg){
  var d = document.createElement("div"); d.className = "burst"; if (bg) d.style.background = bg;
  d.innerHTML = esc(t) + (s ? "<small>" + esc(s) + "</small>" : ""); document.querySelectorAll(".burst").forEach(function(x){ x.remove(); });
  document.querySelector(".top").appendChild(d); setTimeout(function(){ d.remove(); }, 1200);
}
function confetti(n){
  var cs = ["#ff5c8a", "#ffd23f", "#2f9cf4", "#14a86b", "#7c5cf0", "#ff8a3d"];
  for (var i = 0; i < n; i++){
    var c = document.createElement("i"); c.className = "conf";
    c.style.left = Math.random() * 100 + "vw"; c.style.background = pick(cs);
    c.style.animationDelay = Math.random() * 0.4 + "s"; c.style.animationDuration = 1.2 + Math.random() * 0.9 + "s";
    document.body.appendChild(c); setTimeout(function(x){ return function(){ x.remove(); }; }(c), 2600);
  }
}
function clearFx(){ document.querySelectorAll(".burst,.conf").forEach(function(x){ x.remove(); }); }
var CHEER_OK = ["ナイス！", "いいね！", "さすが！", "その調子！", "バッチリ！", "天才かも！", "すごい！"];
var CHEER_NG = ["おしい！解説を見よう", "だいじょうぶ、ここで覚えよう", "まちがえた所がのびる所！", "次は取れる！"];

/* ---------- 画面の共通 ---------- */
var backFn = null;
document.getElementById("back").onclick = function(){ if (document.querySelector(".zoom")){ closeZoom(); return; } if (backFn) backFn(); else goApp(); };
function goApp(){ if (window.parent !== window){ home(); return; } if (history.length > 1 && document.referrer && document.referrer.indexOf(location.host) >= 0) history.back(); else location.href = "../"; }
/* flow＝true：解説・答えの下に置く（解説にかぶせない）。false：画面の下に固定 */
function setDock(html, flow){ dock.classList.toggle("flow", !!flow); app.classList.toggle("flow", !!flow); if (!html){ dock.hidden = true; dockIn.innerHTML = ""; return; } dock.hidden = false; dockIn.innerHTML = html; }
function setTitle(a, b){ document.getElementById("ttl").innerHTML = esc(a) + "<small>" + esc(b || "") + "</small>"; }
function top0(){ window.scrollTo(0, 0); }

/* ---------- 図をタップで大きく ---------- */
function bindZoom(root){
  (root || app).querySelectorAll(".zm").forEach(function(b){ b.onclick = function(){ openZoom(b.querySelector("img").getAttribute("src")); }; });
}
function openZoom(src, start){
  closeZoom();
  var list = [].concat(src), many = list.length > 1 || start != null;
  var z = document.createElement("div"); z.className = "zoom" + (many ? " w1" : ""); var lv = many ? 1 : 2;
  z.innerHTML = list.map(function(u, i){ return '<img src="' + esc(u) + '" alt="' + (many ? "問題用紙 " + (i + 1) + "ページ目" : "問題の図（大きく）") + '">'; }).join("") + '<div class="zbar"><button type="button" data-z="-">－</button><button type="button" data-z="+">＋</button><button type="button" class="x" data-z="x">とじる ✕</button></div>';
  document.body.appendChild(z);
  z.querySelectorAll("[data-z]").forEach(function(b){ b.onclick = function(e){
    e.stopPropagation(); var k = b.getAttribute("data-z");
    if (k === "x"){ closeZoom(); return; }
    lv = Math.max(1, Math.min(3, lv + (k === "+" ? 1 : -1))); z.classList.toggle("w1", lv === 1); z.classList.toggle("w3", lv === 3);
  }; });
  if (start){ var im = z.querySelectorAll("img")[start]; if (im) setTimeout(function(){ z.scrollTop = im.offsetTop; }, 250); }
}
/* 問題用紙（その大問のページ）を開く */
function paperBtn(q){ var p = D.pages && D.pages[q.d]; return p && p.length ? '<button type="button" class="pbtn" id="paper">📄 問題用紙を見る（大問' + q.d + "・" + p.length + "ページ）</button>" : ""; }
function bindPaper(q){ var b = document.getElementById("paper"); if (b) b.onclick = function(){ openZoom(D.pages[q.d], q.p || 0); }; }
function closeZoom(){ document.querySelectorAll(".zoom").forEach(function(x){ x.remove(); }); }

/* ---------- データ読みこみ ---------- */
function loadSet(id, cb){
  window.KS = window.KS || {};
  if (window.KS[id]) return cb(window.KS[id]);
  var s = document.createElement("script"); s.src = "data/" + id + ".js?v=1";
  s.onload = function(){ cb(window.KS[id]); };
  s.onerror = function(){ app.innerHTML = '<div class="card">データを読みこめませんでした。インターネットにつないで、もう一度開いてください。</div>'; };
  document.head.appendChild(s);
}

/* ---------- ホーム ---------- */
function starStr(p){ var s = p >= 0.9 ? 3 : p >= 0.7 ? 2 : p >= 0.4 ? 1 : 0; return "★★★".slice(0, s) + "☆☆☆".slice(0, 3 - s); }
function home(){
  backFn = null; setDock(""); top0(); closeZoom();
  setTitle(D.title, "タブレット演習・覚えるチェッカー");
  var best = load("best-" + SET, {});
  var mst = load("mst-" + SET, {}), nm = D.words.filter(function(w){ return mst[wkey(w)]; }).length;
  var h = '<div class="seg yr">' + CFG.years.map(function(y){ return '<button type="button" data-y="' + y + '" aria-pressed="' + (y === YEAR) + '">' + y + "</button>"; }).join("") + "</div>";
  h += '<div class="hello"><div class="mascot">' + CFG.mascot + '</div><div class="say">' + esc(pick(["先にチェッカーで覚えてから過去問にいくと、ぐっと解きやすいよ", "1問ずつでOK！まずは大問1つからやってみよう", "まちがえても大丈夫。解説がすぐ出るよ", "自信がないときは「🤔なんとなく」をタップ！"])) + "</div></div>";
  h += '<div class="step12"><div><b>① まず覚える</b>この年の過去問に必要な語句・公式</div><div><b>② 過去問を解く</b>1問ずつ。まちがえたら解説</div></div>';
  h += '<button type="button" class="mode b" id="mChk"><span class="big">🧠 覚えるチェッカー</span><span class="sm">この年の過去問を解くのに必要な語句・公式・資料の見方（' + D.words.length + "個）。まちがえたら最後に覚えて再テスト" + (nm ? "　覚えた数 " + nm + " / " + D.words.length : "") + '</span><span class="em">✨</span></button>';
  h += '<button type="button" class="mode a" id="mAll"><span class="big">🎯 過去問チャレンジ</span><span class="sm">' + YEAR + "年の入試問題を1問ずつ（全" + D.qs.length + "問）。まちがえた問題だけ解説が出る" + (best.all != null ? "　" + starStr(best.all) : "") + '</span><span class="em">🔥</span></button>';
  h += '<div class="h2">大問ごとにチャレンジ（短く終わる）</div><div class="dgrid">';
  D.daimon.forEach(function(d){
    var n = D.qs.filter(function(q){ return q.d === d.n; }).length, b = best["d" + d.n];
    h += '<button type="button" class="dbtn" data-d="' + d.n + '"><span class="ic">' + d.icon + '</span><span class="nm">大問' + d.n + "　" + esc(d.name) + '</span><span class="st">' + n + "問" + (b != null ? '　<span class="stars">' + starStr(b) + "</span>" : "　まだ") + "</span></button>";
  });
  h += "</div>";
  h += '<div id="links"></div>';
  h += '<p class="note">🤔「なんとなく」をタップしてから答えると、正解でも解説が出ます。解説でもわからないときは「もっとくわしく」。図はタップで大きくなります。記録はこの機種だけに残ります。</p>';
  h += '<p class="copy">学習空間　深谷上柴教室（入試問題の著作権は出題者および各原著作者に帰属します）</p>';
  app.innerHTML = h;
  app.querySelectorAll("[data-y]").forEach(function(b){ b.onclick = function(){
    var y = b.getAttribute("data-y"); if (y === YEAR) return;
    YEAR = y; SET = CFG.key + YEAR;
    try{ history.replaceState(null, "", location.pathname + "?y=" + YEAR); }catch(e){}
    app.innerHTML = '<div class="card">読みこみ中…</div>';
    loadSet(SET, function(d){ D = d; home(); });
  }; });
  showLinks();
  document.getElementById("mAll").onclick = function(){ startQuiz(D.qs.slice(), "all", "全部の問題"); };
  document.getElementById("mChk").onclick = chkSetup;
  app.querySelectorAll("[data-d]").forEach(function(b){ b.onclick = function(){ var k = b.getAttribute("data-d"); startQuiz(D.qs.filter(function(q){ return q.d === +k; }), "d" + k, "大問" + k); }; });
}

/* Gトレに入っている、その年の問題・解説のPDF（materials.json から今のURLをさがす。差しかえで名前が変わっても開ける） */
var MAT = null;
function showLinks(){
  var box = document.getElementById("links"); if (!box) return;
  function draw(){
    var f = YEAR + "入試/過去問/" + CFG.name, seen = {};
    var ls = MAT.filter(function(x){ return x["教科"] === "公立入試対策" && x["フォルダ"] === f && x.URL; }).map(function(x){
      var t = x["細かい単元"] || ""; return [/問題$/.test(t) ? "問題" : /ていねい|やさしい/.test(t) ? "とてもていねいな解説" : /解説/.test(t) ? "くわしい解説" : "", x.URL];
    }).filter(function(l){ if (!l[0] || seen[l[0]]) return false; seen[l[0]] = 1; return true; });
    var b = document.getElementById("links");
    if (b && ls.length) b.innerHTML = '<div class="h2">Gトレの問題・解説（PDF）</div><div class="links">' + ls.map(function(l){ return '<a href="../' + esc(l[1]) + '" target="_blank" rel="noopener">📄 ' + esc(l[0]) + "</a>"; }).join("") + "</div>";
  }
  if (MAT) return draw();
  try{ fetch("../materials.json").then(function(r){ return r.json(); }).then(function(m){ MAT = m; draw(); }).catch(function(){}); }catch(e){}
}

/* ---------- 過去問チャレンジ ---------- */
var Q = null;
function startQuiz(items, key, name){ Q = { items: items, key: key, name: name, i: 0, res: [], combo: 0, maxCombo: 0, pts: 0 }; showQ(); }
function progHTML(){
  return '<div class="prog">' + Q.items.map(function(q, i){ var r = Q.res[i]; return '<i class="' + (r ? (r.ok ? (r.um ? "hm" : "ok") : "ng") : (i === Q.i ? "now" : "")) + '"></i>'; }).join("") + "</div>";
}
function hudHTML(){
  return '<div class="hud"><span class="chip">' + (Q.i + 1) + " / " + Q.items.length + '</span><span><span class="chip combo">🔥 ' + Q.combo + ' 連続</span> <span class="chip pt">⭐ ' + Q.pts + "</span></span></div>";
}
function dName(n){ var d = D.daimon.filter(function(x){ return x.n === n; })[0]; return d ? d.name : ""; }
function tagHTML(q){
  return '<div class="qtag"><span>大問' + q.d + " " + esc(q.no) + '</span><span class="p">' + esc(dName(q.d)) + "</span>" + (q.pts ? '<span class="p">' + esc(q.pts) + "</span>" : "") + "</div>";
}
var LETTERS = ["ア", "イ", "ウ", "エ", "オ", "カ"];
function labOf(q, i){ return q.lab ? q.lab[i] : LETTERS[i]; }
function showQ(){
  top0(); closeZoom();
  var q = Q.items[Q.i];
  setTitle(D.short + "　" + Q.name, "過去問チャレンジ");
  backFn = function(){ if (Q.res.length && !confirm("ここでやめますか？（ここまでの記録は残りません）")) return; home(); };
  var h = progHTML() + hudHTML() + '<div class="card">' + tagHTML(q) + '<div class="qtext kx">' + q.q + "</div>" + paperBtn(q) + "</div>";
  h += '<button type="button" class="unsure" id="um" aria-pressed="false"><span class="bx">✓</span><span>🤔 なんとなく（自信がない）<small>先にタップしてから答えると、正解でも解説が出る</small></span></button>';
  if (q.type === "self"){
    h += '<div class="card ord" id="selfc"><div class="memo" style="text-align:left">紙かノートに自分の答えを書いてから「答えを見る」。そのあと、自分で ○ / 🤔 / × をつけよう。</div></div>';
    setDock('<button type="button" class="go" id="selfGo">答えを見る 👀</button>');
  } else if (q.type === "order"){
    h += '<div class="hint">記号をタップして、順番にならべよう（入れた記号をタップすると外れる）</div>';
    h += '<div class="card ord"><span class="slots" id="slots">' + q.a.map(function(_, i){ return '<span class="slot" data-s="' + i + '">' + (i + 1) + "</span>" + (i + 1 < q.a.length ? " → " : ""); }).join("") + "</span>" +
      '<div class="pool" id="pool">' + q.ch.map(function(c, i){ return '<button type="button" class="wchip" data-w="' + i + '">' + esc(labOf(q, i)) + "</button>"; }).join("") + "</div>" +
      (q.ch.some(function(c){ return c; }) ? '<div class="kx" style="font-size:15px">' + q.ch.map(function(c, i){ return c ? "<div><b>" + esc(labOf(q, i)) + "</b>　" + c + "</div>" : ""; }).join("") + "</div>" : "") + "</div>";
    setDock('<button type="button" class="go" id="ordGo" disabled>こたえる</button>');
  } else {
    var idx = q.ch.map(function(_, i){ return i; }); if (q.mix) idx = shuffle(idx);
    var bare = !q.mix && q.ch.every(function(c){ return !c; });
    if (q.type === "multi") h += '<div class="hint">あてはまるものを すべて えらんでから「こたえる」</div>';
    h += '<div class="chs' + (bare ? (q.ch.length === 4 ? " grid4" : " grid3") : "") + '" id="chs">' + idx.map(function(i, k){
      return '<button type="button" class="ch" data-c="' + i + '"><span class="lt">' + esc(q.mix ? LETTERS[k] : labOf(q, i)) + "</span><span>" + (bare ? esc(labOf(q, i)) : q.ch[i]) + "</span></button>";
    }).join("") + "</div>";
    setDock(q.type === "multi" ? '<button type="button" class="go" id="mulGo" disabled>こたえる</button>' : "");
  }
  app.innerHTML = h; bindZoom(); bindPaper(q);
  var um = document.getElementById("um");
  um.onclick = function(){ var v = um.getAttribute("aria-pressed") !== "true"; um.setAttribute("aria-pressed", v); beep("tap"); };
  var unsure = function(){ return um.getAttribute("aria-pressed") === "true"; };
  if (q.type === "self") bindSelf(q, unsure);
  else if (q.type === "order") bindOrder(q, unsure);
  else if (q.type === "multi") bindMulti(q, unsure);
  else app.querySelectorAll("#chs .ch").forEach(function(b){ b.onclick = function(){
    var c = +b.getAttribute("data-c");
    app.querySelectorAll("#chs .ch").forEach(function(x){ var k = +x.getAttribute("data-c"); x.disabled = true; x.classList.add(k === q.a ? "ok" : k === c ? "ng" : "dim"); });
    answer(c === q.a, unsure());
  }; });
}
function bindMulti(q, unsure){
  var go = document.getElementById("mulGo"), sel = {};
  app.querySelectorAll("#chs .ch").forEach(function(b){ b.onclick = function(){
    var c = +b.getAttribute("data-c"); sel[c] = !sel[c]; b.classList.toggle("sel", sel[c]); beep("tap");
    go.disabled = !Object.keys(sel).some(function(k){ return sel[k]; });
  }; });
  go.onclick = function(){
    var ok = q.ch.every(function(_, i){ return !!sel[i] === (q.a.indexOf(i) >= 0); });
    app.querySelectorAll("#chs .ch").forEach(function(x){
      var k = +x.getAttribute("data-c"), right = q.a.indexOf(k) >= 0; x.disabled = true; x.classList.remove("sel");
      x.classList.add(right ? "ok" : sel[k] ? "ng" : "dim"); if (right && !sel[k]) x.classList.add("miss");
    });
    answer(ok, unsure());
  };
}
function bindOrder(q, unsure){
  var placed = [];
  var slots = document.getElementById("slots"), pool = document.getElementById("pool"), go = document.getElementById("ordGo");
  function draw(){
    slots.querySelectorAll(".slot").forEach(function(s, i){ var w = placed[i]; s.textContent = w == null ? i + 1 : labOf(q, w); s.classList.toggle("f", w != null); });
    pool.querySelectorAll(".wchip").forEach(function(b){ b.disabled = placed.indexOf(+b.getAttribute("data-w")) >= 0; });
    go.disabled = placed.length !== q.a.length;
  }
  pool.querySelectorAll(".wchip").forEach(function(b){ b.onclick = function(){ if (placed.length < q.a.length){ placed.push(+b.getAttribute("data-w")); beep("tap"); draw(); } }; });
  slots.querySelectorAll(".slot").forEach(function(s, i){ s.onclick = function(){ if (placed[i] != null){ placed.splice(i, 1); draw(); } }; });
  go.onclick = function(){
    var ok = placed.join(",") === q.a.join(",");
    slots.querySelectorAll(".slot").forEach(function(s, i){ s.classList.add(placed[i] === q.a[i] ? "ok" : "ng"); s.onclick = null; });
    pool.querySelectorAll(".wchip").forEach(function(b){ b.onclick = null; });
    answer(ok, unsure());
  };
}
function bindSelf(q, unsure){
  document.getElementById("selfGo").onclick = function(){
    var c = document.getElementById("selfc");
    c.innerHTML = '<div class="model kx"><b class="h">答え（答えの例）</b>' + (q.model || esc(q.ans)) + "</div>" + (q.figans && q.kai ? '<div class="kai kx"><h4>📘 図で確かめよう</h4>' + q.kai + "</div>" : "") + '<div class="memo" style="text-align:left;margin-top:8px">自分の答えとくらべて、どうだった？（意味が合っていれば ○ でOK）</div>' +
      '<div class="judge"><button type="button" class="o" data-j="o">⭕ できた</button><button type="button" class="h" data-j="h">🤔 あやしい</button><button type="button" class="x" data-j="x">❌ できなかった</button></div>';
    setDock(""); bindZoom(c); wrapTables(c);
    c.querySelectorAll("[data-j]").forEach(function(b){ b.onclick = function(){
      var j = b.getAttribute("data-j");
      c.querySelectorAll("[data-j]").forEach(function(x){ x.disabled = true; x.style.opacity = x === b ? 1 : .35; });
      answer(j !== "x", j === "h" || unsure());
    }; });
  };
}
function answer(ok, unsure){
  var q = Q.items[Q.i];
  var show = !ok || unsure || q.always;      // 解説を出す
  Q.res[Q.i] = { ok: ok, um: unsure };
  document.getElementById("um").disabled = true;
  var gain = 0;
  if (ok){ Q.combo++; Q.maxCombo = Math.max(Q.maxCombo, Q.combo); gain = unsure ? 5 : 10 + Math.min(Q.combo - 1, 5) * 2; Q.pts += gain; addXP(gain); }
  else { Q.combo = 0; addXP(1); }
  if (!show){
    beep("ok"); burst(pick(CHEER_OK), "+" + gain + (Q.combo >= 3 ? "　🔥" + Q.combo + "連続！" : ""));
    setDock('<button type="button" class="go" id="nx">つぎへ ▶</button>' + (q.kai ? '<button type="button" class="go sec" id="kv">📘 解説も見る</button>' : ""));
    document.getElementById("nx").onclick = next;
    var kv = document.getElementById("kv"); if (kv) kv.onclick = function(){ fbShow(q, true, false, gain, true); };
    return;
  }
  beep(ok ? "ok" : "ng");
  fbShow(q, ok, unsure, gain, false);
}
function fbShow(q, ok, unsure, gain, plain){
  var fb = document.createElement("div");
  fb.className = "fb " + (ok ? (unsure ? "hm" : "ok") : "ng");
  var head = plain ? "📘 解説" : ok ? (q.type === "self" ? (unsure ? "🤔 あやしい所を解説で確かめよう" : "⭕ できた！") : (unsure ? "⭕ せいかい！" : "⭕ せいかい！")) : "❌ " + pick(CHEER_NG);
  var sub = plain ? "" : ok && unsure && q.type !== "self" ? "でも🤔なんとなく だったので、解説で確かめよう（+" + gain + "）" : ok && q.always && q.type !== "self" ? "書く部分の答えも、下で確かめよう（+" + gain + "）" : "";
  fb.innerHTML = '<div class="big">' + esc(head) + "</div>" + (sub ? '<div class="ttl">' + esc(sub) + "</div>" : "") +
    (q.type === "self" ? "" : '<div class="ans">こたえ：<span class="a">' + esc(q.ans) + "</span></div>") +
    (q.model && q.type !== "self" ? '<div class="model kx"><b class="h">答え（書く部分は答えの例）</b>' + q.model + "</div>" : "") +
    (q.ttl ? '<div class="ttl">この問題：' + esc(q.ttl) + "</div>" : "") +
    (q.kai && !(q.type === "self" && q.figans) ? '<div class="kai kx"><h4>📘 解説</h4>' + q.kai + "</div>" : "");
  app.appendChild(fb); bindZoom(fb); wrapTables(fb);
  setTimeout(function(){ fb.scrollIntoView({ behavior: "smooth", block: "start" }); }, 60);
  setDock('<button type="button" class="go" id="nx">わかった！ つぎへ ▶</button>' + (q.more ? '<button type="button" class="go sec" id="mr">🔍 まだわからない → もっとくわしく</button>' : ""), true);
  document.getElementById("nx").onclick = next;
  var mr = document.getElementById("mr");
  if (mr) mr.onclick = function(){
    var m = document.createElement("div"); m.className = "more kx";
    m.innerHTML = "<h3>🔍 もっとくわしい解説</h3>" + q.more;
    app.appendChild(m); bindZoom(m); wrapTables(m);
    setDock('<button type="button" class="go" id="nx">わかった！ つぎへ ▶</button>', true);
    document.getElementById("nx").onclick = next;
    setTimeout(function(){ m.scrollIntoView({ behavior: "smooth", block: "start" }); }, 60);
  };
}
/* 横に長い表は、表だけ横にスクロールできるようにする */
function wrapTables(root){ root.querySelectorAll("table").forEach(function(t){ if (t.parentNode.classList.contains("tw")) return; var w = document.createElement("div"); w.className = "tw"; t.parentNode.insertBefore(w, t); w.appendChild(t); }); }
function next(){ if (Q.i + 1 < Q.items.length){ Q.i++; showQ(); } else result(); }
function plainText(h){ var d = document.createElement("div"); d.innerHTML = h; return (d.textContent || "").replace(/\s+/g, " ").trim(); }
function result(){
  clearFx(); top0(); setDock(""); closeZoom();
  var n = Q.items.length, ok = Q.res.filter(function(r){ return r && r.ok; }).length, p = ok / n;
  var best = load("best-" + SET, {}); var nb = Q.key !== "review" && (best[Q.key] == null || p > best[Q.key]);
  if (nb){ best[Q.key] = p; save("best-" + SET, best); }
  var rv = Q.items.map(function(q, i){ return { q: q, r: Q.res[i] }; }).filter(function(x){ return !x.r.ok || x.r.um; });
  var msg = p === 1 ? "パーフェクト！！ 入試本番もこの調子！" : p >= 0.7 ? "すごい！ あと少しで満点！" : p >= 0.4 ? "いいぞ！ まちがえた所をもう1回やれば、もっとのびる！" : "ここからがスタート！ チェッカーで覚えてから、まちがえた所だけもう1回やってみよう";
  var h = '<div class="card res"><div class="mascot" style="font-size:56px">' + (p >= 0.7 ? "🎉" : "🦉") + '</div><div class="stars">' + starStr(p) + '</div><div class="sc">' + ok + " / " + n + "</div><p><b>" + esc(msg) + "</b>" + (nb ? "<br>🏅 自己ベスト更新！" : "") + "</p>" +
    '<div class="kpis"><div>⭐ ' + Q.pts + "<small>ポイント</small></div><div>🔥 " + Q.maxCombo + "<small>最大連続</small></div><div>🤔 " + Q.res.filter(function(r){ return r.um; }).length + "<small>なんとなく</small></div></div></div>";
  if (rv.length){
    h += '<div class="h2">もう一度見ておきたい問題（❌まちがい・🤔なんとなく）</div><div class="rv">' + rv.map(function(x){
      return '<div class="' + (x.r.ok ? "hm" : "") + '">' + (x.r.ok ? "🤔 " : "❌ ") + "<b>大問" + x.q.d + " " + esc(x.q.no) + "</b>　" + esc(x.q.ttl || plainText(x.q.q).slice(0, 40)) + "</div>";
    }).join("") + "</div>";
  }
  app.innerHTML = h;
  if (p >= 0.7){ confetti(60); beep("fin"); }
  setDock((rv.length ? '<button type="button" class="go" id="again">🔁 ❌と🤔の ' + rv.length + " 問だけもう一度</button>" : "") + '<button type="button" class="go blue" id="tochk">🧠 覚えるチェッカーへ</button><button type="button" class="go sec" id="hm">メニューへ</button>');
  if (rv.length) document.getElementById("again").onclick = function(){ startQuiz(rv.map(function(x){ return x.q; }), "review", "やり直し"); };
  document.getElementById("tochk").onclick = chkSetup;
  document.getElementById("hm").onclick = home;
  backFn = home;
}

/* ---------- 覚えるチェッカー ---------- */
var C = null, copt = load("chkopt", { c: "all", dir: "me", n: 10 });
function wkey(w){ return w.k === "Q" ? "Q:" + w.q : w.e; }
function catName(c){ var x = CFG.cats.filter(function(k){ return k[0] === c; })[0]; return x ? x[1] : c; }
function chkSetup(){
  top0(); backFn = home; closeZoom();
  setTitle(D.short + "　覚えるチェッカー", "語句・公式・資料の見方");
  var inC = function(w, c){ return c === "all" || w.c === c; };
  var mastered = load("mst-" + SET, {});
  var nm = D.words.filter(function(w){ return mastered[wkey(w)]; }).length;
  var cats = [["all", "全部"]].concat(CFG.cats.filter(function(k){ return D.words.some(function(w){ return w.c === k[0]; }); }));
  if (!cats.some(function(k){ return k[0] === copt.c; })) copt.c = "all";
  var h = '<div class="hello"><div class="mascot">🧠</div><div class="say">1問ずつ答えて、まちがえた所は最後にまとめて覚えよう！<br>全部できるまで再テストするよ</div></div>';
  h += '<div class="card"><div class="optrow"><b>どれをやる？</b><div class="opt" data-k="c">' + cats.map(function(o){ return '<button type="button" data-v="' + o[0] + '" aria-pressed="' + (copt.c === o[0]) + '">' + o[1] + "（" + D.words.filter(function(w){ return inC(w, o[0]); }).length + "）</button>"; }).join("") + "</div></div>";
  h += '<div class="optrow"><b>出し方</b><div class="opt" data-k="dir">' + [["me", "説明 → 語句"], ["em", "語句 → 説明"]].map(function(o){ return '<button type="button" data-v="' + o[0] + '" aria-pressed="' + (copt.dir === o[0]) + '">' + o[1] + '</button>'; }).join("") + '</div><div class="memo" style="text-align:left">計算・資料の見方の問題は、いつも問いに答える形</div></div>';
  h += '<div class="optrow"><b>問題の数</b><div class="opt" data-k="n">' + [[10, "10問"], [20, "20問"], [0, "全部"]].map(function(o){ return '<button type="button" data-v="' + o[0] + '" aria-pressed="' + (copt.n === o[0]) + '">' + o[1] + "</button>"; }).join("") + "</div></div>";
  h += '<p class="memo">覚えた数：' + nm + " / " + D.words.length + "</p></div>";
  app.innerHTML = h;
  app.querySelectorAll(".opt").forEach(function(g){
    g.querySelectorAll("button").forEach(function(b){ b.onclick = function(){
      var k = g.getAttribute("data-k"), v = b.getAttribute("data-v"); copt[k] = k === "n" ? +v : v; save("chkopt", copt);
      g.querySelectorAll("button").forEach(function(x){ x.setAttribute("aria-pressed", x === b); }); beep("tap");
    }; });
  });
  setDock('<button type="button" class="go blue" id="cgo">スタート ▶</button>');
  document.getElementById("cgo").onclick = function(){
    var pool = D.words.filter(function(w){ return inC(w, copt.c); });
    pool = shuffle(pool).sort(function(a, b){ return (mastered[wkey(a)] ? 1 : 0) - (mastered[wkey(b)] ? 1 : 0); });   // まだ覚えていないものを先に
    if (copt.n) pool = pool.slice(0, copt.n);
    C = { items: shuffle(pool), i: 0, wrong: [], round: 1, ok: 0, combo: 0, res: [] };
    chkQ();
  };
}
function uniq(a){ return a.filter(function(x, i){ return a.indexOf(x) === i; }); }
function makeChoices(w){
  if (w.k === "Q") return { q: w.q, fixed: true, ch: shuffle(w.ch.map(function(c, i){ return { t: c, ok: i === 0 }; })) };
  if (copt.dir === "em"){
    var ms = uniq(shuffle(D.words.filter(function(x){ return x.k !== "Q" && x !== w && x.c === w.c; })).concat(shuffle(D.words.filter(function(x){ return x.k !== "Q" && x !== w && x.c !== w.c; }))).map(function(x){ return x.m; })).filter(function(m){ return m !== w.m; }).slice(0, 3);
    return { q: w.e, ch: shuffle([{ t: w.m, ok: true }].concat(ms.map(function(m){ return { t: m, ok: false }; }))) };
  }
  /* 説明 → 語句：同じ分野・同じ種類（人物・語句・場所…）の語からえらぶ。足りなければ6年分の語（pool）から */
  var same = D.words.filter(function(x){ return x.k !== "Q" && x.c === w.c && x.k === w.k; }).map(function(x){ return x.e; });
  var pl = (D.pool && D.pool[w.c + w.k]) || [];
  var bad = (w.no || []).concat([w.e]);
  var cand = uniq(shuffle(same).concat(shuffle(pl))).filter(function(e){ return bad.indexOf(e) < 0; });
  if (cand.length < 3) cand = uniq(cand.concat(shuffle(D.words.filter(function(x){ return x.k !== "Q" && x.c === w.c; }).map(function(x){ return x.e; })))).filter(function(e){ return bad.indexOf(e) < 0; });
  return { q: w.m, ch: shuffle([{ t: w.e, ok: true }].concat(cand.slice(0, 3).map(function(e){ return { t: e, ok: false }; }))) };
}
function readOf(e){ var x = D.words.filter(function(w){ return w.e === e; })[0]; if (x && x.r) return x.r; return (D.yomi && D.yomi[e]) || ""; }
function chkQ(){
  top0();
  var w = C.items[C.i], c = makeChoices(w);
  backFn = function(){ if (confirm("チェッカーをやめますか？")) chkSetup(); };
  setTitle(D.short + "　覚えるチェッカー", C.round === 1 ? "1回目" : "再テスト " + (C.round - 1) + "回目");
  var h = '<div class="prog">' + C.items.map(function(_, i){ return '<i class="' + (i < C.i ? (C.res[i] ? "ok" : "ng") : i === C.i ? "now" : "") + '"></i>'; }).join("") + "</div>";
  h += '<div class="hud"><span class="chip">' + (C.i + 1) + " / " + C.items.length + '</span><span class="chip combo">🔥 ' + C.combo + " 連続</span></div>";
  h += '<div class="fc"><span class="typ c' + w.c + '">' + esc(catName(w.c)) + (w.k === "Q" ? "・解き方" : "") + '</span><div class="en' + (c.fixed || copt.dir === "me" ? " q" : "") + '">' + fm(c.q) + '</div><div class="rb" id="rb"></div></div>';
  h += '<div class="chs" id="chs">' + c.ch.map(function(o, i){ return '<button type="button" class="ch" data-c="' + i + '"><span class="lt">' + LETTERS[i] + "</span><span>" + fm(o.t) + "</span></button>"; }).join("") + "</div>";
  h += '<div id="after"></div>';
  app.innerHTML = h; setDock("");
  app.querySelectorAll(".ch").forEach(function(b){ b.onclick = function(){
    var k = +b.getAttribute("data-c"), ok = c.ch[k].ok;
    app.querySelectorAll(".ch").forEach(function(x){
      var j = +x.getAttribute("data-c"); x.disabled = true; x.classList.add(c.ch[j].ok ? "ok" : j === k ? "ng" : "dim");
      /* 答えを出したら、語句の読みがなを出す */
      if (!c.fixed && copt.dir === "me"){ var rd = readOf(c.ch[j].t); if (rd) x.lastElementChild.innerHTML = fm(c.ch[j].t) + '<span class="rd">' + esc(rd) + "</span>"; }
    });
    if (!c.fixed && copt.dir === "em" && w.r) document.getElementById("rb").textContent = w.r;
    C.res[C.i] = ok;
    var af = document.getElementById("after");
    if (ok){ C.ok++; C.combo++; beep("ok"); addXP(3); burst(pick(CHEER_OK), C.combo >= 3 ? "🔥" + C.combo + "連続！" : "+3");
      var mst = load("mst-" + SET, {}); mst[wkey(w)] = 1; save("mst-" + SET, mst);
    } else { C.combo = 0; beep("ng"); C.wrong.push(w);
      af.innerHTML = '<div class="fb ng"><div class="big">❌ こたえ：' + fm(c.fixed ? w.ch[0] : (copt.dir === "me" ? w.e : w.m)) + "</div>" +
        '<div class="kai">' + (c.fixed ? fm(w.m) : "<b>" + fm(w.e) + "</b>" + (w.r ? "（" + esc(w.r) + "）" : "") + "＝ " + fm(w.m)) + '</div><div class="memo">最後に「覚えよう」でもう一度出るよ</div></div>';
    }
    setDock('<button type="button" class="go blue" id="cnx">つぎへ ▶</button>', !ok);
    if (!ok) setTimeout(function(){ dock.scrollIntoView({ behavior: "smooth", block: "nearest" }); }, 60);
    document.getElementById("cnx").onclick = chkNext;
    if (ok) C.timer = setTimeout(chkNext, 1300);
  }; });
}
function chkNext(){ clearTimeout(C.timer); clearFx(); if (C.i + 1 < C.items.length){ C.i++; chkQ(); return; } chkEnd(); }
function chkEnd(){
  clearFx(); top0();
  var n = C.items.length, wr = C.wrong.length;
  if (!wr){
    beep("fin"); confetti(70);
    app.innerHTML = '<div class="card res"><div class="mascot" style="font-size:60px">🏆</div><div class="sc">ぜんぶ正解！</div><p><b>' + (C.round > 1 ? "再テストで全部覚えられた！ よくがんばった！" : "1回で全部わかった！ すごい！") + "</b><br>このまま過去問チャレンジへ行こう。</p></div>";
    setDock('<button type="button" class="go" id="toq">🎯 過去問チャレンジへ</button><button type="button" class="go blue" id="cagain">ほかの語句もやる</button><button type="button" class="go sec" id="chm">メニューへ</button>');
    document.getElementById("toq").onclick = function(){ startQuiz(D.qs.slice(), "all", "全部の問題"); };
    document.getElementById("cagain").onclick = chkSetup; document.getElementById("chm").onclick = home;
    backFn = home; return;
  }
  app.innerHTML = '<div class="card res"><div class="mascot" style="font-size:56px">💪</div><div class="sc">' + (n - wr) + " / " + n + '</div><p><b>まちがえた ' + wr + " 個を、1つずつ覚えよう！</b><br>覚えたら、その " + wr + " 個だけ再テストするよ。</p></div>";
  setDock('<button type="button" class="go" id="learn">📒 覚えよう（' + wr + "個） ▶</button>");
  document.getElementById("learn").onclick = function(){ C.L = shuffle(C.wrong); C.li = 0; learnCard(); };
}
function learnCard(){
  top0();
  var w = C.L[C.li], fx = w.k === "Q";
  setTitle(D.short + "　覚えよう", (C.li + 1) + " / " + C.L.length);
  var h = '<div class="cnt">覚えよう ' + (C.li + 1) + " / " + C.L.length + "</div>";
  h += '<div class="fc"><span class="typ c' + w.c + '">' + esc(catName(w.c)) + (fx ? "・解き方" : "") + "</span>";
  if (fx) h += '<div class="en q">' + fm(w.q) + '</div><div class="en" style="color:#C00000;margin-top:8px">' + fm(w.ch[0]) + '</div><div class="mn">' + fm(w.m) + "</div>";
  else h += '<div class="en">' + fm(w.e) + '</div><div class="rb">' + esc(w.r || "") + '</div><div class="mn">' + fm(w.m) + "</div>";
  if (w.x || w.s) h += '<div class="ex">' + (w.x ? fm(w.x) : "") + (w.s ? (w.x ? "<br>" : "") + "<b>" + esc(w.s) + "</b> で出た" : "") + "</div>";
  h += "</div>" + '<p class="memo">声に出して3回読んでから「覚えた！」</p>';
  app.innerHTML = h;
  setDock('<button type="button" class="go blue" id="got">覚えた！👍</button>', true);
  document.getElementById("got").onclick = function(){ beep("tap"); addXP(1); if (C.li + 1 < C.L.length){ C.li++; learnCard(); } else retest(); };
  backFn = function(){ if (confirm("チェッカーをやめますか？")) chkSetup(); };
}
function retest(){
  top0();
  app.innerHTML = '<div class="card res"><div class="mascot" style="font-size:56px">🔁</div><p><b>覚えた ' + C.L.length + " 個を、もう一度テスト！</b><br>選択肢の順番は変わっているよ。</p></div>";
  setDock('<button type="button" class="go" id="rt">再テスト スタート ▶</button>');
  document.getElementById("rt").onclick = function(){ C.items = shuffle(C.wrong); C.wrong = []; C.i = 0; C.res = []; C.round++; C.combo = 0; chkQ(); };
}

/* ---------- はじめ ---------- */
app.innerHTML = '<div class="card">読みこみ中…</div>';
loadSet(SET, function(d){ D = d; home(); });
})();
