/* 英検の問題ページ：iPad・iPhone・Android 用の表示（2026-12-22）
   タブレット・スマホは、ページの中に埋めこんだPDFを1ページ目（表紙）しか出さない。
   ・くわしい解説／やさしい解説（自分のサイトのPDF）→ pdf.js で全ページを画面の中に表示
   ・問題（英検協会のサイトのPDF。よそのサイトからは読みこめない）→ 直接ひらくボタン */
(function () {
  var ua = navigator.userAgent;
  var touch = /iPad|iPhone|iPod|Android/i.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  if (!touch) return;
  var V = "../../vendor/pdfjs/", libP = null, views = {};

  var st = document.createElement("style");
  st.textContent =
    ".bar{max-height:46vh;overflow-y:auto}" +
    ".tabs{position:sticky;bottom:-6px;background:#fff;padding:4px 0 6px;margin-bottom:0}@media(max-width:600px){.note{display:none}}" +
    ".pv{height:calc(100vh - 120px);min-height:480px;overflow:auto;-webkit-overflow-scrolling:touch;background:#DDE3EA;padding:6px;position:relative}" +
    ".pv.hide,.qp.hide{display:none}.pv .pg{position:relative;background:#fff;margin:0 auto 8px;box-shadow:0 1px 4px rgba(0,0,0,.25)}.pv canvas{display:block;width:100%;height:100%}" +
    ".pv .ms{padding:30px 12px;text-align:center;font-size:15px;line-height:1.8}" +
    ".qp{padding:18px 14px 40px;text-align:center;line-height:1.8;font-size:15px}" +
    ".qp a{display:block;max-width:520px;margin:12px auto;padding:18px 10px;border-radius:14px;background:#C00000;color:#fff;font-weight:bold;font-size:19px;text-decoration:none}" +
    ".qp .pn{font-size:18px;font-weight:bold;color:#1F4E79}";
  document.head.appendChild(st);

  function lib() {
    return libP || (libP = new Promise(function (ok, ng) {
      var s = document.createElement("script");
      s.src = V + "pdf.min.js";
      s.onload = function () { pdfjsLib.GlobalWorkerOptions.workerSrc = V + "pdf.worker.min.js"; ok(pdfjsLib); };
      s.onerror = function () { libP = null; ng(new Error("lib")); };
      document.head.appendChild(s);
    }));
  }

  function draw(o, i) {
    var p = o.pages[i];
    if (p.busy || p.done) return;
    p.busy = true;
    o.doc.getPage(i + 1).then(function (page) {
      var vp = page.getViewport({ scale: 1 }), w = p.el.clientWidth;
      var scale = Math.min(w * Math.min(window.devicePixelRatio || 1, 2), 1800) / vp.width;
      vp = page.getViewport({ scale: scale });
      var c = document.createElement("canvas");
      c.width = Math.round(vp.width); c.height = Math.round(vp.height);
      return page.render({ canvasContext: c.getContext("2d"), viewport: vp }).promise.then(function () {
        p.busy = false;
        if (!p.near) return;
        p.el.textContent = ""; p.el.appendChild(c); p.done = true;
      });
    }).catch(function () { p.busy = false; });
  }
  function size(o) {
    var w = Math.min(o.el.clientWidth - 12, 1000);
    if (w <= 0) return;
    o.pages.forEach(function (p) { p.el.style.width = w + "px"; p.el.style.height = Math.round(w * p.ratio) + "px"; });
  }
  function go(o) {
    var p = o.pages[Math.min(o.want, o.pages.length) - 1];
    if (p) o.el.scrollTop = p.el.offsetTop - 4;
  }
  function open(o, src) {
    o.el.innerHTML = '<div class="ms">読みこんでいます…</div>';
    lib().then(function (L) {
      return L.getDocument({ url: src, cMapUrl: V + "cmaps/", cMapPacked: true, standardFontDataUrl: V + "standard_fonts/" }).promise;
    }).then(function (doc) {
      o.doc = doc;
      var all = [];
      for (var i = 1; i <= doc.numPages; i++) all.push(doc.getPage(i));
      return Promise.all(all);
    }).then(function (pages) {
      o.el.textContent = "";
      o.pages = pages.map(function (pg) {
        var v = pg.getViewport({ scale: 1 }), d = document.createElement("div");
        d.className = "pg"; o.el.appendChild(d);
        return { el: d, ratio: v.height / v.width };
      });
      // 近くのページだけ描き、離れたページは消す（iPad のメモリ節約）
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          var i = o.pages.findIndex(function (p) { return p.el === e.target; }), p = o.pages[i];
          p.near = e.isIntersecting;
          if (p.near) draw(o, i);
          else if (p.done) { p.el.textContent = ""; p.done = false; }
        });
      }, { root: o.el, rootMargin: "1200px 0px" });
      size(o); go(o);
      o.pages.forEach(function (p) { io.observe(p.el); });
    }).catch(function () {
      o.failed = true;
      o.el.innerHTML = '<div class="ms">表示できませんでした。上の「別タブで開く」を押してください。</div>';
    });
  }
  window.addEventListener("resize", function () {
    for (var k in views) if (views[k].pages) { size(views[k]); }
  });

  var qp = document.createElement("div");
  qp.className = "qp hide";
  document.getElementById("fq").after(qp);

  /* v＝q（問題）・k・y（解説）、u＝開くURL、page＝PDFのページ、name＝いまの問番号。画面を出したら true */
  window.TABLET = function (v, u, page, name) {
    for (var k in views) views[k].el.classList.add("hide");
    qp.classList.toggle("hide", v !== "q");
    ["q", "k", "y"].forEach(function (w) { document.getElementById("f" + w).classList.add("hide"); });
    document.getElementById("open").classList.toggle("hide", v === "q");
    if (v === "q") {
      var label = name[0] === "L" ? "リスニング No." + name.slice(1) : /^\d+$/.test(name) ? "問" + name : name;
      qp.innerHTML = '<a target="_blank" rel="noopener">📄 問題をひらく（全ページ）</a>' +
        '<div class="pn"></div><div>英検協会のPDFがひらきます。下へスクロールすると全部の問題が見られます。<br>見おわったら、この画面にもどって解説や音声を使ってください。</div>';
      qp.querySelector("a").href = u;
      qp.querySelector(".pn").textContent = label + " は、PDFの " + page + " ページ目です";
      return true;
    }
    if (u.indexOf(".pdf") < 0) { document.getElementById("f" + v).classList.remove("hide"); return false; }   // リスニング解説（HTML）
    var o = views[v];
    if (!o) {
      o = views[v] = { el: document.createElement("div") };
      o.el.className = "pv";
      document.getElementById("f" + v).after(o.el);
    }
    o.el.classList.remove("hide");
    o.want = page;
    if (o.pages) { size(o); go(o); }
    else if (!o.started || o.failed) { o.started = true; o.failed = false; open(o, u.split("#")[0]); }
    return true;
  };
})();
