/* =========================================================
   学習空間 深谷上柴教室 Gトレ教材
   ・教材の一覧は materials.json だけで管理します
   ・AI機能 / ログイン / データベースは使っていません
   ========================================================= */
(function () {
  "use strict";

  // 教科（表示の順番・アイコン文字）
  var SUBJECTS = [
    { name: "公立入試対策", icon: "入" },
    { name: "私立入試対策", icon: "私" },
    { name: "定期試験対策", icon: "定" },
    { name: "理科", icon: "理" },
    { name: "数学", icon: "数" },
    { name: "英語", icon: "英" },
    { name: "国語", icon: "国" },
    { name: "社会", icon: "社" },
    { name: "北辰対策", icon: "北" },
    { name: "英検対策", icon: "検" }
  ];

  var view = document.getElementById("view");
  var crumbs = document.getElementById("crumbs");
  var backBtn = document.getElementById("backBtn");
  var navBar = document.getElementById("navBar");

  var DATA = null;      // { 教科名: [単元, ...] }（フォルダに入っていない単元）
  var FOLDERS = {};     // { 教科名: [{ name: "11月", units: [単元, ...] }, ...] }
  var LOAD_ERROR = "";
  var currentPdfTask = null;

  /* ---------------- 文字のととのえ ---------------- */
  function norm(s) {
    return String(s == null ? "" : s).normalize("NFKC").replace(/\s+/g, " ").trim();
  }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  /* ---------------- 並び順 ---------------- */
  // 「中1」「中2」「中3」（小・高にも対応）→ 数字にする
  function gradeRank(name) {
    var m = norm(name).match(/^(小|中|高)\s*([0-9])/);
    if (!m) return 999;
    return { "小": 0, "中": 10, "高": 20 }[m[1]] + Number(m[2]);
  }
  function gradeLabel(name) {
    var m = norm(name).match(/^((?:小|中|高)\s*[0-9])/);
    return m ? m[1].replace(/\s/g, "") : "";
  }
  // 「3章-13・14」→ [3, 13]
  function chapterKey(name) {
    var m = norm(name).match(/^([0-9]+)\s*章\s*(?:[-‐－ー―]\s*([0-9]+))?/);
    if (!m) return null;
    return [Number(m[1]), m[2] ? Number(m[2]) : 0];
  }
  var collator = new Intl.Collator("ja", { numeric: true });

  function compareTopics(a, b) {
    var ka = chapterKey(a.title), kb = chapterKey(b.title);
    if (ka && !kb) return -1;          // 「○章-○○」があるものを先に
    if (!ka && kb) return 1;
    if (ka && kb) {
      if (ka[0] !== kb[0]) return ka[0] - kb[0];
      if (ka[1] !== kb[1]) return ka[1] - kb[1];
      var c = collator.compare(norm(a.title), norm(b.title));
      if (c) return c;
    }
    return a.order - b.order;          // それ以外は materials.json に書いた順
  }

  function unitChapter(unit) {
    var own = chapterKey(unit.name.replace(/^(?:小|中|高)\s*[0-9]\s*/, ""));
    if (own) return own[0];
    var min = Infinity;
    unit.topics.forEach(function (t) {
      var k = chapterKey(t.title);
      if (k && k[0] < min) min = k[0];
    });
    return min;
  }
  function compareUnits(a, b) {
    var g = gradeRank(a.name) - gradeRank(b.name);
    if (g) return g;
    var ca = unitChapter(a), cb = unitChapter(b);
    if (ca !== cb) return ca === Infinity ? 1 : cb === Infinity ? -1 : ca - cb;
    return a.order - b.order;
  }

  // 細かい単元名を「3章-13・14」と「一次関数の式の求め方」に分ける
  function splitTopic(title) {
    var m = String(title).match(/^\s*([0-9０-９]+\s*章\s*[-‐－ー―]\s*\S+)[\s　]+(.+)$/);
    if (m) return { code: m[1], text: m[2] };
    return { code: "", text: title };
  }

  /* ---------------- materials.json を読む ---------------- */
  function pick(obj, keys) {
    for (var i = 0; i < keys.length; i++) {
      if (obj[keys[i]] != null) return String(obj[keys[i]]);
    }
    return "";
  }

  function buildData(list) {
    if (list && !Array.isArray(list)) list = list["教材"] || list.materials || [];
    var bySubject = {};
    FOLDERS = {};
    SUBJECTS.forEach(function (s) { bySubject[s.name] = []; FOLDERS[s.name] = []; });

    list.forEach(function (row, i) {
      if (!row || typeof row !== "object") return;
      var subject = norm(pick(row, ["教科", "subject"]));
      var unitName = String(pick(row, ["単元", "unit"])).trim();
      var title = String(pick(row, ["細かい単元", "topic", "title"])).trim();
      var url = String(pick(row, ["URL", "url"])).trim();
      var folderName = String(pick(row, ["フォルダ", "folder"])).trim();
      if (!subject) return;
      if (!bySubject[subject]) {
        console.warn("materials.json: 知らない教科名です →", subject, "（数学・英語・国語・理科・社会・定期試験対策・北辰対策・公立入試対策・私立入試対策・英検対策のどれかにしてください）");
        return;
      }
      // フォルダ（例：北辰対策の「11月」「12月」）。単元なしで書くと空のフォルダだけ作れる
      // 「2026入試/過去問/英語」のように / で区切ると、フォルダの中にフォルダを作れる
      var folder = null;
      if (folderName) {
        var parts = folderName.split(/[\/／]/).map(function (x) { return x.trim(); }).filter(Boolean);
        var fl = FOLDERS[subject];
        parts.forEach(function (part) {
          var found = null;
          for (var k = 0; k < fl.length; k++) {
            if (norm(fl[k].name) === norm(part)) { found = fl[k]; break; }
          }
          if (!found) {
            found = { name: part, path: (folder ? folder.path + "/" : "") + part, parent: folder, folders: [], units: [], order: i };
            fl.push(found);
          }
          folder = found;
          fl = found.folders;
        });
      }
      if (!unitName || !title) return;
      var units = folder ? folder.units : bySubject[subject];
      var unit = null;
      for (var j = 0; j < units.length; j++) {
        if (norm(units[j].name) === norm(unitName)) { unit = units[j]; break; }
      }
      if (!unit) { unit = { name: unitName, topics: [], order: i, folder: folder }; units.push(unit); }
      unit.topics.push({ title: title, url: url, order: i, head: String(row["見出し"] || ""), level: String(row["むずかしさ"] || ""), from: Array.isArray(row["出題"]) ? row["出題"] : null });
    });

    Object.keys(bySubject).forEach(function (s) {
      bySubject[s].forEach(function (u) { u.topics.sort(compareTopics); });
      bySubject[s].sort(compareUnits);
      (function sortFolders(list) {
        list.forEach(function (f) {
          f.units.forEach(function (u) { u.topics.sort(compareTopics); });
          f.units.sort(compareUnits);
          sortFolders(f.folders);
        });
      })(FOLDERS[s]);
    });
    return bySubject;
  }

  function loadData() {
    return fetch("materials.json", { cache: "no-cache" })
      .then(function (res) {
        if (!res.ok) throw new Error("materials.json が読みこめませんでした（" + res.status + "）");
        return res.text();
      })
      .then(function (text) {
        var json;
        try {
          json = JSON.parse(text.replace(/^﻿/, ""));
        } catch (e) {
          var pos = (String(e.message).match(/position\s+(\d+)/) || [])[1];
          var line = pos ? text.slice(0, Number(pos)).split("\n").length : null;
          throw new Error("materials.json の書き方にまちがいがあります" +
            (line ? "（" + line + "行目あたり）" : "") +
            "。\n「,」のつけ忘れ・つけすぎや、「\"」の閉じ忘れがないか確認してください。");
        }
        DATA = buildData(json);
      })
      .catch(function (e) {
        LOAD_ERROR = e.message || String(e);
        DATA = buildData([]);
      });
  }

  /* ---------------- URL（PDFの場所）を調べる ---------------- */
  function resolveMaterial(raw) {
    var url = String(raw || "").trim();
    if (!url) return null;

    // (b) Googleドライブの共有リンク → スマホで見やすいプレビュー表示
    if (/^https?:\/\/(drive|docs)\.google\.com\//i.test(url)) {
      var id = (url.match(/\/d\/([a-zA-Z0-9_-]{10,})/) || url.match(/[?&]id=([a-zA-Z0-9_-]{10,})/) || [])[1];
      if (id) {
        var isDocs = /docs\.google\.com\/(document|spreadsheets|presentation)\//i.exec(url);
        var base = isDocs
          ? "https://docs.google.com/" + isDocs[1] + "/d/" + id
          : "https://drive.google.com/file/d/" + id;
        return { type: "drive", embed: base + "/preview", open: base + "/view" };
      }
      return { type: "link", open: url };
    }

    // その他のWebサイトのURL
    if (/^https?:\/\//i.test(url)) return { type: "link", open: url };

    // (a) public/materials フォルダのPDF
    var path = url.replace(/^\.?\//, "").replace(/^public\//, "");
    if (path.indexOf("/") === -1) path = "materials/" + path;   // ファイル名だけでもOK
    // HTMLで作った教材（音声つきの教材など）→ アプリの中で表示
    if (/\.html?([?#]|$)/i.test(path)) return { type: "page", src: encodeURI(decodeURI(path)), open: encodeURI(decodeURI(path)) };
    return { type: "pdf", src: encodeURI(decodeURI(path)), open: encodeURI(decodeURI(path)) };
  }

  /* ---------------- 画面の場所（ルート） ---------------- */
  function findSubject(name) {
    var n = norm(name);
    for (var i = 0; i < SUBJECTS.length; i++) if (SUBJECTS[i].name === n) return SUBJECTS[i].name;
    return null;
  }
  function findByName(items, name, getName) {
    var n = norm(name);
    if (!n) return null;
    var exact = items.filter(function (it) { return norm(getName(it)) === n; });
    if (exact.length) return exact[0];
    // 一部だけでも、1つにしぼれれば開く（QRコードの打ちまちがい対策）
    var part = items.filter(function (it) { return norm(getName(it)).indexOf(n) !== -1; });
    return part.length === 1 ? part[0] : null;
  }

  // フォルダの中（下のフォルダもふくめて）の単元すべて
  function allUnitsIn(list) {
    var all = [];
    list.forEach(function (x) { all = all.concat(x.units, allUnitsIn(x.folders)); });
    return all;
  }
  function folderChain(f) {
    var c = [];
    for (; f; f = f.parent) c.unshift(f);
    return c;
  }
  function folderLabel(f) {
    return folderChain(f).map(function (x) { return x.name; }).join("　");
  }

  var OLD_FOLDER_NAMES = {};
  OLD_FOLDER_NAMES[norm("マスタープリント")] = "類題プリント（大問別）";
  OLD_FOLDER_NAMES[norm("解き直しプリント")] = "類題プリント（大問別）";
  OLD_FOLDER_NAMES[norm("数学の裏技")] = "裏技集";   // 公立入試対策：理科の裏技も入れて名前を変えた（2026-12-25）

  // 理科は単元が「オリジナル要点と対策」1つだけなので、ホーム→理科で 01～ の一覧をすぐ出す（先生の指示：2026-12-08）
  var FLAT_SUBJECTS = ["理科"];
  function soloUnit(subject) {
    if (!subject || FLAT_SUBJECTS.indexOf(subject) < 0 || !DATA || !DATA[subject]) return null;
    var us = DATA[subject];
    return us.length === 1 && !(FOLDERS[subject] || []).length ? us[0] : null;
  }

  // 中身が1つだけのフォルダは、開いたらすぐその中（単元なら教材の一覧）を出す（先生の指示：2026-12-28）
  //   例：裏技集 →（過去問で使える裏技）→ 裏技の一覧。「もどる」もその画面を飛ばす
  function onlyChild(f) {
    if (!f || f.folders.length + f.units.length !== 1) return null;
    return f.folders[0] || f.units[0];
  }
  function onlyUnit(f) { return f && !f.folders.length && f.units.length === 1 ? f.units[0] : null; }
  function skipsOnly(subject) { return !!subject && subject !== TEIKI && !isPick(subject); }
  function upFolder(subject, f) {
    if (skipsOnly(subject)) while (f && onlyChild(f)) f = f.parent;
    return f || null;
  }

  function routeFromURL() {
    var q = new URLSearchParams(location.search);
    var r = { subject: null, folder: null, unit: null, topic: null, missing: "" };
    var s = q.get("subject");
    if (!s) return r;
    // 英語にあった「英検３級 二次試験」は英検対策だけにした。前のURL・QRコードでも開けるように（2026-12-25）
    if (norm(s) === norm("英語") && norm(q.get("unit") || "") === norm("英検３級 二次試験")) {
      s = "英検対策"; q.set("folder", "英検3級"); q.set("unit", "二次試験（面接）");
    }
    r.subject = findSubject(s);
    if (!r.subject) { r.missing = "教科「" + s + "」"; return r; }
    var f = q.get("folder");
    if (f) {
      var fl = FOLDERS[r.subject], cur = null;
      var fparts = f.split(/[\/／]/).filter(Boolean);
      for (var fi = 0; fi < fparts.length; fi++) {
        cur = findByName(fl, fparts[fi], function (x) { return x.name; });
        // 名前を変えたフォルダ：前のURL・QRコードでも開けるように（2026-12-06 マスタープリント・解き直しプリント → 類題プリント（大問別））
        if (!cur && OLD_FOLDER_NAMES[norm(fparts[fi])]) cur = findByName(fl, OLD_FOLDER_NAMES[norm(fparts[fi])], function (x) { return x.name; });
        if (!cur) break;
        fl = cur.folders;
      }
      if (!cur) { r.missing = "フォルダ「" + f + "」"; return r; }
      r.folder = cur;
    }
    var u = q.get("unit");
    if (!u) return r;
    var getName = function (x) { return x.name; };
    var unit = findByName(r.folder ? r.folder.units : DATA[r.subject], u, getName);
    if (!unit && !r.folder) {
      // フォルダ名なしの古いURL・QRコードでも開けるように、フォルダの中も探す
      unit = findByName(allUnitsIn(FOLDERS[r.subject]), u, getName);
    }
    if (!unit) { r.missing = "単元「" + u + "」"; return r; }
    r.unit = unit;
    r.folder = unit.folder || null;
    var t = q.get("topic");
    if (!t) return r;
    var byCode = unit.topics.filter(function (x) { return norm(splitTopic(x.title).code) === norm(t); });
    var topic = byCode.length === 1 ? byCode[0] : findByName(unit.topics, t, function (x) { return x.title; });
    if (!topic) topic = findRenamedTopic(unit, t);
    if (!topic) { r.missing = "細かい単元「" + t + "」"; return r; }
    r.topic = topic;
    return r;
  }

  // 教材を差しかえて「細かい単元」の名前が変わっても、前のURL（ブックマーク・開いていた画面・QR）で開けるようにする（2026-12-05）
  //  1) 「（」より前の名前が同じ教材が1つだけならそれ  2) 解説／問題の種類が同じ教材が単元に1つだけならそれ
  function findRenamedTopic(unit, t) {
    var base = function (s) { return norm(String(s).split(/[（(]/)[0]); };
    var hit = unit.topics.filter(function (x) { return x.url && base(x.title) === base(t); });
    if (hit.length === 1) return hit[0];
    var k = qaKind(t);
    if (!k) return null;
    hit = unit.topics.filter(function (x) { var kk = x.url && qaKind(x.title); return kk && kk.kind === k.kind; });
    return hit.length === 1 ? hit[0] : null;
  }

  function urlFor(subject, unit, topic, folder) {
    folder = folder || (unit && unit.folder) || null;
    var q = new URLSearchParams();
    if (subject) q.set("subject", subject);
    if (folder) q.set("folder", folder.path);
    if (unit) q.set("unit", unit.name);
    if (topic) q.set("topic", topic.title);
    var s = q.toString();
    return location.pathname + (s ? "?" + s : "");
  }

  // 次の画面へ（スマホの「戻る」操作でも1つ前にもどれる）
  function go(subject, unit, topic, folder, extra) {
    var cur = routeFromURL();
    var d = depthOf(subject, unit, topic, folder);
    var up = parentOf({ subject: subject, unit: unit, topic: topic, folder: folder || (unit && unit.folder) || null });
    var fromParent = !!subject && urlFor(up[0], up[1], up[2], up[3]) === urlFor(cur.subject, cur.unit, cur.topic, cur.folder);   // 1つ下の画面へ進んだとき
    history.pushState({ app: true, depth: d, fromParent: fromParent }, "", urlFor(subject, unit, topic, folder) + (extra || ""));
    render(true);
  }
  function depthOf(s, u, t, f) {
    f = f || (u && u.folder);
    return (s ? 1 : 0) + folderChain(f).length + (u && u !== soloUnit(s) ? 1 : 0) + (t ? 1 : 0);
  }

  // 1つ上の画面 [教科, 単元, 細かい単元, フォルダ]
  function parentOf(r) {
    // 定期試験対策：教材 → 学校・学年の画面へ（数学スマートワークの教材も同じ。タブは開いていた所のまま）
    if (r.topic && r.subject === TEIKI) return [r.subject, null, null, isSmartFolder(r.folder) ? r.folder.parent : r.folder];
    if (isPick(r.subject)) return r.topic && !pickDirect(r.subject, r.unit) ? [r.subject, r.unit, null, null] : r.unit ? [r.subject, null, null, null] : [null, null, null, null];
    if (r.topic) return soloUnit(r.subject) === r.unit ? [r.subject, null, null, null] : [r.subject, r.unit, null, null];
    if (r.unit) return [r.subject, null, null, upFolder(r.subject, r.folder)];
    if (r.folder) return [r.subject, null, null, upFolder(r.subject, r.folder.parent)];
    return [null, null, null, null];
  }

  // 「もどる」ボタン：1つ上の画面へ
  function goUp() {
    var r = routeFromURL();
    var parent = parentOf(r);
    var st = history.state;
    if (st && st.app && st.depth === depthOf(r.subject, r.unit, r.topic, r.folder) && st.depth > 0 && st.fromParent) {
      history.back();
    } else {
      history.replaceState({ app: true, depth: depthOf(parent[0], parent[1], parent[2], parent[3]) }, "", urlFor(parent[0], parent[1], parent[2], parent[3]));
      render(true);
    }
  }

  /* ---------------- 画面をつくる ---------------- */
  function setCrumbs(r) {
    var items = [];
    var hasMore = !!r.subject;
    items.push(hasMore ? '<li><a href="' + esc(urlFor()) + '" data-go="home">ホーム</a></li>' : '<li aria-current="page">ホーム</li>');
    if (r.subject) {
      items.push(r.unit || r.folder
        ? '<li><a href="' + esc(urlFor(r.subject)) + '" data-go="subject">' + esc(r.subject) + "</a></li>"
        : '<li aria-current="page">' + esc(r.subject) + "</li>");
    }
    var chain = folderChain(r.folder);
    var hideUnit = skipsOnly(r.subject) && !!r.unit && onlyUnit(r.folder) === r.unit;   // フォルダの中の単元が1つだけなら、単元の名前は出さない
    chain.forEach(function (f, ci) {
      items.push((r.unit && !(hideUnit && !r.topic)) || ci < chain.length - 1
        ? '<li><a href="' + esc(urlFor(r.subject, null, null, f)) + '" data-go="folder" data-fi="' + ci + '">' + esc(f.name) + "</a></li>"
        : '<li aria-current="page">' + esc(f.name) + "</li>");
    });
    if (r.unit && r.unit !== soloUnit(r.subject) && !hideUnit) {
      items.push(r.topic
        ? '<li><a href="' + esc(urlFor(r.subject, r.unit)) + '" data-go="unit">' + esc(r.unit.name) + "</a></li>"
        : '<li aria-current="page">' + esc(r.unit.name) + "</li>");
    }
    if (r.topic) {
      var sp = splitTopic(r.topic.title);
      items.push('<li aria-current="page">' + esc(sp.code || sp.text) + "</li>");
    }
    crumbs.innerHTML = items.join("");
    crumbs.querySelectorAll("a[data-go]").forEach(function (a) {
      a.addEventListener("click", function (ev) {
        ev.preventDefault();
        var g = a.getAttribute("data-go");
        if (g === "home") go(null);
        else if (g === "subject") go(r.subject);
        else if (g === "folder") go(r.subject, null, null, chain[Number(a.getAttribute("data-fi"))]);
        else go(r.subject, r.unit);
      });
    });
  }

  function render(fromNav) {
    stopPdf();
    var r = routeFromURL();
    // 理科の単元一覧（オリジナル要点と対策）の前のURLは、理科の一覧（01～）にする
    if (r.unit && !r.topic && r.unit === soloUnit(r.subject)) {
      history.replaceState(history.state, "", urlFor(r.subject));
      r = routeFromURL();
    }
    notePickRoute(r);
    // 5教科のフォルダのURLは、教科の画面のタブにする（前のURL・QRコードも同じ）
    if (isPick(r.subject) && r.folder && !r.unit && !r.missing) {
      history.replaceState({ app: true, depth: 1 }, "", urlFor(r.subject));
      r = routeFromURL();
    }
    // 中身が1つだけのフォルダは、その中まで進む
    if (skipsOnly(r.subject) && r.folder && !r.unit && !r.missing && onlyChild(r.folder)) {
      var df = r.folder, du = null;
      while (df && onlyChild(df)) { du = onlyUnit(df); if (du) break; df = df.folders[0]; }
      var hs = history.state || {};
      history.replaceState({ app: true, depth: depthOf(r.subject, du, null, df), fromParent: hs.fromParent }, "", urlFor(r.subject, du, null, df));
      r = routeFromURL();
    }
    document.body.setAttribute("data-subject", r.subject || "");
    var screen = r.topic ? "viewer" : r.unit ? "topics" : r.subject ? "units" : "home";   // フォルダの中も "units"
    document.body.setAttribute("data-screen", screen);
    setCrumbs(r);
    setSwap(r);
    noteTeikiRoute(r);

    var notice = "";
    if (r.missing) notice = '<p class="notice">' + esc(r.missing) + " が見つかりませんでした。下から選んでください。</p>";
    if (LOAD_ERROR) notice = '<p class="notice error">' + esc(LOAD_ERROR) + "</p>" + notice;

    if (screen === "home") renderHome(notice);
    else if (screen === "units") renderUnits(r, notice);
    else if (screen === "topics") renderTopics(r, notice);
    else renderViewer(r);

    var titles = { home: "", units: r.folder ? r.subject + " " + folderLabel(r.folder) : r.subject, topics: r.unit && r.unit.name, viewer: r.topic && r.topic.title };
    document.title = (titles[screen] ? titles[screen] + "｜" : "") + "学習空間 深谷上柴教室　Gトレ教材";
    if (fromNav) { window.scrollTo(0, 0); view.focus({ preventScroll: true }); }
    updateBarHeight();
  }

  function renderHome(notice) {
    var html = notice + '<h1 class="screen-title">教科をえらぼう</h1><ul class="list">';
    SUBJECTS.forEach(function (s) {
      var units = DATA[s.name];
      var folders = FOLDERS[s.name] || [];
      var empty = units.length === 0 && folders.length === 0;
      var count = folders.length ? (folders.length + "フォルダ" + (units.length ? "・" + units.length + "単元" : "")) : units.length + "単元";
      if (!empty && isPick(s.name)) count = pickCount(s.name) + "単元";
      html += '<li><button type="button" class="subject-btn' + (empty ? " is-empty" : "") + '" data-s="' + s.name + '"' +
        (empty ? ' aria-disabled="true"' : "") + ">" +
        '<span class="subject-icon" aria-hidden="true">' + s.icon + "</span>" +
        '<span class="subject-name">' + s.name + "</span>" +
        '<span class="subject-meta">' +
        (empty ? '<span class="chip">準備中</span>' : count + '<span class="chev" aria-hidden="true">›</span>') +
        "</span></button></li>";
    });
    html += "</ul>" + installCardHTML() +
      '<button type="button" class="qr-open-btn" id="qrOpenBtn">' +
      '<span class="qr-open-icon" aria-hidden="true">' + QR_ICON_SVG + "</span>" +
      '<span class="qr-open-text"><strong>QRコードを表示</strong>ほかの端末でも開けます</span>' +
      '<span class="chev" aria-hidden="true">›</span></button>';
    view.innerHTML = html;
    view.querySelectorAll(".subject-btn").forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.classList.contains("is-empty")) return;
        go(b.getAttribute("data-s"));
      });
    });
    document.getElementById("qrOpenBtn").addEventListener("click", openQrSheet);
    wireInstallCard();
    maybeAutoAsk();
  }

  /* ---------------- ほかの端末で開く（QRコード） ---------------- */
  var QR_ICON_SVG = '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round">' +
    '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/>' +
    '<path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3" stroke-linecap="round"/></svg>';

  function appHomeURL() {
    // 教科などの選択をふくまない、アプリのトップのURL
    return location.origin + location.pathname.replace(/index\.html$/, "");
  }

  function qrSvg(text) {
    if (typeof qrcode !== "function") return "";
    var q = qrcode(0, "M");
    q.addData(text);
    q.make();
    return q.createSvgTag({ cellSize: 1, margin: 2, scalable: true });
  }

  function openQrSheet() {
    var old = document.getElementById("qrSheet");
    if (old) old.remove();
    var url = appHomeURL();
    var svg = qrSvg(url);
    var opener = document.activeElement;
    var sheet = document.createElement("div");
    sheet.className = "qr-sheet";
    sheet.id = "qrSheet";
    sheet.innerHTML =
      '<div class="qr-panel" role="dialog" aria-modal="true" aria-labelledby="qrTitle">' +
      '<button type="button" class="install-close qr-close" id="qrClose" aria-label="とじる">×</button>' +
      '<h2 class="qr-title" id="qrTitle">ほかの端末で開く</h2>' +
      '<p class="qr-lead">開きたいスマホ・タブレットのカメラで読みとってください。</p>' +
      (svg ? '<div class="qr-code">' + svg + "</div>"
           : '<p class="notice error">QRコードを作れませんでした。下のURLを使ってください。</p>') +
      '<p class="qr-url">' + esc(url) + "</p>" +
      '<button type="button" class="qr-copy" id="qrCopy">URLをコピー</button>' +
      "</div>";
    document.body.appendChild(sheet);
    document.body.classList.add("has-sheet");

    function close() {
      document.removeEventListener("keydown", onKey);
      sheet.remove();
      document.body.classList.remove("has-sheet");
      if (opener && opener.focus) opener.focus();
    }
    function onKey(e) { if (e.key === "Escape") close(); }
    document.addEventListener("keydown", onKey);
    sheet.addEventListener("click", function (e) { if (e.target === sheet) close(); });
    document.getElementById("qrClose").addEventListener("click", close);

    var copyBtn = document.getElementById("qrCopy");
    copyBtn.addEventListener("click", function () {
      var done = function () { copyBtn.textContent = "コピーしました ✓"; };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done, function () { fallbackCopy(url); done(); });
      } else { fallbackCopy(url); done(); }
    });
    document.getElementById("qrClose").focus();
  }

  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    ta.remove();
  }

  /* ---------------- 定期試験対策：学校・学年のフォルダ → 英数理の教材をずらり一覧（先生の指示：2026-12-08） ---------------- */
  // materials.json：教科「定期試験対策」、フォルダ「中2 上柴中」、単元「英語」「数学」「理科」、細かい単元＝教材名
  //  （教材のPDFは各教科と同じものを使う。範囲のスタートにあたる単元から学年の最後まで、書いた順に並ぶ）
  var TEIKI = "定期試験対策";
  // 並び順（先生の指示：2026-12-09）：英語（文法）→ 英語（教科書本文）→ 数学 → 理科 →（社会・国語）
  //   → 復習の単元（英語（教科書本文：復習…）→ 英語（復習：前の範囲も出る））は最後
  var TEIKI_ORDER = ["英語", "英語（教科書本文）", "数学", "理科", "社会", "国語"];
  function teikiRank(name) {
    if (/復習/.test(name)) return 100 + (/教科書本文/.test(name) ? 0 : 1);
    var i = TEIKI_ORDER.indexOf(name);
    if (i < 0) i = TEIKI_ORDER.indexOf(name.replace(/（.*$/, ""));
    return i < 0 ? 99 : i;
  }
  /* 学校・学年の画面はタブ式（先生の指示：2026-12-21 表示が多いので、タブを選んだら単元を選べるように）
       学校の一覧：［中1｜中2］ → 学校 ／ 学校の中：［英語｜数学｜理科｜社会｜国語］ → 教材の種類 → 単元
     選んだタブはこのタブを閉じるまで覚える（教材からもどったとき・他の学校へ切りかえたときも同じ所） */
  var TEIKI_SUBJECTS = ["英語", "数学", "理科", "社会", "国語"];
  var teikiTab = { grade: "", subject: "", kinds: {} };
  try {
    var savedTab = JSON.parse(sessionStorage.getItem("gtore-teiki-tab"));
    if (savedTab && savedTab.kinds) teikiTab = savedTab;
  } catch (e) {}
  function saveTeikiTab() { try { sessionStorage.setItem("gtore-teiki-tab", JSON.stringify(teikiTab)); } catch (e) {} }
  function teikiSubject(name) { return name.replace(/（.*$/, ""); }
  // 「英語（教科書本文）」→「教科書本文」、「数学」→「Gトレ教材」、「英語（復習：前の範囲も出る）」→「復習（前の範囲）」
  function teikiKind(name) {
    var m = name.match(/（(.*)）$/);
    if (!m) return "Gトレ教材";
    if (/^復習/.test(m[1])) return "復習（前の範囲）";
    return m[1].replace(/：復習$/, "の復習");
  }
  function teikiGrade(name) { var m = name.match(/^((?:小|中|高)\d)/); return m ? m[1] : "その他"; }
  // 開いている学校・教材に合わせてタブを覚える（直接URLで開いても、「もどる」でその教科のタブになる）
  function noteTeikiRoute(r) {
    if (r.subject !== TEIKI || !r.folder) return;
    var smart = isSmartFolder(r.folder);
    teikiTab.grade = teikiGrade((smart ? r.folder.parent : r.folder).name);
    if (r.unit) {
      teikiTab.subject = smart ? smartSubject(r.folder) : teikiSubject(r.unit.name);
      teikiTab.kinds[teikiTab.subject] = smart ? (isWorkFolder(r.folder) ? workKind(r.folder) : SMART_NAME) : teikiKind(r.unit.name);
    }
    if (r.unit && smart) {   // 「もどる」で、見ていた単元の見出しが開いているように
      var ui = smartUnits(r.folder).indexOf(r.unit);
      smartSections(r.folder).forEach(function (x) { if (x.items.indexOf(ui) >= 0) setAcc(r.folder.path, x.label, true); });
    }
    if (r.unit && smart && isFuyu(r.folder)) { teikiTab.subject = FUYU; teikiTab.kinds[FUYU] = fuyuName(r.folder); }   // 「もどる」で［冬休み］タブへ
    saveTeikiTab();
  }
  function teikiTabsHTML(cls, label, names, cur) {
    return '<div class="' + cls + '" role="group" aria-label="' + label + '">' + names.map(function (n) {
      return '<button type="button" data-tab="' + esc(n) + '" aria-pressed="' + (n === cur) + '">' + esc(n === SMART_NAME ? "スマートワーク" : n) + "</button>";
    }).join("") + "</div>";
  }
  // タブを押したとき：中身だけ入れかえ、押したボタンに戻す
  function bindTeikiTabs(cls, pick) {
    view.querySelectorAll("." + cls + " button").forEach(function (b) {
      b.addEventListener("click", function () {
        var n = b.getAttribute("data-tab");
        pick(n); saveTeikiTab();
        view.querySelectorAll("." + cls + " button").forEach(function (x) { if (x.getAttribute("data-tab") === n) x.focus({ preventScroll: true }); });
      });
    });
  }
  /* 見やすいレイアウト（先生の指示：2026-12-25）：教材の種類＝同じ大きさのカード、単元＝見出しをタップで開く「たたみ」。
       最初は先頭の見出しだけ開く。開いた見出しはタブを閉じるまで覚える（teikiTab.open。教材からもどっても同じ所が開いている） */
  // GKT 冬休みの宿題は、2027年1月15日からは種類のいちばん後ろへ（先生の指示：2026-12-25）。日付は生徒の機種の時計で見る
  var GKT_LATE = new Date(2027, 0, 15);
  function isLateKind(k) { return /^GKT/.test(k.kind) && new Date() >= GKT_LATE; }
  function kindNote(sub, k) {
    if (/^GKT/.test(k.kind)) return "学力アップ問題集";
    if (/冬休み課題$/.test(k.kind)) return "問題と解説";
    if (/期末テスト$/.test(k.kind)) return "問題と解説";
    if (k.kind === SMART_NAME || k.kind === "スマートワーク") return "1問ずつの解説";
    if (/学校ワーク$/.test(k.kind)) return k.smart ? "ワークの解説" : "ワークのページ";
    if (k.kind === "Gトレ教材") return "まとめと練習問題";
    if (/^教科書本文/.test(k.kind)) return sub === "英語" ? "読みとり・チェッカー" : "教科書のページ";
    if (k.kind === "やさしい教科書") return "読めばわかる解説つき";
    return /^復習/.test(k.kind) ? "前に習った単元" : "";
  }
  function kindCardsHTML(sub, kinds, cur) {
    return '<div class="kind-cards" role="group" aria-label="教材の種類">' + kinds.map(function (k) {
      var note = kindNote(sub, k), name = k.kind === SMART_NAME ? "スマートワーク" : k.kind;
      return '<button type="button" data-tab="' + esc(k.kind) + '" aria-pressed="' + (k.kind === cur) + '"><span class="kind-name">' + esc(name) + "</span>" +
        (note ? '<span class="kind-note">' + esc(note) + "</span>" : "") + "</button>";
    }).join("") + "</div>";
  }
  function accOpen(key, label, first) {
    var m = (teikiTab.open || {})[key];
    return m && label in m ? m[label] : first;
  }
  function setAcc(key, label, on) {
    var o = teikiTab.open = teikiTab.open || {};
    (o[key] = o[key] || {})[label] = on;
    saveTeikiTab();
  }
  // secs：[{ label, count（"6単元"）, html, first（最初から開くか） }]
  function accListHTML(key, secs) {
    var all = secs.length > 2 ? '<div class="acc-tools"><button type="button" class="acc-all"></button></div>' : "";
    return '<div class="acc-list" data-key="' + esc(key) + '">' + all + secs.map(function (s) {
      var on = accOpen(key, s.label, s.first);
      return '<section class="acc"><h2 class="acc-h"><button type="button" class="acc-btn" data-l="' + esc(s.label) + '" aria-expanded="' + on + '"><span class="acc-t">' + esc(s.label) +
        '</span><span class="acc-n">' + esc(s.count) + '</span><span class="acc-c" aria-hidden="true">▾</span></button></h2><div class="acc-body"' + (on ? "" : " hidden") + ">" + s.html + "</div></section>";
    }).join("") + "</div>";
  }
  function bindAcc() {
    view.querySelectorAll(".acc-list").forEach(function (box) {
      var key = box.getAttribute("data-key"), all = box.querySelector(".acc-all"), bs = [].slice.call(box.querySelectorAll(".acc-btn"));
      function isOn(b) { return b.getAttribute("aria-expanded") === "true"; }
      function set(b, on) {
        b.setAttribute("aria-expanded", String(on));
        b.closest(".acc").querySelector(".acc-body").hidden = !on;
        setAcc(key, b.getAttribute("data-l"), on);
      }
      function label() { if (all) all.textContent = bs.every(isOn) ? "すべてとじる" : "すべてひらく"; }
      bs.forEach(function (b) { b.addEventListener("click", function () { set(b, !isOn(b)); label(); }); });
      if (all) all.addEventListener("click", function () { var on = !bs.every(isOn); bs.forEach(function (b) { set(b, on); }); label(); });
      label();
    });
  }
  function renderTeikiSchools(r, notice) {
    var fs = teikiSchoolFolders(), grades = [];
    fs.forEach(function (f) { var g = teikiGrade(f.name); if (grades.indexOf(g) < 0) grades.push(g); });
    grades.sort();
    var cur = grades.indexOf(teikiTab.grade) >= 0 ? teikiTab.grade : grades[0];
    var list = fs.filter(function (f) { return teikiGrade(f.name) === cur; });
    view.innerHTML = notice + '<h1 class="screen-title">' + esc(r.subject) + "：学校をえらぼう</h1>" +
      teikiTabsHTML("teiki-grades", "学年", grades, cur) +
      '<ul class="teiki-schools">' + list.map(function (f, i) {
        return '<li><button type="button" class="item-btn" data-f="' + i + '"><span class="item-main"><span class="item-title">' +
          esc(f.name.replace(/^(?:小|中|高)\d\s*/, "")) + '</span></span><span class="item-right"><span class="chev" aria-hidden="true">›</span></span></button></li>';
      }).join("") + "</ul>";
    bindTeikiTabs("teiki-grades", function (n) { teikiTab.grade = n; renderTeikiSchools(r, ""); });
    view.querySelectorAll(".teiki-schools .item-btn").forEach(function (b) {
      b.addEventListener("click", function () { go(r.subject, null, null, list[Number(b.getAttribute("data-f"))]); });
    });
  }
  // 種類の中の教材：章があれば章ごとにたたむ／英語の教科書本文は Unit の見出しの中に Part ごと（U5-1・U5-2…）の［ガイド｜チェッカー｜プリント］／「（アプリ）」は同じ番号の教材の横のボタン
  var HONBUN_RE = /^((?:NEW HORIZON|Here We Go!)\s*\d)\s+(.+?)\s*本文\s*(読みとりガイド|チェッカー|問題プリント)(?:（(.*)）)?$/;
  // Part ごとに分けた教材（先生の指示：2026-12-25）：教材名「NEW HORIZON 2 Unit 5-1〔Part 1｜p.60〕題名 本文…」→ U5-1（tools/honbun_drill/parts.py と同じ形）
  function honPart(name) {
    var m = name.match(/^Unit (\d+)-(\d+)〔(.+?)｜(.+?)〕(.*)$/);
    return m ? { unit: "Unit " + m[1], code: "U" + m[1] + "-" + m[2], part: m[3], page: m[4], sub: m[5] } : null;
  }
  function teikiTopicsHTML(topics, key, sel) {
    function btn(i, cls, name, extra) {
      var ok = !!resolveMaterial(topics[i].url);
      return '<button type="button" class="' + cls + (ok ? "" : " is-soon") + '" data-t="' + i + '"' + (ok ? "" : ' aria-disabled="true"') + (extra || "") + ">" + name + "</button>";
    }
    var hon = topics.map(function (t) { return String(t.title).trim().match(HONBUN_RE); });
    if (topics.length && hon.every(Boolean)) {
      var units = [], at = {};
      hon.forEach(function (m, i) {
        var k = m[1] + " " + m[2];
        if (!at[k]) units.push(at[k] = { book: m[1], name: m[2], note: "", b: {} });
        at[k].b[m[3]] = i;
        if (m[3] === "読みとりガイド" && m[4]) at[k].note = m[4].split(/[／/]/).pop();
      });
      // Unit ごとの見出しの中に、U5-1・U5-2…（Part ごと）→ 最後に「全部」（Unit まるごと）
      var secs = [], sec = {};
      units.forEach(function (u) {
        var p = u.part = honPart(u.name), k = p ? p.unit : (u.name.match(/^Unit \d+/) || [u.name])[0];
        if (!sec[k]) secs.push(sec[k] = { label: k, units: [], note: "" });
        sec[k].units.push(u);
        if (!p) { sec[k].note = u.note; sec[k].label = u.name; }
      });
      var row = function (u) {
        var p = u.part;
        return '<li class="sw-item hon-item' + (p ? "" : " hon-all") + '"><span class="sw-name"><span class="topic-code">' + esc(p ? p.code : "全部") + '</span><span class="item-title">' +
          (p ? esc(p.sub) + "<small>" + esc(p.part + "　" + p.page) + "</small>" : esc(u.name) + " まるごと<small>テスト前のまとめに</small>") + '</span></span><span class="sw-btns">' +
          [["読みとりガイド", "ガイド", "is-a"], ["チェッカー", "チェッカー", "is-b"], ["問題プリント", "プリント", ""]].map(function (x) {
            return x[0] in u.b ? btn(u.b[x[0]], "sw-open " + x[2], x[1], ' aria-label="' + esc(topics[u.b[x[0]]].title) + '"') : "";
          }).join("") + "</span></li>";
      };
      return '<p class="screen-sub">' + esc(units[0].book) + '　「ガイド」で本文を読む →「チェッカー」「プリント」でたしかめよう。</p>' + accListHTML(key, secs.map(function (x, n) {
        var c = x.units.filter(function (u) { return u.part; }).length;
        return { label: x.label + (x.note ? "　" + x.note : ""), count: c ? c + "つに分割" : "", html: '<ul class="list sw-list">' + x.units.map(row).join("") + "</ul>", first: n === 0 };
      }));
    }
    var no = function (t) { return (norm(t.title).match(/^\d+(?=\s)/) || [""])[0]; }, isApp = function (t) { return /（アプリ）/.test(t.title); }, used = {}, app = {};
    topics.forEach(function (t, i) {
      if (!isApp(t) || !no(t)) return;
      topics.forEach(function (x, j) { if (!isApp(x) && no(x) === no(t) && app[j] === undefined && !used[i]) { app[j] = i; used[i] = true; } });
    });
    var canMatome = teikiBundleKind(sel.kind);
    function rows(list) {
      var pdfs = canMatome ? list.filter(function (i) { return isPdfTopic(topics[i]) && !isApp(topics[i]); }) : [];
      return (pdfs.length >= 2 ? matomeRowHTML('data-mt-t="' + pdfs[0] + '"', [["q", "ひらく", "is-a"]], pdfs.length + "冊を1画面で") : "") +
        '<ul class="pick-list">' + list.map(function (i) {
        var sp = splitTopic(topics[i].title), ok = !!resolveMaterial(topics[i].url);
        return "<li>" + btn(i, "item-btn topic", '<span class="item-main">' + (sp.code ? '<span class="topic-code">' + esc(sp.code) + "</span>" : "") +
          '<span class="item-title">' + esc(sp.text) + '</span></span><span class="item-right">' + (ok ? '<span class="chev" aria-hidden="true">›</span>' : '<span class="chip">準備中</span>') + "</span>") +
          (app[i] !== undefined ? btn(app[i], "pick-app", "アプリ", ' aria-label="' + esc(topics[app[i]].title) + '"') : "") + "</li>";
      }).join("") + "</ul>";
    }
    var ids = topics.map(function (t, i) { return i; }).filter(function (i) { return !used[i]; });
    if (sel.smart) {   // 番号ごとの解説がある種類：まとめて開くPDFは下にたたんでおく（チェッカーは開いておく）
      var drill = /drill\//.test((topics[0] || {}).url || "");
      return accListHTML(key + "|まとめ", [{ label: drill ? "タブレットで1問ずつ（覚えるチェッカー）" : (sel.kind === WORK_KIND ? "章を" : "") + "まとめて開く", count: ids.length + "冊", html: rows(ids), first: drill }]);
    }
    var chap = function (i) { var m = norm(splitTopic(topics[i].title).code || "").match(/^(\d+)章/); return m ? m[1] + "章" : ""; };
    if (!chap(ids[0]) || !ids.some(function (i) { return chap(i) && chap(i) !== chap(ids[0]); })) return rows(ids);
    var secs = [], by = {}, c = "";
    ids.forEach(function (i) { c = chap(i) || c;   // 章の番号がない教材は、すぐ前の章に入れる
      if (!by[c]) secs.push(by[c] = { label: c, ids: [] }); by[c].ids.push(i); });
    return accListHTML(key, secs.map(function (x, n) { return { label: x.label, count: x.ids.length + "単元", html: rows(x.ids), first: n === 0 }; }));
  }
  function renderTeiki(r, notice) {
    var f = r.folder, smart = f.folders.filter(function (x) { return isSmartFolder(x) && !isWorkFolder(x); })[0], works = f.folders.filter(isWorkFolder);
    // 教科ごとに、教材の種類（Gトレ教材・スマートワーク・教科書本文・学校ワーク・復習）をまとめる
    var by = {};
    function add(sub, kind, item) { (by[sub] = by[sub] || []).push({ kind: kind, item: item }); }
    f.units.slice().sort(function (a, b) { return teikiRank(a.name) - teikiRank(b.name) || a.order - b.order; })
      .forEach(function (u) { add(teikiSubject(u.name), teikiKind(u.name), u); });
    if (smart) {
      var ma = by["数学"] = by["数学"] || [];
      ma.unshift({ kind: SMART_NAME, smart: smart });   // 数学はスマートワークを最初に開く（先生の指示：2026-12-21）
    }
    works.forEach(function (work) {   // 学校ワーク（数学・理科）：単元ごと（問題・解説・やさしい）を上に、章をまとめて開くPDFを下に
      var sj = smartSubject(work), kd = workKind(work), wk = (by[sj] = by[sj] || []).filter(function (k) { return k.kind === kd; })[0];
      if (wk) wk.smart = work; else by[sj].push(wk = { kind: kd, smart: work });
      if (!/学校ワーク$/.test(kd)) { by[sj].splice(by[sj].indexOf(wk), 1); by[sj].unshift(wk); }   // 冬休み課題・学力アップ問題集は先頭（最初に開く）
    });
    var fuyu = works.filter(isFuyu);
    if (fuyu.length) by[FUYU] = fuyu.map(function (w) { var k = (by[smartSubject(w)] || []).filter(function (x) { return x.smart === w; })[0]; return { kind: fuyuName(w), smart: w, item: k && workKind(w) === "冬休み課題" ? k.item : undefined }; }).sort(function (a, b) { function k(x) { return /期末/.test(x.kind) ? 1 : /^数学/.test(x.kind) ? 0 : 2; } return k(a) - k(b); });
    if (by["国語"]) by["国語"].sort(function (a, b) { return (b.smart ? 1 : 0) - (a.smart ? 1 : 0); });   // 国語は学校ワーク（番号ごとの解説・教科書つき）を先に
    Object.keys(by).forEach(function (sj) { by[sj] = by[sj].filter(function (k) { return !isLateKind(k); }).concat(by[sj].filter(isLateKind)); });
    var subs = Object.keys(by).sort(function (a, b) {
      if (a === FUYU || b === FUYU) return a === FUYU ? -1 : 1;
      var x = TEIKI_SUBJECTS.indexOf(a), y = TEIKI_SUBJECTS.indexOf(b);
      return (x < 0 ? 99 : x) - (y < 0 ? 99 : y);
    });
    var html = notice + '<h1 class="screen-title">' + esc(f.name) + "</h1>";
    if (!subs.length) { view.innerHTML = html + '<p class="empty">このフォルダの教材は準備中です。</p>'; return; }
    var sub = subs.indexOf(teikiTab.subject) >= 0 ? teikiTab.subject : subs[0];
    var kinds = by[sub];
    var sel = kinds.filter(function (k) { return k.kind === teikiTab.kinds[sub]; })[0] || kinds[0];
    html += teikiTabsHTML("teiki-tabs", "教科", subs, sub) + '<div class="teiki-body" data-sub="' + esc(sub) + '">';
    html += kinds.length > 1 ? kindCardsHTML(sub, kinds, sel.kind)
      : '<h2 class="grade-label">' + esc(sel.kind) + "</h2>";
    var topics = [];
    if (sel.smart) html += smartListHTML(sel.smart);
    if (sel.item) {
      topics = sel.item.topics.slice().sort(function (a, b) { return a.order - b.order; });
      html += teikiTopicsHTML(topics, f.path + "|" + sub + "|" + sel.kind, sel);
    }
    view.innerHTML = html + "</div>";
    bindTeikiTabs("teiki-tabs", function (n) { teikiTab.subject = n; renderTeiki(r, ""); });
    bindTeikiTabs("kind-cards", function (n) { teikiTab.subject = sub; teikiTab.kinds[sub] = n; renderTeiki(r, ""); });
    if (sel.smart) bindSmartList(r, sel.smart);
    bindAcc();
    view.querySelectorAll("[data-t]").forEach(function (b) {
      b.addEventListener("click", function () {
        if (!b.classList.contains("is-soon")) go(r.subject, sel.item, topics[Number(b.getAttribute("data-t"))]);
      });
    });
    view.querySelectorAll(".mt-open[data-mt-t]").forEach(function (b) {
      b.addEventListener("click", function () { go(r.subject, sel.item, topics[Number(b.getAttribute("data-mt-t"))], null, "&matome=1"); });
    });
  }

  /* ---------------- 数学スマートワーク（先生の指示：2026-12-20） ----------------
     materials.json：教科「定期試験対策」、フォルダ「中2 上柴中/数学スマートワーク」、単元「61 二等辺三角形の性質」、
     細かい単元「問題（p.134〜135）」「くわしい解説」。学校ごとのテスト範囲の Section だけ書く（tools/smartwork/register.py）。
     PDFと同じ名前の .daimon.json：marks・nav（大問＝1 STEP1・2 STEP2・3 Brush Up・4 Study・5 Check、小問＝(1)→10、(1)①→11）と
     btn（[ページ, よこ, たて, 大問, 小問, 字]＝問題番号の所。ボタンは出さない。黄色く光らせる幅に使う）。 */
  var SMART_NAME = "数学スマートワーク";
  // 学校ワークも同じしくみ（先生の指示：2026-12-22）。フォルダ「中2 上柴中/数学学校ワーク」、単元「6-1 確率の求め方」（章-番号）。tools/smartwork/register_work.py
  // 理科は「中1 幡羅中/理科学校ワーク」、単元「84 22 火山の噴火…」（はじめのページ番号＋題名）
  var WORK_KIND = "学校ワーク";
  // 社会は「中2 上柴中/地理学校ワーク」「…/歴史学校ワーク」（先生の指示：2026-12-23）。タブは［地理・学校ワーク］［歴史・学校ワーク］
  // 冬休み課題（川本中2年 理科）・GKT学力アップ問題集（中2 数学・国語）も同じしくみ（先生の指示：2026-12-23）。種類の名前は、フォルダ名から教科をとった残り
  var WORK_RE = /^(?!数学スマート)(英語|数学|理科|社会|国語|地理|歴史)(学校ワーク|冬休み課題|期末テスト|学力アップ問題集|スマートワーク)$/;
  function isWorkFolder(f) { return !!(f && f.parent && WORK_RE.test(norm(f.name))); }   // 「英語スマートワーク」もここ（数学スマートワークは別：SMART_NAME）
  function isEigoSmart(f) { return isWorkFolder(f) && /^英語スマートワーク$/.test(norm(f.name)); }
  function isShakaiWork(f) { return isWorkFolder(f) && /^(地理|歴史)/.test(norm(f.name)); }
  function isRikaWork(f) { return isWorkFolder(f) && (/^(理科|地理|歴史)/.test(norm(f.name)) || /^(国語学校|英語スマート|英語学校)ワーク/.test(norm(f.name))); }   // 単元の番号＝はじめのページ番号のもの（英語学校ワーク＝三尻中1年 2026-12-25）
  function workKind(f) { var m = norm(f.name).match(WORK_RE); return m[2] === "学力アップ問題集" ? "GKT 冬休みの宿題" : (isShakaiWork(f) ? m[1] + "・" : "") + m[2]; }
  // 上柴中1年・2年の冬休み課題と期末テスト（先生の指示：2026-12-24）：学校の画面のいちばん先頭に［冬休み］タブを出す。教科のタブの中でも先頭
  var FUYU = "冬休み";
  function isFuyu(f) { return isWorkFolder(f) && (/上柴中$/.test(norm(f.parent.name)) && /^(数学|社会)(冬休み課題|期末テスト)$/.test(norm(f.name)) || /^中\s*1\s*藤沢中$/.test(norm(f.parent.name)) && /^(数学|理科|英語)冬休み課題$/.test(norm(f.name))); }   // 藤沢中1年（数学・理科・英語）も（2026-12-25）
  function fuyuName(f) { return workKind(f) === "期末テスト" ? "数学　2学期期末テスト" : smartSubject(f) + "　冬休み課題"; }
  function fuyuGroup(f, no) {
    if (workKind(f) === "期末テスト") return "2学期 期末テスト（問題と解説）";
    if (/藤沢中$/.test(norm(f.parent.name))) return { "数学": no < 5 ? "比例・反比例" : no < 8 ? "実力テスト過去問（R8.1.9 実施）" : "実力テスト過去問（R6.2.7 実施）", "理科": "理科の復習 ①〜⑥（身のまわりの物質）", "英語": no < 5 ? "単語・熟語（48問）" : "英文（18問）" }[smartSubject(f)];
    if (smartSubject(f) === "数学") return "冬休みの課題（4月〜12月の総復習）";
    return /^中\s*1/.test(norm(f.parent.name)) ? (no < 2 ? "地理" : "歴史マスターへの道") : (no < 4 ? "近代世界史編" : "近世編");
  }
  function isGKT(f) { return isWorkFolder(f) && /学力アップ問題集$/.test(norm(f.name)); }
  function smartSubject(f) { return isShakaiWork(f) ? "社会" : isWorkFolder(f) ? norm(f.name).match(WORK_RE)[1] : "数学"; }
  var KOKU_K1Y = [[72, "蜘蛛の糸・漢字"], [77, "河童と蛙"], [80, "オツベルと象"], [93, "日本語の文字・漢字"], [96, "子どもの権利・漢字"], [104, "言葉がつなぐ世界遺産"], [114, "単語・熟語・漢字"], [122, "四季の詩"], [124, "少年の日の思い出"], [138, "方言と共通語・漢字・復習"]];
  var KOKU_K2Y = [[81, "坊っちゃん"], [83, "短歌"], [94, "夏の葬列・漢字"], [106, "説明文（ガイアの知性・学ぶ力）"], [118, "文法（付属語）"], [125, "豚・走れメロス"], [139, "言葉・漢字"]];
  // 理科の見出し（学校ごとに、はじめのページ番号 → 見出し）
  var RIKA_WORK_GROUPS = {
    "中1 上柴中": [[76, "大地"], [104, "光・音"], [118, "力のはたらき"]], "中1 幡羅中": [[76, "大地"], [104, "光・音"], [118, "力のはたらき"]],
    "中2 川本中 英語": [[72, "Unit 5　be sure that ～・数えられない名詞"], [78, "Unit 6　比較（-er・-est・more・most・better・best・as ～ as）"], [89, "Real Life English 6・シャッフルテスト"], [94, "Stage Activity 2・Let's Read 2"], [98, "Unit 7　受け身"], [109, "Real Life English 7・受け身の使い分け"]],   // 2026-12-25
    "中2 明戸中 英語": [[122, "Unit 6　as ～ as・Unit のまとめ"], [128, "Real Life English 6・文法のまとめ5・長文・Let's Read 2"], [134, "Unit 7　受け身"], [150, "Unit 7 のまとめ・Real Life English 7・文法のまとめ6"], [154, "長文（My Life in Japan 7）・Let's Read 3"]],
    "中2 三尻中 英語": [[52, "Unit 5　It is ～（for 人）to …"], [56, "文法2　助動詞"], [58, "Daily Life 5・6"]],   // 2026-12-25
    "中1 藤沢中 英語": [[76, "Unit 7　現在進行形・感嘆文"], [84, "Real Life English 3　道案内"], [86, "Unit 8　want to ～・look"], [94, "Real Life English 4・Stage Activity 2"], [98, "Unit 9　過去形"], [106, "Real Life English 5　絵はがき"], [108, "Unit 10　was・were・There is ～"], [116, "Real Life English 6・Stage Activity 3"]],
    "中1 幡羅中 英語": [[47, "Unit 8　want to ～・look"], [51, "Unit 9　過去形"], [57, "Unit 10　was・were・There is ～"], [63, "Real Life English 6・文法チェック"]],
    "中1 上柴中 英語": [[105, "Unit 8　want to ～・look"], [117, "Real Life English 4・長文（My Life in Japan 5・Active Reading 3）"], [120, "Unit 9　過去形"], [132, "Real Life English 5・文法のまとめ7・長文（My Life in Japan 6・Active Reading 4）"], [136, "Unit 10　was・were・There is ～"], [148, "Real Life English 6・文法のまとめ8・長文・Let's Read"]],
    "中2 上柴中 英語": [[70, "Unit 5　be動詞＋形容詞＋that・think that"], [78, "Unit 6　比較（-er・-est・more・most・better・best・as ～ as）"], [92, "Real Life English 6・Stage Activity 2・Let's Read 2・読解のコツ"]], "中2 藤沢中 英語": [[78, "Unit 6　比較（-er・-est・more・most・better・best・as ～ as）"], [92, "Real Life English 6・Stage Activity 2・読解のコツ"]],   // 英語の学校ワーク（2026-12-25）
    "中2 上柴中": [[86, "天気"], [106, "電気"]], "中2 江南中": [[86, "天気"], [106, "電気"]],
    "中2 川本中": [[71, "天気"], [92, "電気"]], "中2 三尻中": [[71, "天気"], [92, "電気"]],
    "中2 藤沢中": [[76, "天気"], [98, "電気"]], "中2 明戸中": [[52, "天気"], [60, "電気"]],
    // 国語：「学校 国語」（3学期期末の範囲。作品・文法はワークのページ順）
    "中1 上柴中 国語": KOKU_K1Y,
    "中1 幡羅中 国語": KOKU_K1Y,
    "中1 岡部中 国語": KOKU_K1Y,
    "中1 藤沢中 国語": KOKU_K1Y,
    "中1 三尻中 国語": KOKU_K1Y,
    "中2 上柴中 国語": KOKU_K2Y,
    "中2 幡羅中 国語": KOKU_K2Y,
    "中2 川本中 国語": KOKU_K2Y,
    "中2 藤沢中 国語": KOKU_K2Y,
    "中2 三尻中 国語": KOKU_K2Y,
    "中2 明戸中 国語": KOKU_K2Y,
    "中2 南中 国語": KOKU_K2Y,
    "中2 江南中 国語": [[83, "坊っちゃん"], [96, "夏の葬列"], [114, "学ぶ力"], [118, "話し合い・文法"], [123, "漢字"], [124, "豚・走れメロス"]],
    // 英語の学校ワーク：「学校 英語」（Here We Go! 準拠。2026-12-25 先生の指示：解説を作成・発音をのせる）
    "中1 三尻中 英語": [[70, "Daily Life 3　時刻"], [72, "Daily Life 4　道案内・How long・疑問詞・他者紹介"], [80, "Unit 7　過去形・感嘆文・was／were"], [92, "Daily Life 5　イベントの案内"], [94, "Unit 8　現在進行形・過去進行形"], [103, "現在と過去の文・Let's Read 2"], [107, "You Can Do It! 3　学校の紹介"]],
    // 社会：「学校 地理／歴史」
    "中2 上柴中 歴史": [[26, "5章 開国と近代日本の歩み"], [52, "6章 二度の世界大戦と日本"]],
    "中2 三尻中 歴史": [[2, "4章 近世の日本"], [26, "5章 開国と近代日本の歩み"]],
    "中2 江南中 歴史": [[30, "開国と近代日本"], [60, "二度の世界大戦と日本"]],
    "中2 川本中 歴史": [[2, "近世の日本"]],
    "中1 幡羅中 歴史": [[36, "中世の日本"], [62, "近世の日本"], [68, "重要用語チェック"], [76, "練習問題（記述）"]],
    "中1 幡羅中 地理": [[38, "アジア州"], [48, "ヨーロッパ州"], [76, "重要用語チェック"], [84, "練習問題（記述）"]],
    "中1 上柴中 地理": [[38, "ヨーロッパ州"], [44, "アフリカ州"], [48, "まとめ①・資料の読み取り・記述"], [54, "北アメリカ州"], [60, "南アメリカ州"], [64, "オセアニア州"], [68, "まとめ②・資料の読み取り・総合問題"], [74, "重要用語マスター（233語）"]],
    "中1 岡部中 地理": [[38, "ヨーロッパ州"], [44, "アフリカ州"], [48, "まとめ①・資料の読み取り・記述"], [54, "北アメリカ州"], [60, "南アメリカ州"], [64, "オセアニア州"], [68, "まとめ②・資料の読み取り・総合問題"], [74, "重要用語マスター（233語）"]],
    "中2 藤沢中 地理": [[22, "九州地方"], [28, "中国・四国地方"], [34, "近畿地方"], [40, "記述問題②"], [42, "中部地方"], [48, "関東地方"], [54, "東北地方"], [60, "北海道地方"], [66, "総合整理・記述問題③"], [74, "重要用語チェック"]],
    "中2 川本中 地理": [[42, "中部地方"], [48, "関東地方"], [54, "東北地方"], [60, "北海道地方"], [66, "総合整理・記述問題③"], [74, "重要用語チェック"]],
    "中2 江南中 地理": [[34, "近畿地方"], [40, "入試へのアプローチ①"], [42, "中部地方"], [48, "関東地方"], [54, "東北地方"], [60, "北海道地方"], [66, "入試へのアプローチ②"], [68, "持続可能な地域の在り方"], [76, "基本用語（一問一答）"]],
    "中2 三尻中 地理": [[66, "総合整理 日本の諸地域"], [68, "記述問題"], [74, "重要用語チェック"]],
    "中2 上柴中 地理": [[28, "中国・四国地方"], [36, "近畿地方"], [42, "中部地方"], [48, "まとめ①・資料の読み取り"], [52, "関東地方"], [58, "東北地方"], [64, "北海道地方"], [70, "まとめ②・資料の読み取り"], [78, "重要用語マスター"]]
  };
  // 英語スマートワーク（NEW HORIZON 準拠。2026-12-23 先生の指示）：はじめのページ番号 → 見出し
  var EIGO_SMART_GROUPS = { 1: [[144, "Unit 8　want to ～・look ＋ 形容詞"], [162, "Real Life English 4　レストラン"], [168, "Unit 9　一般動詞の過去形"], [188, "Unit 10　was・were・過去進行形・There is"], [206, "Real Life English 6　病院"]],
    2: [[120, "Unit 5　how to ～・I'm sure that ～"], [132, "Unit 6　比較"], [156, "Real Life English 6　電車の乗りかえ"], [170, "Unit 7　受け身"], [194, "Real Life English 7　買い物"]] };
  var SMART_GROUPS = [[56, "三角形の合同条件"], [59, "三角形の合同を使った証明"], [61, "二等辺三角形"], [66, "直角三角形"], [69, "平行四辺形"],
    [73, "いろいろな四角形"], [77, "平行線と面積"], [80, "場合の数(1)"], [83, "場合の数(2)"], [86, "確率(1)"], [89, "確率(2)"], [92, "データの読み取り"]];
  // 中1（Section 64〜102：平面図形・空間図形・データの活用。2026-12-21 追加）。Section の番号が中2と重なるので、学年で分ける
  var SMART_GROUPS1 = [[64, "基本の作図"], [70, "作図の利用"], [75, "おうぎ形"], [78, "平面図形の移動"], [81, "いろいろな立体"], [86, "立体の表面積と体積"],
    [90, "直線や平面の位置関係"], [93, "多面体"], [97, "データの活用(1)"], [100, "データの活用(2)"]];
  function smartGroups(f) { return f && f.parent && /^中\s*1/.test(norm(f.parent.name)) ? SMART_GROUPS1 : SMART_GROUPS; }
  function isSmartFolder(f) { return !!(f && f.parent && norm(f.name) === norm(SMART_NAME)) || isWorkFolder(f); }
  function isSmart(r) { return !!(r && r.topic && r.unit && isSmartFolder(r.unit.folder)); }
  function smartSec(u) { var m = norm(u.name).match(/^([0-9]+)(-[0-9]+)?\s*(.*)$/); return { no: m ? Number(m[1]) : 0, code: m ? m[1] + (m[2] || "") : "", title: m ? u.name.replace(/^\s*[0-9０-９]+(-[0-9]+)?\s*/, "") : u.name }; }
  // 国語の学校ワークだけ：「教科書（答えの根拠に黄色マーカー）」（kind b）も同じ単元に入れて［問題｜解説｜教科書］にする（先生の指示：2026-12-23）
  function isBook(t) { return !!(t && t.url && /^教科書/.test(String(t.title).trim())); }
  function smartKind(t) { return isBook(t) ? "b" : qaKind(t.title).kind; }
  function smartTopic(u, kind) {
    if (kind === "b") return u.topics.filter(isBook)[0] || null;
    return u.topics.filter(function (t) { var k = t.url && qaKind(t.title); return k && k.kind === kind; })[0] || null;
  }
  function smartUnits(f) { return f.units.slice().sort(function (a, b) { return a.order - b.order; }); }
  function renderSmart(r, notice) {
    view.innerHTML = notice + '<h1 class="screen-title">' + esc(r.folder.parent.name) + "　" + esc(r.folder.name) + "：単元をえらぼう</h1>" + smartListHTML(r.folder);
    bindSmartList(r, r.folder); bindAcc();
  }
  // 単元を見出しごとに分ける：[{ label, items: [単元の番号] }]
  function smartSections(f) {
    var us = smartUnits(f), out = [], prev = 0, back = false;
    us.forEach(function (u, i) {
      var s = smartSec(u), g = "";
      if (s.no < prev) back = true;   // 番号がもどったら、そこから先は「前の範囲（復習）」
      prev = s.no;
      if (isGKT(f) && !s.no) g = "まるごと開く";   // 単元0＝1冊まるごと。問題⇔解説も切りかわる（先生の指示：2026-12-23）
      else if (isGKT(f)) g = smartSubject(f) === "数学" ? (s.no < 5 ? "正の数・負の数" : s.no < 9 ? "文字の式" : s.no < 13 ? "反比例・一次関数" : s.no < 17 ? "図形" : s.no < 21 ? "データの活用・確率" : s.no < 25 ? "説明する問題（数と式）" : s.no < 29 ? "説明する問題（関数・グラフ）" : s.no < 33 ? "図形の証明" : "説明する問題（データの活用）") : "大問1〜19";
      else if (isFuyu(f)) g = fuyuGroup(f, s.no);
      else if (isWorkFolder(f) && workKind(f) === "冬休み課題") g = "冬休み課題（実戦問題）";
      else if (isEigoSmart(f)) (EIGO_SMART_GROUPS[/^中\s*1/.test(norm(f.parent.name)) ? 1 : 2]).forEach(function (x) { if (s.no >= x[0]) g = x[1]; });
      else if (isRikaWork(f)) (RIKA_WORK_GROUPS[norm(f.parent.name) + (isShakaiWork(f) || smartSubject(f) === "国語" || smartSubject(f) === "英語" ? " " + norm(f.name).slice(0, 2) : "")] || []).forEach(function (x) { if (s.no >= x[0]) g = x[1]; });
      else if (isWorkFolder(f)) g = s.no + "章";
      else smartGroups(f).forEach(function (x) { if (s.no >= x[0]) g = x[1]; });
      if (back) g = "復習：前の範囲も出る（" + g + "）";
      if (!out.length || out[out.length - 1].label !== g) out.push({ label: g, items: [] });
      out[out.length - 1].items.push(i);
    });
    return out;
  }
  function smartListHTML(f) {
    var us = smartUnits(f), secs = smartSections(f);
    var html = '<p class="screen-sub">わからない番号は「解説」へ。' + (us.some(function (u) { return smartTopic(u, "e"); }) ? "まだわからないときは「やさしい」へ。" : "") +
      (us.some(function (u) { return smartTopic(u, "b"); }) ? "「教科書」は答えの根拠に黄色いマーカーつき。" : "") + '</p>';
    function row(i) {
      var u = us[i], s = smartSec(u);
      return '<li class="sw-item"><span class="sw-name"><span class="topic-code">' + (isGKT(f) && !s.no ? "全部" : (isRikaWork(f) ? "p." : isGKT(f) ? "大問" : "") + s.code) + '</span><span class="item-title">' + esc(s.title) + "</span></span>" +
        '<span class="sw-btns"><button type="button" class="sw-open" data-i="' + i + '" data-k="q">問題</button>' +
        '<button type="button" class="sw-open is-a" data-i="' + i + '" data-k="a">解説</button>' +
        (smartTopic(u, "e") ? '<button type="button" class="sw-open is-e" data-i="' + i + '" data-k="e">やさしい</button>' : "") +
        (smartTopic(u, "b") ? '<button type="button" class="sw-open is-b" data-i="' + i + '" data-k="b">教科書</button>' : "") + "</span></li>";
    }
    var few = us.length <= 4;   // 単元が少ないときは、はじめからすべて開いておく
    // 見出し（章）ごとに「まとめて見る」：その見出しの単元を1画面に続けて表示（先生の指示：2026-12-25）
    function matome(x, n) {
      var ks = MATOME_KINDS.filter(function (k) { return x.items.some(function (i) { return isPdfTopic(smartTopic(us[i], k[0])); }); });
      return x.items.length >= 2 && ks.length ? matomeRowHTML('data-mt="' + n + '"', ks, x.items.length + (isGKT(f) ? "問" : "単元") + "を1画面で") : "";
    }
    return html + accListHTML(f.path, secs.map(function (x, n) {
      return { label: x.label, count: x.label === "まるごと開く" ? "1冊" : x.items.length + (isGKT(f) ? "問" : "単元"), html: matome(x, n) + '<ul class="list sw-list">' + x.items.map(row).join("") + "</ul>",
        first: few || n === 0 || (n === 1 && secs[0].items.length === 1 && x.items.length <= 8) };
    }));
  }
  function bindSmartList(r, f) {
    var us = smartUnits(f);
    view.querySelectorAll(".sw-open[data-i]").forEach(function (b) {
      b.addEventListener("click", function () {
        var u = us[Number(b.getAttribute("data-i"))], t = smartTopic(u, b.getAttribute("data-k"));
        if (t) go(r.subject, u, t);
      });
    });
    var secs = smartSections(f);
    view.querySelectorAll(".mt-open[data-mt]").forEach(function (b) {
      b.addEventListener("click", function () {
        var k = b.getAttribute("data-k"), sec = secs[Number(b.getAttribute("data-mt"))];
        var u = sec && sec.items.map(function (i) { return us[i]; }).filter(function (x) { return isPdfTopic(smartTopic(x, k)); })[0];
        if (u) go(r.subject, u, smartTopic(u, k), null, "&matome=1");
      });
    });
  }
  // 教材画面：［‹ 前の単元｜ほかの問題へ いま 61 STEP2 (3) ▾｜次の単元 ›］
  function smartNavHTML(r) {
    var us = smartUnits(r.unit.folder), i = us.indexOf(r.unit);
    return '<div class="set-row sw-nav" id="swNav">' +
      '<button type="button" class="tool-btn sw-step" data-step="-1" aria-label="前の単元"' + (i <= 0 ? " disabled" : "") + ">‹</button>" +
      '<button type="button" class="nav-open" id="swOpen" aria-expanded="false" aria-controls="swPanel"><span class="nav-open-t">ほかの問題へ</span>' +
      '<span class="nav-now" id="swNow"></span><span class="nav-caret" aria-hidden="true">▾</span></button>' +
      '<button type="button" class="tool-btn sw-step" data-step="1" aria-label="次の単元"' + (i >= us.length - 1 ? " disabled" : "") + ">›</button></div>" +
      '<div class="nav-panel sw-panel" id="swPanel" hidden></div>';
  }
  function smartGo(r, unit, topic, at, w) {
    // 履歴を積まずに入れかえる（「もどる」は単元の一覧へ）
    var url = urlFor(r.subject, unit, topic);
    if (at) url += "&page=" + at.page + (at.y > 0.005 ? "&y=" + at.y.toFixed(4) : "");
    if (w) url += "&hl=" + w.d + "-" + (w.s || 0);
    history.replaceState(history.state, "", url);
    window.scrollTo(0, 0);
    render(true);
  }
  function smartOpenAt(r, unit, topic, w) {
    return loadDaimon(topic.url).then(function (mp) { smartGo(r, unit, topic, w && mp ? placeOf(mp, w) : null, w); });
  }
  // いま見ている問題。ジャンプした直後はその番号、動かしたら画面の上のほうの線にある番号
  function smartWhere(task, mp) {
    if (task.smartHold && Math.abs(window.scrollY - task.smartHold.y) < 40) return task.smartHold.w;
    var tools = document.querySelector(".viewer-tools");
    var top = tools ? tools.getBoundingClientRect().bottom : 0;
    var line = top + (window.innerHeight - top) * 0.22, pos = null;
    task.pages.forEach(function (p) {
      var rc = p.box.getBoundingClientRect();
      if (rc.height && rc.top <= line) pos = { page: p.num, y: Math.min(1, (line - rc.top) / rc.height) };
    });
    if (!pos || !mp || !mp.marks) return null;
    var hit = null;
    mp.marks.forEach(function (m) {
      if (m[0] > pos.page || (m[0] === pos.page && m[1] > pos.y)) return;
      // 横にならぶ問題（同じ高さ）は、左の番号にする
      if (hit && hit[0] === m[0] && Math.abs(hit[1] - m[1]) < 0.006 && hit[2] === m[2] && hit[3]) return;
      hit = m;
    });
    return hit ? { d: hit[2], s: hit[3] } : null;
  }
  function smartLabel(mp, w) {
    if (!w || !mp || !mp.nav) return "";
    var d = "", s = "";
    mp.nav.forEach(function (m) { if (m[2] !== w.d) return; if (!m[3]) d = d || m[4]; else if (m[3] === w.s) s = s || m[4]; });
    return d + (s ? " " + s : "");
  }
  function setupSmart(task, r) {
    if (!isSmart(r)) return Promise.resolve();
    var kind = smartKind(r.topic), folder = r.unit.folder, us = smartUnits(folder), sec = smartSec(r.unit);
    var hl = (new URLSearchParams(location.search).get("hl") || "").split("-").map(Number);
    if (hl.length === 2) {
      var q = new URLSearchParams(location.search); q.delete("hl");
      history.replaceState(history.state, "", location.pathname + "?" + q.toString());
    }
    return loadDaimon(r.topic.url).then(function (mp) {
      if (task.cancelled) return;
      var openBtn = document.getElementById("swOpen"), panel = document.getElementById("swPanel"), now = document.getElementById("swNow");
      if (!openBtn) return;
      task.smartWhere = function () { return smartWhere(task, mp); };
      function show() { now.textContent = (isGKT(folder) ? "" : (isRikaWork(folder) ? "p." : "") + sec.code + " ") + smartLabel(mp, task.smartWhere()); }
      task.smartLand = function () {   // ジャンプのあと：その番号を覚えて、黄色く光らせる
        if (!hl[0]) { show(); return; }
        var w = { d: hl[0], s: hl[1] || 0 };
        task.smartHold = { w: w, y: window.scrollY };
        flash(w); show();
      };
      function flash(w) {
        var at = mp && placeOf(mp, w); if (!at) return;
        var p = task.pages.filter(function (x) { return x.num === at.page; })[0]; if (!p) return;
        var end = 1;
        (mp.marks || []).forEach(function (m) { if (m[0] === at.page && m[1] > at.y + 0.012 && m[1] < end) end = m[1]; });
        var e = document.createElement("div");
        var bs = (mp.btn || []).filter(function (x) { return x[0] === at.page; });
        var me = bs.filter(function (x) { return x[3] === w.d && x[4] === w.s; })[0];
        var side = me && bs.filter(function (x) { return x !== me && Math.abs(x[2] - me[2]) < 0.02 && Math.abs(x[1] - me[1]) > 0.2; })[0];
        if (side) { e.style.left = me[1] < side[1] ? "0" : "50%"; e.style.right = me[1] < side[1] ? "50%" : "0"; }   // 横にならぶ問題は、その半分だけ
        e.className = "sw-flash"; e.style.top = at.y * 100 + "%"; e.style.height = Math.min(end - at.y, 0.3) * 100 + "%";
        p.box.appendChild(e); setTimeout(function () { e.remove(); }, 1600);
      }
      // 問題番号の横の1問ごとのボタンは、見にくいのでなくした（先生の指示：2026-12-23）。上の［問題｜解説｜やさしい解説］で、いま見ている番号へ切りかわる
      // ほかの問題へ：いまの単元の番号 ＋ ほかの単元（押すと番号がひらく）
      function numsHTML(m) {
        var gs = navModel(m) || [];
        return gs.map(function (g) {
          return '<div class="nav-group"><button type="button" class="nav-d" data-d="' + g.d + '" data-s="0">' + esc(g.label) + '</button><div class="nav-items">' +
            g.items.map(function (it) { return '<button type="button" class="nav-s" data-d="' + g.d + '" data-s="' + it.s + '">' + esc(it.label) + "</button>"; }).join("") + "</div></div>";
        }).join("");
      }
      function build() {
        panel.innerHTML = us.map(function (u, i) {
          var s = smartSec(u), me = u === r.unit;
          return '<div class="sw-sec' + (me ? " is-me" : "") + '" data-i="' + i + '"><button type="button" class="sw-sec-btn" aria-expanded="' + me + '"><span class="topic-code">' + (isGKT(folder) && !s.no ? "全部" : s.code) +
            "</span><span>" + esc(s.title) + (me ? "（いま）" : "") + '</span><span class="nav-caret" aria-hidden="true">▾</span></button><div class="sw-nums">' + (me ? numsHTML(mp) : "") + "</div></div>";
        }).join("");
        // 小問のない大問は、▾（ひらく）ではなく ›（すぐ移る）にする
        if (isGKT(folder)) us.forEach(function (u, i) {
          loadDaimon((smartTopic(u, kind) || smartTopic(u, "a") || u.topics[0]).url).then(function (m) {
            var b = panel.querySelector('.sw-sec[data-i="' + i + '"]');
            if (b && !navModel(m)) { b.classList.add("is-one"); b.querySelector(".nav-caret").textContent = "›"; b.querySelector(".sw-sec-btn").removeAttribute("aria-expanded"); }
          });
        });
      }
      function setOpen(on) {
        if (on && !panel.innerHTML) build();
        panel.hidden = !on; openBtn.setAttribute("aria-expanded", String(on));
        if (!on) return;
        var w = task.smartWhere();
        panel.querySelectorAll(".is-now").forEach(function (b) { b.classList.remove("is-now"); });
        var me = panel.querySelector(".is-me");
        if (w && me) { var b = me.querySelector('[data-d="' + w.d + '"][data-s="' + w.s + '"]'); if (b) b.classList.add("is-now"); }
        if (me) panel.scrollTop = Math.max(0, me.offsetTop - 8);
      }
      openBtn.addEventListener("click", function () { setOpen(panel.hidden); });
      panel.addEventListener("click", function (e) {
        var box = e.target.closest(".sw-sec"); if (!box) return;
        var u = us[Number(box.getAttribute("data-i"))], t = smartTopic(u, kind) || smartTopic(u, "a") || u.topics[0];
        var n = e.target.closest("[data-d]");
        if (n) { setOpen(false); smartOpenAt(r, u, t, { d: Number(n.getAttribute("data-d")), s: Number(n.getAttribute("data-s")) }); return; }
        var sb = e.target.closest(".sw-sec-btn"); if (!sb) return;
        loadDaimon(t.url).then(function (m) {
          // 小問のない大問（GKTの大問1など）は、ひらく番号がないので、押したらすぐその問題へ（2026-12-24）
          if (!navModel(m)) { setOpen(false); smartGo(r, u, t, null, null); return; }
          var on = sb.getAttribute("aria-expanded") !== "true", nums = box.querySelector(".sw-nums");
          sb.setAttribute("aria-expanded", String(on));
          if (on && !nums.innerHTML) nums.innerHTML = numsHTML(m);
        });
      });
      document.querySelectorAll(".sw-step").forEach(function (b) {
        b.addEventListener("click", function () {
          var u = us[us.indexOf(r.unit) + Number(b.getAttribute("data-step"))];
          if (u) smartGo(r, u, smartTopic(u, kind) || smartTopic(u, "a") || u.topics[0], null, null);
        });
      });
      function outside(e) { if (!panel.hidden && !panel.contains(e.target) && !openBtn.contains(e.target)) setOpen(false); }
      function key(e) { if (e.key === "Escape") setOpen(false); }
      var raf = 0;
      function onScroll() { if (!raf) raf = requestAnimationFrame(function () { raf = 0; if (!task.cancelled) show(); }); }
      document.addEventListener("pointerdown", outside, true);
      document.addEventListener("keydown", key);
      window.addEventListener("scroll", onScroll, { passive: true });
      task.observers.push({ disconnect: function () {
        document.removeEventListener("pointerdown", outside, true); document.removeEventListener("keydown", key); window.removeEventListener("scroll", onScroll);
      } });
      show();
    });
  }

  // 定期試験対策の学校・学年フォルダの画面：「もどる」の横に「他の学校・学年」ボタン → 他の学校・学年のメニュー（2026-12-15 先生の指示）
  var swapBtn = document.getElementById("swapBtn");
  var swapMenu = document.getElementById("swapMenu");
  function teikiSchoolFolders() {
    return (FOLDERS[TEIKI] || []).filter(function (f) { return f.units.length || f.folders.length; });
  }
  function closeSwap() {
    swapMenu.hidden = true;
    swapBtn.setAttribute("aria-expanded", "false");
  }
  function setSwap(r) {
    closeSwap();
    var show = r.subject === TEIKI && r.folder && !r.unit && !r.folder.parent && teikiSchoolFolders().length > 1;
    swapBtn.hidden = !show;
    if (!show) { swapMenu.innerHTML = ""; return; }
    var groups = {}, order = [];
    teikiSchoolFolders().forEach(function (f) {
      var m = f.name.match(/^(中\d|小\d|高\d)\s*(.*)$/);
      var g = m ? m[1] : "その他";
      if (!groups[g]) { groups[g] = []; order.push(g); }
      groups[g].push({ f: f, label: m ? m[2] : f.name });
    });
    order.sort();
    var html = '<p class="swap-head">他の学校・学年をえらぶ</p>';
    order.forEach(function (g) {
      html += '<div class="swap-group"><span class="swap-grade">' + esc(g) + '</span><div class="swap-items">';
      groups[g].forEach(function (it) {
        var cur = it.f === r.folder;
        html += '<button type="button" class="swap-item' + (cur ? " is-current" : "") + '" data-path="' + esc(it.f.path) + '"' +
          (cur ? ' aria-current="page"' : "") + ">" + esc(it.label) + "</button>";
      });
      html += "</div></div>";
    });
    swapMenu.innerHTML = html;
    swapMenu.querySelectorAll(".swap-item").forEach(function (b) {
      b.addEventListener("click", function () {
        closeSwap();
        if (b.classList.contains("is-current")) return;
        var path = b.getAttribute("data-path");
        var f = teikiSchoolFolders().filter(function (x) { return x.path === path; })[0];
        if (!f) return;
        // 学校を切りかえても「もどる」は定期試験対策の一覧へ（履歴を積まずに入れかえる）
        history.replaceState({ app: true, depth: depthOf(TEIKI, null, null, f) }, "", urlFor(TEIKI, null, null, f));
        render(true);
      });
    });
  }
  swapBtn.addEventListener("click", function (ev) {
    ev.stopPropagation();
    var open = swapMenu.hidden;
    swapMenu.hidden = !open;
    swapBtn.setAttribute("aria-expanded", open ? "true" : "false");
    if (open) { var c = swapMenu.querySelector(".is-current") || swapMenu.querySelector(".swap-item"); if (c) c.focus(); }
  });
  document.addEventListener("click", function (ev) {
    if (!swapMenu.hidden && !swapMenu.contains(ev.target) && ev.target !== swapBtn) closeSwap();
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && !swapMenu.hidden) { closeSwap(); swapBtn.focus(); }
  });

  /* ---------------- 理科・数学・英語・国語・社会：タブで選ぶ（先生の指示：2026-12-21 単元を選びやすく） ----------------
       フォルダが2つ以上 → フォルダのタブ（英語［受験編｜定期試験］）、学年が2つ以上 → 学年のタブ、その下に単元。
       教材が1つだけの単元は、押すとすぐ教材が開く。単元が1つだけの教科（理科・社会）は教材をそのまま出す。
       理科は番号で学年と分野に分け（RIKA_PARTS）、「06 …（アプリ）」は「06 …」の横の［アプリ］ボタンにする。 */
  var PICK_SUBJECTS = ["理科", "数学", "英語", "国語", "社会"];
  var RIKA_PARTS = [[1, "中1", "生物"], [3, "中1", "化学"], [6, "中1", "物理"], [8, "中1", "地学"],
    [10, "中2", "生物"], [13, "中2", "化学"], [15, "中2", "物理"], [17, "中2", "地学（天気）"],
    [20, "中3", "生物"], [22, "中3", "化学"], [24, "中3", "物理"], [27, "中3", "地学（天体）"], [29, "中3", "自然・環境"], [31, "その他", ""]];
  var PICK_OTHER = "長文・熟語など";
  var pickTab = {};
  try { pickTab = JSON.parse(sessionStorage.getItem("gtore-pick-tab")) || {}; } catch (e) {}
  function savePickTab() { try { sessionStorage.setItem("gtore-pick-tab", JSON.stringify(pickTab)); } catch (e) {} }
  function pickUnits(s) { return (DATA[s] || []).concat(allUnitsIn(FOLDERS[s] || [])); }
  function isPick(s) {
    return PICK_SUBJECTS.indexOf(s) >= 0 && !!DATA && pickUnits(s).length > 0 &&
      (FOLDERS[s] || []).every(function (f) { return !f.folders.length; });
  }
  // 単元の画面をはさまずに教材を開く単元
  function pickDirect(s, u) { return u.topics.length === 1 || pickUnits(s).length === 1; }
  function pickGrade(u) { return gradeLabel(u.name) || PICK_OTHER; }
  function rikaPart(t) {
    var m = norm(t.title).match(/^(\d+)/), n = m ? Number(m[1]) : 99, hit = RIKA_PARTS[RIKA_PARTS.length - 1];
    if (m) RIKA_PARTS.forEach(function (x) { if (n >= x[0]) hit = x; });
    return { no: m ? m[1] : "", grade: hit[1], field: hit[2] };
  }
  function isAppTopic(t) { return /（アプリ）/.test(t.title); }
  // 理科：［{ t: 教材, app: 同じ番号のアプリ }］
  function rikaRows(u) {
    var rows = [];
    u.topics.forEach(function (t) {
      var no = rikaPart(t).no;
      var same = isAppTopic(t) && no && rows.filter(function (x) { return !x.app && !isAppTopic(x.t) && rikaPart(x.t).no === no; })[0];
      if (same) same.app = t; else rows.push({ t: t, app: null });
    });
    return rows;
  }
  function pickCount(s) {
    var us = pickUnits(s);
    return us.length > 1 ? us.length : s === "理科" ? rikaRows(us[0]).length : us[0].topics.length;
  }
  // 開いている単元・教材に合わせてタブを覚える（「もどる」で同じタブにもどる）
  function notePickRoute(r) {
    if (!isPick(r.subject) || (!r.unit && !r.folder)) return;
    var st = pickTab[r.subject] = pickTab[r.subject] || {};
    if (r.folder) st.folder = r.folder.name;
    if (r.topic && r.subject === "理科") st.grade = rikaPart(r.topic).grade;
    else if (r.unit) st.grade = pickGrade(r.unit);
    savePickTab();
  }
  function renderPick(r, notice) {
    var s = r.subject, st = pickTab[s] = pickTab[s] || {};
    var html = notice + '<h1 class="screen-title">' + esc(s) + "：単元をえらぼう</h1>";
    // 1段目：フォルダ（フォルダに入っていない単元があれば「そのほか」）
    var groups = (FOLDERS[s] || []).filter(function (f) { return f.units.length; }).map(function (f) { return { name: f.name, units: f.units }; });
    if (DATA[s].length) groups.push({ name: groups.length ? "そのほか" : "", units: DATA[s] });
    var g = groups.filter(function (x) { return x.name === st.folder; })[0] || groups[0];
    if (groups.length > 1) html += teikiTabsHTML("teiki-grades pick-folders", "教材の種類", groups.map(function (x) { return x.name; }), g.name);
    else if (g.name) html += '<p class="screen-sub">' + esc(g.name) + "</p>";
    var one = g.units.length === 1 ? g.units[0] : null;
    var rows = one ? (s === "理科" ? rikaRows(one) : one.topics.map(function (t) { return { t: t, app: null }; }))
      : g.units.map(function (u, i) { return { u: u, i: i }; });
    // 2段目：学年
    var gradeOf = function (x) { return x.u ? pickGrade(x.u) : s === "理科" ? rikaPart(x.t).grade : pickGrade(one); };
    var grades = [];
    rows.forEach(function (x) { if (grades.indexOf(gradeOf(x)) < 0) grades.push(gradeOf(x)); });
    grades.sort(function (a, b) { return (a === PICK_OTHER || a === "その他") - (b === PICK_OTHER || b === "その他") || (a < b ? -1 : a > b ? 1 : 0); });
    var grade = grades.indexOf(st.grade) >= 0 ? st.grade : grades[0];
    if (grades.length > 1) html += teikiTabsHTML((groups.length > 1 ? "teiki-kinds" : "teiki-grades") + " pick-grades", "学年", grades, grade);
    else if (one && s !== "理科") html += '<h2 class="grade-label">' + esc(one.name) + "</h2>";
    rows = rows.filter(function (x) { return gradeOf(x) === grade; });
    // 見出し：理科は分野、数学は「単元」と「計算・テスト」
    var headOf = function (x) {
      if (x.t) return s === "理科" ? rikaPart(x.t).field : "";
      return s === "数学" && /分数の計算|北辰/.test(x.u.name) ? "計算トレーニング・テスト" : "";
    };
    var nameOf = function (x) { return x.u.name.replace(/^(?:小|中|高)\s*[0-9]\s*/, "") || x.u.name; };
    var two = rows.length && rows.every(function (x) { return x.u && nameOf(x).length <= 14; });   // 短い名前なら2列
    var prev = null;
    rows.forEach(function (x, i) {
      var h = headOf(x);
      if (h !== prev) { html += (prev === null ? "" : "</ul>") + (h ? '<h3 class="teiki-chap">' + esc(h) + "</h3>" : "") + '<ul class="pick-list' + (two ? " is-two" : "") + '">'; prev = h; }
      var ts = x.u ? x.u.topics : [x.t], ready = ts.filter(function (t) { return !!resolveMaterial(t.url); }).length;
      var sp = x.u ? { code: "", text: nameOf(x) } : splitTopic(x.t.title);
      var note = ts.length > 1 ? "教材 " + ts.length + "つ" + (ready && ready < ts.length ? "（準備中 " + (ts.length - ready) + "）" : "") : "";
      html += '<li><button type="button" class="item-btn' + (ready ? "" : " is-soon") + '" data-i="' + i + '"' + (ready ? "" : ' aria-disabled="true"') + '><span class="item-main">' +
        (sp.code ? '<span class="topic-code">' + esc(sp.code) + "</span>" : "") + '<span class="item-title">' + esc(sp.text) + "</span>" +
        (note ? '<span class="item-note">' + esc(note) + "</span>" : "") + '</span><span class="item-right">' +
        (ready ? '<span class="chev" aria-hidden="true">›</span>' : '<span class="chip">準備中</span>') + "</span></button>" +
        (x.app && resolveMaterial(x.app.url) ? '<button type="button" class="pick-app" data-i="' + i + '" aria-label="' + esc(x.app.title) + '">アプリ</button>' : "") + "</li>";
    });
    view.innerHTML = html + "</ul>";
    bindTeikiTabs("pick-folders", function (n) { st.folder = n; savePickTab(); renderPick(r, ""); });
    bindTeikiTabs("pick-grades", function (n) { st.grade = n; savePickTab(); renderPick(r, ""); });
    view.querySelectorAll(".pick-list .item-btn").forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.classList.contains("is-soon")) return;
        var x = rows[Number(b.getAttribute("data-i"))];
        if (x.t) go(s, one, x.t);
        else go(s, x.u, pickDirect(s, x.u) ? x.u.topics[0] : null);
      });
    });
    view.querySelectorAll(".pick-app").forEach(function (b) {
      b.addEventListener("click", function () { go(s, one, rows[Number(b.getAttribute("data-i"))].app); });
    });
  }

  function renderUnits(r, notice) {
    if (r.subject === TEIKI && !r.folder && teikiSchoolFolders().length) { renderTeikiSchools(r, notice); return; }
    if (r.subject === TEIKI && isSmartFolder(r.folder)) { renderSmart(r, notice); return; }
    if (r.subject === TEIKI && r.folder && r.folder.folders.every(isSmartFolder)) { renderTeiki(r, notice); return; }
    if (isPick(r.subject)) { renderPick(r, notice); return; }
    var solo = !r.folder && soloUnit(r.subject);
    if (solo) { renderTopics({ subject: r.subject, unit: solo }, notice, r.subject + "：単元をえらぼう"); return; }
    var units = r.folder ? r.folder.units : DATA[r.subject];
    var folders = r.folder ? r.folder.folders : (FOLDERS[r.subject] || []);
    var html = notice + '<h1 class="screen-title">' + esc(r.folder ? (r.folder.parent ? folderLabel(r.folder) : r.subject + "　" + r.folder.name) : r.subject) +
      (quickGrid(r, folders) ? "：年度と教科をえらぼう" : folders.length && !units.length ? "：フォルダをえらぼう" : "：単元をえらぼう") + "</h1>";
    var folderItem = function (f, fi) {
      var n = f.units.length, sub = f.folders.length;
      var note = sub ? sub + "フォルダ" + (n ? "・教材 " + n + "セット" : "") : (n ? "教材 " + n + "セット" : "これから入ります");
      if (onlyUnit(f)) note = (isTop(f) ? "裏技 " : "教材 ") + f.units[0].topics.length + (isTop(f) ? "こ" : "つ");
      return '<li><button type="button" class="item-btn folder-btn' + (n || sub ? "" : " is-soon") + '" data-f="' + fi + '">' +
        '<span class="item-main"><span class="item-title"><span class="folder-icon" aria-hidden="true">📁</span>' + esc(f.name) + "</span>" +
        '<span class="item-note">' + note + "</span></span>" +
        '<span class="item-right">' + (n || sub ? '<span class="chev" aria-hidden="true">›</span>' : '<span class="chip">準備中</span>') + "</span>" +
        "</button></li>";
    };
    // 「裏技集」（公立：数学＋理科）・「数学の裏技」（私立）は、年度と教科の表よりも上（画面のいちばん上）に出す（先生の指示：2026-12-25）
    var isTop = function (f) { return isNyushi && /(の裏技|^裏技集)$/.test(f.name); };
    var isNyushi = r.subject === "公立入試対策" || r.subject === "私立入試対策";
    if (folders.some(isTop)) {
      html += '<ul class="list folder-list" style="margin-bottom:18px">';
      folders.forEach(function (f, fi) { if (isTop(f)) html += folderItem(f, fi); });
      html += "</ul>";
    }
    // 古文チェッカーの入口（表の上。公立は 2023〜2021 もここから。先生の指示：2026-12-25）
    html += kobunTop(r);
    var grid = quickGridHTML(r, folders);
    // 表がある画面（公立入試対策・私立入試対策の各高校）には、表の下のフォルダ一覧を出さない（先生の指示：2026-12-25）
    if (grid) html += grid;
    else if (folders.length) {
      html += '<ul class="list folder-list">';
      folders.forEach(function (f, fi) { if (!isTop(f)) html += folderItem(f, fi); });
      html += "</ul>";
    }
    if (!units.length) {
      if (!folders.length) html += '<p class="empty">' + (r.folder ? "このフォルダの教材は準備中です。" : "この教科の教材は準備中です。") + "</p>";
      view.innerHTML = html;
      bindFolders();
      bindQuickGrid(r);
      return;
    }
    // 学年ごとにまとめる
    var groups = [];
    units.forEach(function (u, idx) {
      var g = gradeLabel(u.name) || "その他";
      var last = groups[groups.length - 1];
      if (!last || last.label !== g) groups.push(last = { label: g, units: [] });
      last.units.push({ u: u, idx: idx });
    });
    groups.forEach(function (g) {
      html += '<section class="grade-group"><h2 class="grade-label">' + esc(g.label) + '</h2><ul class="list">';
      g.units.forEach(function (x) {
        var u = x.u;
        var ready = u.topics.filter(function (t) { return !!resolveMaterial(t.url); }).length;
        var shown = u.name.replace(/^(?:小|中|高)\s*[0-9]\s*/, "") || u.name;
        var note = "教材 " + u.topics.length + "つ" + (ready && ready < u.topics.length ? "（準備中 " + (u.topics.length - ready) + "）" : "");
        html += '<li><button type="button" class="item-btn" data-i="' + x.idx + '">' +
          '<span class="item-main"><span class="item-title">' + esc(shown) + '</span><span class="item-note">' + esc(note) + "</span></span>" +
          '<span class="item-right">' + (ready ? '<span class="chev" aria-hidden="true">›</span>' : '<span class="chip">準備中</span>') + "</span>" +
          "</button></li>";
      });
      html += "</ul></section>";
    });
    view.innerHTML = html;
    view.querySelectorAll(".item-btn[data-i]").forEach(function (b) {
      b.addEventListener("click", function () { go(r.subject, units[Number(b.getAttribute("data-i"))]); });
    });
    bindFolders();
    bindQuickGrid(r);

    function bindFolders() {
      view.querySelectorAll(".folder-btn").forEach(function (b) {
        b.addEventListener("click", function () {
          var f = folders[Number(b.getAttribute("data-f"))];
          if (!f.units.length && !f.folders.length) return;
          go(r.subject, null, null, f);
        });
      });
    }
  }

  /* ---------------- 入試対策：年度×教科の一覧表（先生の指示：2026-12-06） ---------------- */
  // 公立入試対策のトップ、私立入試対策の学校フォルダのトップに、
  //   行＝年度、列＝教科 の表を出す。マスを押すと「問題」がすぐ開く（問題がなければ解説）。
  //   解説へは教材画面の［問題｜解説］ボタンで切りかえる。
  // 対象のフォルダの形：年度（2026入試・2026年度 など）/ 過去問 または くわしい解説 / 教科
  var GRID_KAKO = ["過去問", "くわしい解説"];
  var GRID_KYOKA = ["国語", "数学", "英語", "理科", "社会"];
  var gridTargets = [];
  // 英語 タブレット演習（drill/eigo.html）がある年度
  var DRILL_EIGO = { "2026": "drill/eigo.html?y=2026", "2025": "drill/eigo.html?y=2025", "2024": "drill/eigo.html?y=2024", "2023": "drill/eigo.html?y=2023" };
  // 理科・社会 タブレット演習（drill/rika.html・shakai.html。過去問1問ずつ＋覚えるチェッカー）がある年度（先生の指示：2026-12-25。2021〜2023 もGトレに置く）
  var DRILL_KS = { "理科": "drill/rika.html", "社会": "drill/shakai.html" };
  var DRILL_KS_YEARS = ["2026", "2025", "2024", "2023", "2022", "2021"];
  // 古文チェッカー（先生の指示：2026-12-25。1文ずつ現代語訳・かなづかい・主語・文法・過去問を1問ずつ）。drill/kobun.html
  //   公立＝2026〜2021（2023〜2021 は表に行がないので、表の上のボタンから開く）。私立＝高校のフォルダ名 → 年度 → [セット, ボタンの字]
  var KOBUN_KORITSU = { "2026": "k2026", "2025": "k2025", "2024": "k2024", "2023": "k2023", "2022": "k2022", "2021": "k2021" };
  var KOBUN_SHIRITSU = {
    "正智深谷高校": { g: "seichi", sets: { "2026": [["s2026_1", "第1回"], ["s2026_2", "第2回"]], "2025": [["s2025_1", "第1回"], ["s2025_2", "第2回"]], "2024": [["s2024_1", "第1回"], ["s2024_2", "第2回"]], "2023": [["s2023_1", "第1回"], ["s2023_2", "第2回"]] } },
    "東京農業大学第三高校": { g: "nousan", sets: { "2026": [["n2026_1", "第1回"], ["n2026_2", "第2回"]], "2025": [["n2025_1", "第1回"], ["n2025_2", "第2回"]], "2024": [["n2024_1", "第1回"], ["n2024_2", "第2回"]], "2023": [["n2023_1", "第1回"]] } },
    "東京成徳深谷高校": { g: "seitoku", sets: { "2026": [["t2026", ""]], "2025": [["t2025", ""]], "2024": [["t2024", ""]], "2023": [["t2023", ""]], "2022": [["t2022", ""]] } }
  };
  function kobunTop(r) {
    var url = "", sub = "";
    if (r.subject === "公立入試対策" && !r.folder) { url = "drill/kobun.html?g=koritsu"; sub = "公立入試 2026〜2021（国語 大問4）"; }
    else if (r.subject === "私立入試対策" && r.folder && !r.folder.parent && KOBUN_SHIRITSU[r.folder.name]) { url = "drill/kobun.html?g=" + KOBUN_SHIRITSU[r.folder.name].g; sub = r.folder.name + "の古文（全年度）"; }
    if (!url) return "";
    return '<a class="kobun-top" href="' + url + '"><span class="kobun-ic" aria-hidden="true">📜</span><span class="kobun-main"><span class="kobun-t">古文チェッカー</span>' +
      '<span class="kobun-s">' + esc(sub) + "｜1文ずつ現代語訳・かなづかい・主語・文法・過去問を1問ずつ</span></span><span class=\"chev\" aria-hidden=\"true\">›</span></a>";
  }
  function quickGrid(r, folders) {
    if (r.subject === "公立入試対策") { if (r.folder) return null; }
    else if (r.subject === "私立入試対策") { if (!r.folder || r.folder.parent) return null; }
    else return null;
    var rows = [], cols = {};
    folders.forEach(function (yf) {
      var y = String(yf.name).match(/(20\d\d)/);
      if (!y) return;
      var row = { year: y[1], label: yf.name, cells: {} };
      yf.folders.forEach(function (kf) {
        if (GRID_KAKO.indexOf(norm(kf.name)) < 0) return;
        kf.folders.forEach(function (sf) {
          var k = norm(sf.name);
          if (GRID_KYOKA.indexOf(k) < 0) return;
          var links = [];
          sf.units.forEach(function (u) {
            var q = null, a = null;
            u.topics.forEach(function (t) {
              if (!t.url || !resolveMaterial(t.url)) return;
              var kind = qaKind(t.title);
              if (!kind) return;
              if (kind.kind === "q" && !q) q = t;
              if (kind.kind === "a" && !a) a = t;
            });
            var t = q || a;
            if (t) links.push({ unit: u, topic: t, isQ: !!q });
          });
          if (!links.length) return;
          var rank = function (x) { return /学力検査/.test(x.unit.name) ? 0 : /学校選択/.test(x.unit.name) ? 1 : 2; };
          links.sort(function (a, b) { return rank(a) - rank(b); });
          links.forEach(function (x) {
            var n = x.unit.name, m;
            if (links.length === 1) x.label = x.isQ ? "問題" : "解説";
            else if (/学校選択/.test(n)) x.label = "選択";
            else if (/学力検査/.test(n)) x.label = "学力";
            else if ((m = n.match(/第\s*([0-9０-９]+)\s*回/))) x.label = "第" + m[1] + "回";
            else x.label = n;
          });
          row.cells[k] = (row.cells[k] || []).concat(links);
          cols[k] = true;
        });
      });
      // 類題プリント（大問別）の教科フォルダも同じ表に出す（先生の指示：2026-12-08）
      yf.folders.forEach(function (rf) {
        if (!/類題|解き直し|マスター/.test(rf.name)) return;
        rf.folders.forEach(function (sf) {
          var k = norm(sf.name);
          if (GRID_KYOKA.indexOf(k) < 0) return;
          if (!allUnitsIn([sf]).some(function (u) { return u.topics.some(function (t) { return t.url && resolveMaterial(t.url); }); })) return;
          row.cells[k] = (row.cells[k] || []).concat([{ folder: sf, label: "類題", isRui: true }]);
          cols[k] = true;
        });
      });
      // 英語のタブレット演習・覚えるチェッカー（先生の指示：2026-12-16 やる気が出ない生徒向け）
      if (r.subject === "公立入試対策" && DRILL_EIGO[row.year] && row.cells["英語"]) {
        row.cells["英語"] = row.cells["英語"].concat([{ url: DRILL_EIGO[row.year], label: "演習", isDrill: true }]);
      }
      // 国語のマスに「📱古文」（古文チェッカー。先生の指示：2026-12-25）
      if (row.cells["国語"]) {
        if (r.subject === "公立入試対策" && KOBUN_KORITSU[row.year]) {
          row.cells["国語"] = row.cells["国語"].concat([{ url: "drill/kobun.html?g=koritsu&set=" + KOBUN_KORITSU[row.year], label: "古文", isDrill: true, isKobun: true }]);
        } else if (r.subject === "私立入試対策" && r.folder && KOBUN_SHIRITSU[r.folder.name]) {
          var ks = KOBUN_SHIRITSU[r.folder.name];
          (ks.sets[row.year] || []).forEach(function (st) {
            row.cells["国語"] = row.cells["国語"].concat([{ url: "drill/kobun.html?g=" + ks.g + "&set=" + st[0], label: "古文" + (st[1] ? st[1].replace("第", "").replace("回", "") : ""), isDrill: true, isKobun: true, kai: st[1] }]);
          });
        }
      }
      // 英語の「1問ずつ学習」（タブレット用・暗記チェッカー）も表から開けるように（先生の指示：2026-12-17）
      if (r.subject === "私立入試対策" && row.cells["英語"]) {
        var add = [];
        row.cells["英語"].forEach(function (x) {
          if (x.isRui || x.isDrill || !x.unit) return;
          var pr = qaPair({ subject: r.subject, unit: x.unit, topic: x.topic });
          if (!pr || !pr.t || add.some(function (y) { return y.topic === pr.t; })) return;
          add.push({ unit: pr.tUnit, topic: pr.t, label: /^第/.test(x.label) ? x.label : "1問ずつ", isStudy: true });
        });
        if (add.length) row.cells["英語"] = row.cells["英語"].concat(add);
      }
      // 長文の「読み方マップ」も表から開けるように（先生の指示：2026-12-29）
      Object.keys(row.cells).forEach(function (k) {
        var addY = [];
        row.cells[k].forEach(function (x) {
          if (x.isRui || x.isDrill || x.isStudy || !x.unit) return;
          var us = [x.unit], pq = x.topic && qaPair({ subject: r.subject, unit: x.unit, topic: x.topic });
          if (pq && pq.qUnit && pq.qUnit !== x.unit) us.push(pq.qUnit);   // 正智深谷：表は「くわしい解説」の単元、読み方マップは「問題」の単元にある
          us.forEach(function (u) {
            u.topics.filter(isYomi).forEach(function (t) {
              var kai = (String(x.label).match(/^第([0-9０-９]+)回$/) || [])[1];   // 私立：第1回・第2回 →「読み方1」「読み方2」（古文チェッカーと同じ形）
              if (resolveMaterial(t.url)) addY.push({ unit: u, topic: t, label: /学校選択/.test(x.unit.name) ? "読み方(選択)" : "読み方" + (kai || ""), isYomi: true });
            });
          });
        });
        if (addY.length) row.cells[k] = row.cells[k].concat(addY);
      });
      if (Object.keys(row.cells).length) rows.push(row);
    });
    // 理科・社会のタブレット演習（年度のフォルダがない 2021・2022 は、行を足す）
    if (r.subject === "公立入試対策") {
      DRILL_KS_YEARS.forEach(function (y) {
        var row = rows.filter(function (x) { return x.year === y; })[0];
        if (!row) { row = { year: y, label: y + "入試", cells: {} }; rows.push(row); }
        Object.keys(DRILL_KS).forEach(function (k) {
          row.cells[k] = (row.cells[k] || []).concat([{ url: DRILL_KS[k] + "?y=" + y, label: "演習", isDrill: true, kyoka: k }]);
          cols[k] = true;
        });
      });
    }
    // 古文チェッカー：年度のフォルダがない 2022・2021 の行にも、国語のマスに「📱古文」を出す
    if (r.subject === "公立入試対策") {
      Object.keys(KOBUN_KORITSU).forEach(function (y) {
        var row = rows.filter(function (x) { return x.year === y; })[0];
        if (!row) { row = { year: y, label: y + "入試", cells: {} }; rows.push(row); }
        if ((row.cells["国語"] || []).some(function (x) { return x.isKobun; })) return;
        row.cells["国語"] = (row.cells["国語"] || []).concat([{ url: "drill/kobun.html?g=koritsu&set=" + KOBUN_KORITSU[y], label: "古文", isDrill: true, isKobun: true }]);
        cols["国語"] = true;
      });
    }
    if (!rows.length) return null;
    var nQ = 0, nA = 0;
    var nR = 0;
    var nS = 0, nK = 0, nY = 0;
    rows.forEach(function (row) { Object.keys(row.cells).forEach(function (k) { row.cells[k].forEach(function (x) { if (x.isStudy) nS++; if (x.isKobun) nK++; if (x.isYomi) nY++; if (x.isDrill || x.isStudy || x.isYomi) return; if (x.isRui) nR++; else if (x.isQ) nQ++; else nA++; }); }); });
    rows.sort(function (a, b) { return b.year - a.year; });
    return { rows: rows, cols: GRID_KYOKA.filter(function (k) { return cols[k]; }), nQ: nQ, nA: nA, nR: nR, nS: nS, nK: nK, nY: nY };
  }
  function quickGridHTML(r, folders) {
    var g = quickGrid(r, folders);
    gridTargets = [];
    if (!g) return "";
    var html = '<section class="quick-grid" aria-label="年度と教科からすぐ開く">' +
      '<h2 class="quick-title">年度と教科からすぐ開く</h2>' +
      '<p class="quick-note">' + (g.nA === 0 ? "マスを押すと問題が開きます。解説は、開いたあと上の［問題｜解説］で切りかえ。"
        : g.nQ === 0 ? "マスを押すと、くわしい解説が開きます。"
        : "マスを押すと問題が開きます（問題がないものは解説）。解説は、開いたあと上の［問題｜解説］で切りかえ。") +
        (g.nR ? "「類題」は大問別の類題プリントの一覧が開きます。" : "") +
        (r.subject === "公立入試対策" && Object.keys(DRILL_EIGO).length ? "英語・理科・社会の「演習」は、タブレットで過去問を1問ずつ解く練習と、覚えるチェッカーです。" : "") +
        (g.nS ? "英語の「📱」は、タブレットで1問ずつ解く練習と暗記チェッカーです。" : "") +
        (g.nK ? "国語の「📱古文」は、古文チェッカー（1文ずつ現代語訳・かなづかい・主語・文法・過去問）です。" : "") +
        (g.nY ? "英語・国語の「⏱読み方」は、長文を時間内に読むための読み方マップ（設問が先・読む所に色）です。" : "") + "</p>" +
      '<table class="quick-table"><thead><tr><th scope="col">年度</th>';
    g.cols.forEach(function (k) { html += '<th scope="col">' + esc(k) + "</th>"; });
    html += "</tr></thead><tbody>";
    g.rows.forEach(function (row) {
      html += '<tr><th scope="row">' + esc(row.year) + "</th>";
      g.cols.forEach(function (k) {
        var links = row.cells[k] || [];
        html += "<td>";
        if (!links.length) html += '<span class="quick-none">－</span>';
        links.forEach(function (x) {
          gridTargets.push(x);
          if (x.isKobun) {
            html += '<button type="button" class="quick-btn drill kobun" data-g="' + (gridTargets.length - 1) + '" aria-label="' + esc(row.year + " 国語 " + (x.kai || "") + " 古文チェッカー") + '"><span aria-hidden="true">📱</span>' + esc(x.label) + "</button>";
            return;
          }
          if (x.isDrill) {
            html += '<button type="button" class="quick-btn drill" data-g="' + (gridTargets.length - 1) + '" aria-label="' + esc(row.year + " " + (x.kyoka || "英語") + " タブレット演習・覚えるチェッカー") + '"><span aria-hidden="true">📱</span>演習</button>';
            return;
          }
          if (x.isYomi) {
            html += '<button type="button" class="quick-btn yomi" data-g="' + (gridTargets.length - 1) + '" aria-label="' + esc(row.year + " " + k + " " + x.unit.name + " 長文の読み方マップ") + '"><span aria-hidden="true">⏱</span>' + esc(x.label) + "</button>";
            return;
          }
          if (x.isStudy) {
            html += '<button type="button" class="quick-btn drill" data-g="' + (gridTargets.length - 1) + '" aria-label="' + esc(row.year + " 英語 " + x.unit.name + " 1問ずつ学習・暗記チェッカー") + '"><span aria-hidden="true">📱</span>' + esc(x.label === "1問ずつ" ? "1問ずつ" : x.label) + "</button>";
            return;
          }
          html += '<button type="button" class="quick-btn' + (x.isRui ? " rui" : "") + '" data-g="' + (gridTargets.length - 1) + '" aria-label="' +
            esc(row.year + " " + k + " " + (x.isRui ? folderLabel(x.folder) : x.unit.name + " " + x.topic.title)) + '">' + esc(x.label) + "</button>";
        });
        html += "</td>";
      });
      html += "</tr>";
    });
    html += "</tbody></table></section>";
    return html;
  }
  function bindQuickGrid(r) {
    view.querySelectorAll(".quick-btn[data-g]").forEach(function (b) {
      b.addEventListener("click", function () {
        var x = gridTargets[Number(b.getAttribute("data-g"))];
        if (!x) return;
        if (x.isDrill) { location.href = x.url; return; }
        if (x.isRui) {
          history.pushState({ app: true, depth: depthOf(r.subject, null, null, x.folder), fromParent: true }, "", urlFor(r.subject, null, null, x.folder));
          render(true);
          return;
        }
        // 表から開いたときも「もどる」で表にもどれるように
        history.pushState({ app: true, depth: depthOf(r.subject, x.unit, x.topic), fromParent: true }, "", urlFor(r.subject, x.unit, x.topic));
        render(true);
      });
    });
  }

  // 「数学の裏技」：その教材に入っている過去問の年度・回・大問（materials.json の「出題」。先生の指示：2026-12-25）
  function shutsudaiHTML(t) {
    if (!t.from || !t.from.length) return "";
    return '<span class="from-years">' + t.from.map(function (y) {
      return '<span class="from-row"><b>' + esc(y[0]) + "</b><span>" + y[1].map(function (x) { return "<i>" + esc(x) + "</i>"; }).join("") + "</span></span>";
    }).join("") + "</span>";
  }

  // 裏技は、やり方・覚え方のむずかしさで3つに分けて出す（materials.json の「むずかしさ」。先生の指示：2026-12-28）
  var URA_LEVELS = { "超簡単": [1, "1つ覚えれば、すぐ使える"], "普通": [2, "公式や決まりを覚えて、数を入れる"], "難しい": [3, "手順が多い。図や割合も使う"] };
  function levelHeadHTML(level, n) {
    var L = URA_LEVELS[level] || [2, ""];
    return '<h3 class="ura-level lv' + L[0] + '"><b>' + esc(level) + "</b><span>" + esc(L[1]) + "</span><small>" + n + "こ</small></h3>";
  }

  function renderTopics(r, notice, title) {
    var isUra = r.unit.name === "過去問で使える裏技" && !!r.folder;
    var html = notice + '<h1 class="screen-title">' + esc(title || (isUra ? r.folder.name : r.unit.name)) + '</h1><p class="screen-sub">開きたい' + (title ? "単元" : isUra ? "裏技" : "教材") + 'をえらぼう</p><ul class="list">', head = "", level = "";
    r.unit.topics.forEach(function (t, i) {
      // materials.json の「見出し」が変わる所で、見出しをはさむ（裏技集：数学の裏技／理科の裏技。2026-12-25）
      if (t.head && t.head !== head) { html += "</ul>" + '<h2 class="topic-head">' + esc(t.head) + '</h2><ul class="list">'; head = t.head; level = ""; }
      if (t.level && t.level !== level) {
        level = t.level;
        html += "</ul>" + levelHeadHTML(level, r.unit.topics.filter(function (x) { return x.level === level && x.head === t.head; }).length) + '<ul class="list">';
      }
      var sp = splitTopic(t.title);
      var ok = !!resolveMaterial(t.url);
      html += '<li><button type="button" class="item-btn topic' + (ok ? "" : " is-soon") + '" data-i="' + i + '"' + (ok ? "" : ' aria-disabled="true"') + ">" +
        '<span class="item-main">' + (sp.code ? '<span class="topic-code">' + esc(sp.code) + "</span>" : "") +
        '<span class="item-title">' + esc(sp.text) + "</span>" + shutsudaiHTML(t) + "</span>" +
        '<span class="item-right">' + (ok ? '<span class="open-pill">開く<span aria-hidden="true">›</span></span>' : '<span class="chip">準備中</span>') + "</span>" +
        "</button></li>";
    });
    html += "</ul>";
    html = html.replace(/<ul class="list"><\/ul>/g, "");
    view.innerHTML = html;
    view.querySelectorAll(".item-btn").forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.classList.contains("is-soon")) return;
        go(r.subject, r.unit, r.unit.topics[Number(b.getAttribute("data-i"))]);
      });
    });
  }

  /* ---------------- PDFを表示 ---------------- */
  // タブレットで上の帯が幅を取らないように、教材画面では「もどる」とタイトルを道具の行（書く・印刷の行）に入れる（2026-12-08）
  var BACK_ICON = '<span aria-hidden="true" class="vb-arrow">‹</span>';
  function viewerHeadHTML(r, label, withPage) {
    var f = r.unit && r.unit.folder;
    var top = r.unit && r.unit === soloUnit(r.subject) ? r.subject : (f ? f.name + "｜" : "") + (r.unit ? r.unit.name : "");
    return '<button type="button" class="tool-btn vback-btn" id="vBackBtn" aria-label="もどる">' + BACK_ICON + "<span>もどる</span></button>" +
      '<span class="viewer-title"><span class="vt-top">' + esc(top) + '</span><span class="vt-sub"><span class="vt-name">' + label + "</span>" +
      (withPage ? '<span class="vt-pg" id="pgInfo"></span>' : "") + "</span></span>";
  }
  function bindViewerHead() {
    var b = document.getElementById("vBackBtn");
    if (b) b.addEventListener("click", goUp);
  }

  function renderViewer(r) {
    var m = resolveMaterial(r.topic.url);
    var sp = splitTopic(r.topic.title);
    var label = esc(sp.code ? sp.code + " " + sp.text : sp.text);

    if (!m) {
      view.innerHTML = '<div class="viewer-msg"><p>この教材は<strong>準備中</strong>です。</p><p>' + label + "</p></div>";
      return;
    }
    if (m.type === "link") {
      view.innerHTML = '<div class="viewer-msg"><p>' + label + '</p><a class="big-link" href="' + esc(m.open) +
        '" target="_blank" rel="noopener">教材を開く</a></div>';
      return;
    }
    if (m.type === "drive") {
      view.innerHTML =
        '<div class="viewer-tools">' + viewerHeadHTML(r, label, false) +
        '<a class="tool-btn text" href="' + esc(m.open) + '" target="_blank" rel="noopener">ドライブで開く</a></div>' +
        '<div class="drive-wrap"><iframe class="drive-frame" src="' + esc(m.embed) + '" title="' + label +
        '" allow="autoplay; fullscreen" loading="eager"></iframe></div>';
      bindViewerHead();
      sizeDriveFrame();
      return;
    }
    if (m.type === "page") {
      // 音声つきの教材（リスニング台本など）。入試の英語は［問題｜解説｜リスニング］で切りかえ（2026-12-08）
      var pk = pagePrintKind(m);
      view.innerHTML =
        '<div class="viewer-tools">' + viewerHeadHTML(r, label, false) +
        (pk ? '<button type="button" class="tool-btn print-btn" id="printBtn" aria-label="印刷">' + PRINT_ICON_SVG + "<span>印刷</span></button>" : "") +
        qaSwitchHTML(r) + "</div>" +
        '<div class="drive-wrap"><iframe class="drive-frame" src="' + esc(m.src) + '" title="' + label +
        '" allow="autoplay" loading="eager"></iframe></div>';
      bindViewerHead();
      bindQaSwitch(r);
      sizeDriveFrame();
      if (pk) document.getElementById("printBtn").addEventListener("click", function () {
        if (pk === "eiken") openEikenPrint(m, r); else openPagePrint(m.src);
      });
      return;
    }
    // 章（見出し）ごとに「まとめて見る」（&matome=1）
    var bd = matomeOf(r);
    if (bd) { renderMatome(r, bd); return; }
    // (a) materials フォルダのPDF → アプリの中でページを表示
    view.innerHTML =
      '<div class="viewer-tools">' +
      viewerHeadHTML(r, label, true) +
      '<button type="button" class="tool-btn" id="zoomOut" aria-label="小さくする">－</button>' +
      '<button type="button" class="tool-btn" id="zoomIn" aria-label="大きくする">＋</button>' +
      '<button type="button" class="tool-btn ink-btn" id="inkBtn" aria-pressed="false" aria-label="ペンで書きこむ">' + PEN_ICON_SVG + "<span>書く</span></button>" +
      '<button type="button" class="tool-btn print-btn" id="printBtn" aria-label="印刷" disabled>' + PRINT_ICON_SVG + "<span>印刷</span></button>" +
      inkBarHTML() +
      qaSwitchHTML(r) +
      (isSmart(r) ? smartNavHTML(r) : navJumpHTML(r)) +
      '<div class="set-row" id="setRow">' +
      '<div class="set-tabs" id="setTabs" role="tablist" aria-label="教材の種類" hidden></div>' +
      '<a class="dl-btn" id="dlBtn" href="' + esc(m.src) + '" download="' + esc(dlName(r.topic.title, "")) + '">' +
      DL_ICON_SVG + "<span>ダウンロード</span></a></div>" +
      '<div class="set-row sq-row" id="sqRow" hidden></div>' +
      unitJumpHTML(r) +
      "</div>" +
      '<div class="pdf-pages" id="pdfPages"></div>';
    document.getElementById("printBtn").addEventListener("click", function () { openPrintSheet(); });
    bindViewerHead();
    bindInkBar();
    bindQaSwitch(r);
    bindUnitJump(r);

    var topic = r.topic;
    loadSets(m).then(function (sets) {
      if (routeFromURL().topic !== topic) return;   // もう別の画面に移っている
      var want = new URLSearchParams(location.search).get("set");
      if (sets) {
        var tabs = document.getElementById("setTabs");
        tabs.innerHTML = sets.filter(function (x) { return !x.of; }).map(function (x) {
          return '<button type="button" role="tab" data-set="' + esc(x.key) + '" title="' + esc(x.desc) + '">' + esc(x.name) + "</button>";
        }).join("");
        tabs.hidden = false;
        tabs.addEventListener("click", function (e) {
          var b = e.target.closest("[data-set]");
          if (b) choose(b.getAttribute("data-set"), true);
        });
      }
      // A問題・B問題に分けていない教材は、この行を出さない（ダウンロードは理科の分けた教材だけ）
      if (!sets) document.getElementById("setRow").remove();
      // 理科は「まとめ」から表示（まとめ／A問題／B問題）。分けていない教材は全体を表示
      var start = sets ? (sets.some(function (x) { return x.key === want; }) ? want : sets[0].key) : "";
      choose(start, false);

      // w：問題⇔解説で切りかえたとき、開いたあとに移る番号
      function choose(key, fromTap, w) {
        var set = sets && sets.filter(function (x) { return x.key === key; })[0];
        var mm = set ? { type: "pdf", src: m.src.replace(/[^/]+$/, encodeURI(set.file)), open: m.open.replace(/[^/]+$/, encodeURI(set.file)),
                         noPrint: set.print === false } : m;
        if (sets) {
          document.querySelectorAll("#setTabs [data-set]").forEach(function (b) {
            b.setAttribute("aria-selected", String(b.getAttribute("data-set") === (set && set.of || key)));
          });
          var q = new URLSearchParams(location.search);
          if (key) q.set("set", key); else q.delete("set");
          history.replaceState(history.state, "", location.pathname + "?" + q.toString());
        }
        var dl = document.getElementById("dlBtn");
        if (dl) {
          dl.href = mm.src;
          dl.setAttribute("download", dlName(topic.title, set ? set.name : ""));
          dl.setAttribute("aria-label", (set ? set.name : "教材") + "をダウンロード");
        }
        if (fromTap && currentPdfTask && currentPdfTask.material && currentPdfTask.material.src === mm.src) return;

        // 前の教材を片づけてから開きなおす
        stopPdf();
        var oldBar = document.getElementById("quizBar");
        if (oldBar) oldBar.remove();
        ["zoomIn", "zoomOut"].forEach(function (id) {
          var b = document.getElementById(id);
          b.replaceWith(b.cloneNode(true));
        });
        var pbtn = document.getElementById("printBtn");
        pbtn.disabled = true;
        pbtn.hidden = !!mm.noPrint;   // .sets.json に "print": false と書いたセットだけ、印刷ボタンを出さない
        document.getElementById("pgInfo").textContent = "";
        document.getElementById("pdfPages").innerHTML =
          '<div class="viewer-msg" id="pdfMsg"><div class="spinner"></div>読みこみ中…</div><div class="pdf-stack" id="pdfStack"></div>';
        if (fromTap) window.scrollTo(0, 0);
        openPdf(mm, label, r);
        setupSetQa(currentPdfTask, sets, set, w, choose);
        if (currentPdfTask) currentPdfTask.saveName = dlName(topic.title, (set ? set.name + "・" : "") + "書きこみ");
      }
    });
  }

  /* ---------------- 章（見出し）ごとに「まとめて見る」（先生の指示：2026-12-25 定期試験対策） ----------------
     一覧の見出し（章・Unit・分野）の「まとめて見る」→ その見出しの教材を1画面に続けて表示する（PDFは作らず、画面の上でつなぐ）。
       ・スマートワーク／学校ワーク／冬休み課題／GKT：［問題｜解説｜やさしい解説｜教科書］は、見ていた単元・番号と同じ所へ切りかわる
       ・Gトレ教材（数学・英語・理科）：1冊の中の［問題｜解説］（.qa.json）が、つないだ画面でもそのまま使える
     URL は、その見出しの教材のどれか ＋ &matome=1（＋ 切りかえ先 mi＝単元の番号・md＝大問・ms＝小問）。
     印刷もできる（はじめは見ている単元だけ。単元をえらんで足せる：先生の指示 2026-12-28）。書きこみ付きPDFの保存は出さない（1冊ずつの画面で）。書きこみは、まとめの画面ごとにこの機種に残る。 */
  var MATOME_KINDS = [["q", "問題", ""], ["a", "解説", "is-a"], ["e", "やさしい", "is-e"], ["b", "教科書", "is-b"]];
  function isPdfTopic(t) { var m = t && t.url ? resolveMaterial(t.url) : null; return !!m && m.type === "pdf"; }
  function matomeRowHTML(attrs, kinds, note) {
    return '<div class="mt-row"><span class="mt-t"><strong>まとめて見る</strong><small>' + esc(note) + '</small></span><span class="sw-btns">' + kinds.map(function (k) {
      return '<button type="button" class="sw-open mt-open' + (k[2] ? " " + k[2] : "") + '" ' + attrs + ' data-k="' + k[0] + '">' + k[1] + "</button>";
    }).join("") + "</span></div>";
  }
  // Gトレ教材（と復習）の単元だけ。教科書本文・やさしい教科書・章をまとめたワークのPDFには出さない
  function teikiBundleKind(kind) { return kind === "Gトレ教材" || /^復習/.test(kind); }
  // 単元の中の教材を、一覧と同じ見出し（章）に分ける：[{ label, topics }]
  function teikiSecs(unit) {
    var ts = unit.topics.slice().sort(function (a, b) { return a.order - b.order; });
    var chap = function (t) { var m = norm(splitTopic(t.title).code || "").match(/^(\d+)章/); return m ? m[1] + "章" : ""; };
    if (!ts.length || !chap(ts[0]) || !ts.some(function (t) { return chap(t) && chap(t) !== chap(ts[0]); })) return [{ label: "", topics: ts }];
    var secs = [], by = {}, c = "";
    ts.forEach(function (t) { c = chap(t) || c; if (!by[c]) secs.push(by[c] = { label: c, topics: [] }); by[c].topics.push(t); });
    return secs;
  }
  function matomeOf(r) {
    if (!r || !r.topic || !r.unit || new URLSearchParams(location.search).get("matome") !== "1") return null;
    var parts = [];
    if (isSmart(r)) {
      var f = r.unit.folder, us = smartUnits(f), ui = us.indexOf(r.unit), kk = isBook(r.topic) ? { kind: "b" } : qaKind(r.topic.title);
      var sec = smartSections(f).filter(function (x) { return x.items.indexOf(ui) >= 0; })[0];
      if (!sec || !kk) return null;
      sec.items.forEach(function (i) {
        var t = smartTopic(us[i], kk.kind), s = smartSec(us[i]);
        if (isPdfTopic(t)) parts.push({ ui: i, unit: us[i], topic: t, code: (isGKT(f) && !s.no ? "全部" : (isRikaWork(f) ? "p." : isGKT(f) ? "大問" : "") + s.code), text: s.title });
      });
      // 教科書のように、その見出しで1単元にしかない種類も、切りかえで開けるようにする
      return parts.length && sec.items.length >= 2 ? { smart: true, folder: f, sec: sec, kind: kk.kind, title: sec.label, top: f.parent.name + "｜" + (norm(f.name) === norm(SMART_NAME) ? "数学スマートワーク" : f.name), parts: parts } : null;
    }
    if (r.subject !== TEIKI || !teikiBundleKind(teikiKind(r.unit.name))) return null;
    var hit = teikiSecs(r.unit).filter(function (x) { return x.topics.indexOf(r.topic) >= 0; })[0];
    if (!hit) return null;
    hit.topics.forEach(function (t, i) {
      var sp = splitTopic(t.title);
      if (isPdfTopic(t) && !/（アプリ）/.test(t.title)) parts.push({ ui: i, unit: r.unit, topic: t, code: sp.code || "", text: sp.text });
    });
    return parts.length >= 2 ? { smart: false, kind: "", title: hit.label || r.unit.name, top: (r.unit.folder ? r.unit.folder.name + "｜" : "") + r.unit.name, parts: parts } : null;
  }
  function partOfPage(bd, num) {
    var hit = bd.parts[0];
    bd.parts.forEach(function (p) { if (num > p.off) hit = p; });
    return hit;
  }
  function renderMatome(r, bd) {
    var kindName = { q: "問題", a: "解説", e: "やさしい解説", b: "教科書" }[bd.kind] || "";
    var label = esc(bd.title + "　まとめ" + (kindName ? "（" + kindName + "）" : ""));
    var tabs = "";
    if (bd.smart) {
      var us = smartUnits(bd.folder);
      var ks = MATOME_KINDS.filter(function (k) { return bd.sec.items.some(function (i) { return isPdfTopic(smartTopic(us[i], k[0])); }); });
      if (ks.length >= 2) tabs = '<div class="set-row qa-row"><div class="set-tabs qa-tabs" id="mtTabs" role="tablist" aria-label="問題・解説・やさしい解説・教科書の切りかえ">' + ks.map(function (k) {
        return '<button type="button" role="tab" data-k="' + k[0] + '" aria-selected="' + (k[0] === bd.kind) + '">' + { q: "問題", a: "解説", e: "やさしい解説", b: "教科書" }[k[0]] + "</button>";
      }).join("") + "</div></div>";
    }
    view.innerHTML =
      '<div class="viewer-tools">' +
      '<button type="button" class="tool-btn vback-btn" id="vBackBtn" aria-label="もどる">' + BACK_ICON + "<span>もどる</span></button>" +
      '<span class="viewer-title"><span class="vt-top">' + esc(bd.top) + '</span><span class="vt-sub"><span class="vt-name">' + label + '</span><span class="vt-pg" id="pgInfo"></span></span></span>' +
      '<button type="button" class="tool-btn" id="zoomOut" aria-label="小さくする">－</button>' +
      '<button type="button" class="tool-btn" id="zoomIn" aria-label="大きくする">＋</button>' +
      '<button type="button" class="tool-btn ink-btn" id="inkBtn" aria-pressed="false" aria-label="ペンで書きこむ">' + PEN_ICON_SVG + "<span>書く</span></button>" +
      '<button type="button" class="tool-btn print-btn" id="printBtn" aria-label="印刷" disabled>' + PRINT_ICON_SVG + "<span>印刷</span></button>" +
      inkBarHTML() + tabs +
      '<div class="set-row sq-row" id="sqRow" hidden></div>' +
      '<div class="set-row jump-row mt-nav">' +
      '<button type="button" class="tool-btn jump-step" id="mtPrev" aria-label="前の単元へ">‹</button>' +
      '<select class="unit-jump" id="mtJump" aria-label="この見出しの中の単元へ動く">' + bd.parts.map(function (p, i) {
        return '<option value="' + i + '">' + esc((p.code ? p.code + "　" : "") + p.text) + "</option>";
      }).join("") + "</select>" +
      '<button type="button" class="tool-btn jump-step" id="mtNext" aria-label="次の単元へ">›</button></div>' +
      "</div>" +
      '<div class="pdf-pages" id="pdfPages"><div class="viewer-msg" id="pdfMsg"><div class="spinner"></div>読みこみ中…</div><div class="pdf-stack" id="pdfStack"></div></div>';
    document.getElementById("printBtn").addEventListener("click", function () { openPrintSheet(); });
    bindViewerHead();
    bindInkBar();
    var sv = document.getElementById("inkSave");
    if (sv) sv.remove();   // 書きこみ付きPDFの保存は、1冊ずつの画面で
    bd.parts.forEach(function (p) { p.src = resolveMaterial(p.topic.url).src; });
    openPdf({ type: "pdf", src: "matome:" + bd.kind + ":" + bd.parts.map(function (p) { return p.src; }).join("+"), open: bd.parts[0].src, bundle: bd }, label, r);
  }
  // つなぐPDFを、1冊のように見せる（ページ番号は通し番号）。
  // ページ数と大きさは materials/pagesizes.json（tools/make_page_sizes.py）から先に決め、PDFは見ている所の近くだけ読みこむ。
  // 一覧にないPDFは、はじめに読みこんで大きさを調べる。
  var pageSizesP = null;
  function loadPageSizes() {
    if (!pageSizesP) pageSizesP = fetch("materials/pagesizes.json").then(function (res) { return res.ok ? res.json() : {}; }).catch(function () { return {}; });
    return pageSizesP;
  }
  function loadBundleDoc(task, bd, msg) {
    var opened = [];
    function open(p) {
      if (!p.docP) p.docP = fetch(p.src).then(function (res) {
        if (!res.ok) throw new Error("PDFが読みこめませんでした（" + (p.code ? p.code + " " : "") + p.text + "）");
        return res.arrayBuffer();
      }).then(function (buf) {
        return pdfjsLib.getDocument({ data: buf, cMapUrl: "vendor/pdfjs/cmaps/", cMapPacked: true, standardFontDataUrl: "vendor/pdfjs/standard_fonts/" }).promise;
      }).then(function (doc) {
        if (task.cancelled) { doc.destroy(); throw new Error("cancelled"); }
        opened.push(doc);
        return doc;
      });
      p.docP.catch(function () { p.docP = null; });   // 読みこめなかったら、次に見たときにもう一度
      return p.docP;
    }
    function lazyPage(p, local, size) {
      return {
        getViewport: function (o) { var sc = (o && o.scale) || 1; return { width: size[0] * sc, height: size[1] * sc, scale: sc }; },
        render: function (o) {
          return { promise: open(p).then(function (doc) { return doc.getPage(local); }).then(function (pg) {
            var vp = pg.getViewport({ scale: o.viewport.scale }), c = o.canvasContext.canvas;
            if (Math.abs(c.width - vp.width) > 2 || Math.abs(c.height - vp.height) > 2) { c.width = Math.round(vp.width); c.height = Math.round(vp.height); }
            return pg.render({ canvasContext: o.canvasContext, viewport: vp }).promise;
          }) };
        }
      };
    }
    return loadPageSizes().then(function (sizes) {
      return Promise.all(bd.parts.map(function (p) {
        var sz = sizes[decodeURI(p.src).replace(/^.*\//, "")];
        if (sz) { p.sizes = typeof sz[0] === "number" ? null : sz; p.n = p.sizes ? sz.length : sz[0]; p.size = p.sizes ? null : [sz[1], sz[2]]; return null; }
        return open(p).then(function (doc) { p.n = doc.numPages; p.real = doc; });
      }));
    }).then(function () {
      function destroy() { opened.forEach(function (d) { d.destroy(); }); }
      if (task.cancelled) { destroy(); return null; }
      var off = 0;
      bd.parts.forEach(function (p) { p.off = off; off += p.n; });
      return { numPages: off, destroy: destroy, getPage: function (num) {
        var p = partOfPage(bd, num), local = num - p.off;
        return p.real ? p.real.getPage(local) : Promise.resolve(lazyPage(p, local, p.sizes ? p.sizes[local - 1] : p.size));
      } };
    });
  }
  function setupMatome(task, r, bd) {
    var q = new URLSearchParams(location.search);
    var want = q.has("mi") ? { ui: Number(q.get("mi")), d: Number(q.get("md")) || 0, s: Number(q.get("ms")) || 0 } : null;
    if (want) {
      q.delete("mi"); q.delete("md"); q.delete("ms");
      history.replaceState(history.state, "", location.pathname + "?" + q.toString());
    }
    // 単元ごとの見出しを、その単元の1ページ目の前に入れる
    bd.parts.forEach(function (p, i) {
      var first = task.pages.filter(function (x) { return x.num === p.off + 1; })[0];
      if (!first) return;
      var h = document.createElement("div");
      h.className = "mt-head";
      h.innerHTML = (p.code ? '<span class="topic-code">' + esc(p.code) + "</span>" : "") + '<span class="mt-head-t">' + esc(p.text) + '</span><span class="mt-head-n">' + (i + 1) + " / " + bd.parts.length + "</span>";
      first.box.parentNode.insertBefore(h, first.box);
      p.head = h;
    });
    function toolsBottom() { var t = document.querySelector(".viewer-tools"); return t ? t.getBoundingClientRect().bottom : 0; }
    function linePos() {   // いま見ている所（上の帯の少し下の線）：{ page, y }
      var top = toolsBottom(), line = top + (window.innerHeight - top) * 0.22, pos = null;
      task.pages.forEach(function (p) {
        var rc = p.box.getBoundingClientRect();
        if (rc.height && rc.top <= line) pos = { page: p.num, y: Math.min(1, (line - rc.top) / rc.height) };
      });
      return pos || { page: 1, y: 0 };
    }
    function goPage(num, y) {
      var p = task.pages.filter(function (x) { return x.num === num; })[0];
      if (!p) return null;
      var rc = p.box.getBoundingClientRect();
      window.scrollTo(0, Math.max(0, Math.round(rc.top + rc.height * y + window.scrollY - toolsBottom() - 8)));
      return p;
    }
    function goPart(i) {
      var p = bd.parts[i];
      if (!p || !p.head) return;
      window.scrollTo(0, Math.max(0, Math.round(p.head.getBoundingClientRect().top + window.scrollY - toolsBottom() - 6)));
    }
    function flash(p, y, end) {
      var e = document.createElement("div");
      e.className = "sw-flash"; e.style.top = y * 100 + "%"; e.style.height = Math.max(0.03, Math.min(end - y, 0.3)) * 100 + "%";
      p.box.appendChild(e); setTimeout(function () { e.remove(); }, 1600);
    }
    var sel = document.getElementById("mtJump"), prev = document.getElementById("mtPrev"), next = document.getElementById("mtNext");
    function curIndex() { return bd.parts.indexOf(partOfPage(bd, linePos().page)); }
    task.curPart = curIndex;   // 印刷：はじめにえらぶ単元
    function show() {
      var i = curIndex();
      if (sel && document.activeElement !== sel) sel.value = String(i);
      if (prev) prev.disabled = i <= 0;
      if (next) next.disabled = i >= bd.parts.length - 1;
    }
    if (sel) sel.addEventListener("change", function () { goPart(Number(sel.value)); sel.blur(); });
    if (prev) prev.addEventListener("click", function () { goPart(curIndex() - 1); });
    if (next) next.addEventListener("click", function () { goPart(curIndex() + 1); });
    var raf = 0;
    function onScroll() { if (!raf) raf = requestAnimationFrame(function () { raf = 0; if (!task.cancelled) show(); }); }
    window.addEventListener("scroll", onScroll, { passive: true });
    task.observers.push({ disconnect: function () { window.removeEventListener("scroll", onScroll); } });
    show();

    if (!bd.smart) {
      // Gトレ教材：1冊ずつの .qa.json を通し番号につなぎ直して、［問題｜解説］を出す
      return Promise.all(bd.parts.map(function (p) { return loadQa(p.src); })).then(function (maps) {
        if (task.cancelled) return;
        var all = { names: [], pages: [], marks: [] };
        bd.parts.forEach(function (p, i) {
          var mp = maps[i], g0 = all.names.length, k;
          for (k = 0; k < p.n; k++) {
            var pk = mp && mp.pages[k] ? mp.pages[k] : "";
            all.pages.push(pk ? pk.charAt(0) + (g0 + Number(pk.slice(1))) : "");
          }
          if (!mp) return;
          mp.names.forEach(function (n) { all.names.push(n); });
          mp.marks.forEach(function (m) { all.marks.push([m[0] + p.off, m[1], m[2], g0 + m[3], m[4], m[5]]); });
        });
        if (all.names.length) setupInQa(task, all);
      });
    }
    // スマートワーク・学校ワークなど：単元ごとの .daimon.json で、見ている番号を決める
    return Promise.all(bd.parts.map(function (p) { return loadDaimon(p.topic.url); })).then(function (maps) {
      if (task.cancelled) return;
      function where() {
        var pos = linePos(), p = partOfPage(bd, pos.page), mp = maps[bd.parts.indexOf(p)], hit = null, lp = pos.page - p.off;
        if (mp && mp.marks) mp.marks.forEach(function (m) { if (m[0] < lp || (m[0] === lp && m[1] <= pos.y)) hit = m; });
        return { ui: p.ui, d: hit ? hit[2] : 0, s: hit ? hit[3] : 0 };
      }
      var tabs = document.getElementById("mtTabs"), us = smartUnits(bd.folder);
      if (tabs) tabs.addEventListener("click", function (e) {
        var b = e.target.closest("[data-k]");
        if (!b || b.getAttribute("data-k") === bd.kind) return;
        var k = b.getAttribute("data-k"), w = where();
        var u = bd.sec.items.map(function (i) { return us[i]; }).filter(function (x) { return isPdfTopic(smartTopic(x, k)); })[0];
        if (!u) return;
        // 履歴を積まずに入れかえる（「もどる」は一覧へ）
        history.replaceState(history.state, "", urlFor(r.subject, u, smartTopic(u, k)) + "&matome=1&mi=" + w.ui + "&md=" + w.d + "&ms=" + w.s);
        window.scrollTo(0, 0);
        render(true);
      });
      task.matomeLand = function () {
        if (!want) return;
        var i = -1;
        bd.parts.forEach(function (p, k) { if (i < 0 && p.ui >= want.ui) i = k; });
        if (i < 0) i = bd.parts.length - 1;
        var p = bd.parts[i], mp = maps[i], at = p.ui === want.ui && want.d && mp ? placeOf(mp, { d: want.d, s: want.s }) : null;
        if (!at) { goPart(i); show(); return; }
        var pg = goPage(p.off + at.page, at.y), end = 1;
        (mp.marks || []).forEach(function (m) { if (m[0] === at.page && m[1] > at.y + 0.012 && m[1] < end) end = m[1]; });
        if (pg) flash(pg, at.y, end);
        show();
      };
    });
  }

  /* ---------------- 1冊の中の 問題 ⇔ 解説（Gトレ教材。先生の指示：2026-12-25） ----------------
     PDFと同じ名前の .qa.json（tools/make_qa_map.py）があると、教材画面に［問題｜解説］が出る。
       ［解説］＝見ていた問題（確認問題②・問3・大問2…）の解答・解説へ ／［問題］＝見ていた解答の、もとの問題へ
     解説（まとめ）のページを見ているときは、すぐ先にある確認問題／その解答へ。
     問題と解説が別のPDFになっている教材（入試・スマートワークなど）は、今までの切りかえを使うので出さない。 */
  var qaCache = {};
  function loadQa(src) {
    var j = src.replace(/\.pdf$/i, ".qa.json");
    if (j === src) return Promise.resolve(null);
    if (!qaCache[j]) {
      qaCache[j] = fetch(j, { cache: "no-cache" })
        .then(function (res) { return res.ok ? res.json() : null; })
        .then(function (d) { return d && d.pages && d.marks && d.names && d.names.length ? d : null; })
        .catch(function () { return null; });
    }
    return qaCache[j];
  }
  function setupInQaFor(task, m) {
    var row = document.getElementById("sqRow");
    if (!row || !row.hidden || document.getElementById("qaTabs")) return;   // ほかの切りかえがある教材には出さない
    return loadQa(m.src).then(function (mp) { if (mp && !task.cancelled && currentPdfTask === task) setupInQa(task, mp); });
  }
  function setupInQa(task, mp) {
    var row = document.getElementById("sqRow");
    if (!row) return;
    row.hidden = false;
    row.innerHTML = '<div class="set-tabs sq-tabs iq-tabs" role="group" aria-label="問題と解説の切りかえ">' +
      '<button type="button" data-iq="q" aria-pressed="false">問題</button><button type="button" data-iq="a" aria-pressed="false">解説</button></div>' +
      '<span class="iq-now" id="iqNow" aria-live="polite"></span>';
    var now = row.querySelector("#iqNow"), hold = null;
    function toolsBottom() { var t = document.querySelector(".viewer-tools"); return t ? t.getBoundingClientRect().bottom : 0; }
    function where() {
      if (hold && Math.abs(window.scrollY - hold.y) < 40) return hold.w;
      hold = null;
      var top = toolsBottom(), line = top + (window.innerHeight - top) * 0.22, pos = { page: 1, y: 0 };
      task.pages.forEach(function (p) {
        var rc = p.box.getBoundingClientRect();
        if (rc.height && rc.top <= line) pos = { page: p.num, y: Math.min(1, (line - rc.top) / rc.height) };
      });
      var k = mp.pages[pos.page - 1] || "";
      if (!k) return { side: "", page: pos.page };
      var side = k.charAt(0), g = Number(k.slice(1)), n = 0;
      mp.marks.forEach(function (m) {
        if (m[2] === side && m[3] === g && (m[0] < pos.page || (m[0] === pos.page && m[1] <= pos.y))) n = m[4];
      });
      return { side: side, g: g, n: n, page: pos.page };
    }
    function markOf(side, g, n) {
      var hit = null, start = null;
      mp.marks.forEach(function (m) {
        if (m[2] !== side || m[3] !== g) return;
        if (n && m[4] === n && !hit) hit = m;
        if (!m[4] && !start) start = m;
      });
      return hit || start;
    }
    function label(w) {
      if (!w || !w.side) return "";
      var m = w.n ? markOf(w.side, w.g, w.n) : null;
      return (mp.names[w.g - 1] || "") + (m && m[5] ? " " + m[5] : "") + (w.side === "a" ? " の解説" : "");
    }
    function show() {
      var w = where();
      row.querySelectorAll("[data-iq]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-iq") === w.side)); });
      now.textContent = w.side ? "いま：" + label(w) : "";
    }
    function land(side, g, n) {
      var m = markOf(side, g, n), p = m && task.pages.filter(function (x) { return x.num === m[0]; })[0];
      if (!p) return;
      var rc = p.box.getBoundingClientRect();
      window.scrollTo(0, Math.max(0, Math.round(rc.top + rc.height * m[1] + window.scrollY - toolsBottom() - 8)));
      hold = { w: { side: side, g: g, n: m[4], page: m[0] }, y: window.scrollY };   // ページの終わりで動けないときも、選んだ番号を覚える
      if (m[4]) {
        var end = 1;
        mp.marks.forEach(function (x) { if (x[0] === m[0] && x[2] === side && x[1] > m[1] + 0.012 && x[1] < end) end = x[1]; });
        p.box.querySelectorAll(".sw-flash").forEach(function (x) { x.remove(); });
        var f = document.createElement("div");
        f.className = "sw-flash"; f.style.top = m[1] * 100 + "%"; f.style.height = Math.min(end - m[1], 0.3) * 100 + "%";
        p.box.appendChild(f); setTimeout(function () { f.remove(); }, 1600);
      }
      show();
    }
    // 解説（まとめ）のページから：すぐ先にある組。なければ最後の組
    function nearGroup(side, page) {
      var g = 0, last = 0;
      mp.marks.forEach(function (m) {
        if (m[2] !== side || m[4]) return;
        last = m[3];
        if (!g && m[0] >= page) g = m[3];
      });
      return g || last;
    }
    row.querySelector(".iq-tabs").addEventListener("click", function (e) {
      var b = e.target.closest("[data-iq]");
      if (!b) return;
      var side = b.getAttribute("data-iq"), w = where();
      if (w.side === side) return;
      if (w.side) land(side, w.g, w.n); else land(side, nearGroup(side, w.page), 0);
    });
    var raf = 0;
    function onScroll() { if (!raf) raf = requestAnimationFrame(function () { raf = 0; if (!task.cancelled) show(); }); }
    window.addEventListener("scroll", onScroll, { passive: true });
    task.observers.push({ disconnect: function () { window.removeEventListener("scroll", onScroll); } });
    show();
    updateBarHeight();
  }

  /* ---------------- 理科：教材画面からほかの単元へ（先生の指示：2026-12-08） ---------------- */
  // 例）01のまとめ → 03のまとめ。もどらずに選べる。まとめ／A問題／B問題の種類はそのまま（ない種類ならまとめ）。
  function jumpList(r) {
    var u = soloUnit(r.subject);
    if (!u || u !== r.unit) return null;
    var list = u.topics.filter(function (t) { return !!resolveMaterial(t.url); });
    return list.length > 1 && list.indexOf(r.topic) >= 0 ? list : null;
  }
  function unitJumpHTML(r) {
    var list = jumpList(r);
    if (!list) return "";
    var i = list.indexOf(r.topic);
    return '<div class="set-row jump-row">' +
      '<button type="button" class="tool-btn jump-step" data-step="-1" aria-label="前の単元"' + (i <= 0 ? " disabled" : "") + ">‹</button>" +
      '<select class="unit-jump" id="unitJump" aria-label="ほかの単元を開く">' +
      list.map(function (t, k) {
        return '<option value="' + k + '"' + (k === i ? " selected" : "") + ">" + esc(t.title) + "</option>";
      }).join("") + "</select>" +
      '<button type="button" class="tool-btn jump-step" data-step="1" aria-label="次の単元"' + (i >= list.length - 1 ? " disabled" : "") + ">›</button></div>";
  }
  function bindUnitJump(r) {
    var sel = document.getElementById("unitJump");
    var list = jumpList(r);
    if (!sel || !list) return;
    function jump(t) {
      if (!t || t === r.topic) return;
      var set = new URLSearchParams(location.search).get("set");
      history.replaceState(history.state, "", urlFor(r.subject, r.unit, t) + (set ? "&set=" + encodeURIComponent(set) : ""));
      render(true);
    }
    sel.addEventListener("change", function () { jump(list[Number(sel.value)]); });
    document.querySelectorAll(".jump-step").forEach(function (b) {
      b.addEventListener("click", function () { jump(list[list.indexOf(r.topic) + Number(b.getAttribute("data-step"))]); });
    });
  }

  /* ---------------- 入試・北辰：問題 ⇔ 解説 の切りかえ（先生の指示：2026-12-04） ---------------- */
  // 公立入試対策・私立入試対策・北辰対策で、同じ単元の中に
  //   「（教科名）問題」と「（教科名）くわしい解説…」があれば、教材画面に［問題｜解説］のボタンを出す。
  // 例）北辰「数学 問題」⇔「数学 くわしい解説（問題つき）」、公立「問題」⇔「くわしい解説（…）」
  //     私立「数学 問題用紙（入試問題）」⇔「数学 くわしい解説（…）」
  // 「問題＋くわしい解説」のような1冊にまとめた教材は対象外。
  var QA_SUBJECTS = ["公立入試対策", "私立入試対策", "北辰対策"];
  function qaOK(r) {
    return QA_SUBJECTS.indexOf(r.subject) >= 0 || !!(r.unit && isSmartFolder(r.unit.folder));   // 数学スマートワークも切りかえる
  }
  function qaKind(title) {
    var t = String(title).trim();
    if (/解説解答/.test(t)) return null;   // 農大三の原本は［原本の解答］ボタン（isGenpon）
    // 「（教科名）とてもていねいな解説…」は［やさしい解説］ボタン（先生の指示：2026-12-09 農三 数学）
    var e = !/問題/.test(t) && t.match(/^(.*?)\s*(とてもていねいな|やさしい)解説/);
    if (e) return { kind: "e", key: norm(e[1]) };
    if (/問題/.test(t) && /解説/.test(t)) {
      // 「くわしい解説（問題つき）」は解説。「問題＋くわしい解説」は1冊なので対象外
      var k = t.search(/(くわしい)?解説/);
      var p = t.indexOf("問題");
      if (p < k) return null;
    }
    var m = t.match(/^(.*?)\s*問題\s*$/) || (!/解説/.test(t) && t.match(/^(.*?)\s*問題\s*[（(]/));
    if (m) return { kind: "q", key: norm(m[1]) };
    // 私立入試対策（東京成徳深谷）の「数学 問題用紙（入試問題）」も問題として扱う（先生の指示：2026-12-06）
    m = t.match(/^(.*?)\s*問題用紙\s*([（(][^（()）]*[)）])?\s*$/);
    if (m) return { kind: "q", key: norm(m[1]) };
    m = t.match(/^(.*?)\s*(くわしい)?解説/);
    if (m) return { kind: "a", key: norm(m[1]) };
    return null;
  }
  // 英語のリスニング（音声つきの台本ページ listen/*.html）も同じ単元にあれば［問題｜解説｜リスニング］にする（2026-12-08）
  function isListening(t) {
    return !!(t && t.url && /リスニング/.test(t.title) && /\.html?$/i.test(t.url));
  }
  function listenIn(unit) {
    var hit = unit ? unit.topics.filter(isListening) : [];
    return hit.length === 1 ? hit[0] : null;
  }
  // 英語の「1問ずつ学習」（タブレット用のページ study/*.html）も同じ単元にあれば［…｜1問ずつ］にする（2026-12-16 先生の指示：農三 英語）
  function isStudy(t) {
    return !!(t && t.url && /1問ずつ学習/.test(t.title) && /\.html?$/i.test(t.url));
  }
  function studyIn(unit) {
    var hit = unit ? unit.topics.filter(isStudy) : [];
    return hit.length === 1 ? hit[0] : null;
  }
  // 同じ単元の「やさしい解説」（kind e）
  function easyIn(unit, key) {
    if (!unit) return null;
    var es = unit.topics.filter(function (t) { var k = t.url && qaKind(t.title); return k && k.kind === "e"; });
    var same = es.filter(function (t) { return qaKind(t.title).key === key; });
    return same.length ? same[0] : es.length === 1 ? es[0] : null;
  }
  // 農大三の「解説解答（原本の解答・解説）」：［…｜原本の解答］のボタンで開く（先生の指示：2026-12-25）
  function isGenpon(t) { return !!(t && t.url && /解説解答/.test(t.title)); }
  // 「読み方マップ」（長文は設問が先：読む順番・読む所を問題用紙に色でかいたPDF）：［…｜読み方］のボタンで開く（先生の指示：2026-12-29）
  function isYomi(t) { return !!(t && t.url && /^読み方マップ/.test(String(t.title).trim())); }
  // 定期試験対策の「○○（学校ワーク）」：「ワーク p.86〜103 …」⇔「解答 p.86〜105 …」「答え（書きこみ済みのワーク）… p.26〜51」（先生の指示：2026-12-25）
  //   はじめのページ番号が同じものどうしを［問題｜解答］でつなぐ。切りかえると、冊子の中の同じ割合の所へ
  function workbookPair(r) {
    if (!r || r.subject !== TEIKI || !r.unit || !r.topic || !/学校ワーク/.test(r.unit.name) || isSmart(r)) return null;
    function kind(t) { var x = String(t.title).trim(); return /^ワーク/.test(x) ? "q" : /^(解答|答え)/.test(x) ? "a" : ""; }
    function key(t) { return (norm(t.title).match(/p\.\s*(\d+)/) || [])[1] || ""; }
    var me = kind(r.topic), k = key(r.topic);
    if (!me || !k || !isPdfTopic(r.topic)) return null;
    var other = r.unit.topics.filter(function (t) { return t !== r.topic && isPdfTopic(t) && kind(t) && kind(t) !== me && key(t) === k; })[0];
    if (!other) return null;
    var p = { qUnit: r.unit, aUnit: r.unit, now: me, aLabel: "解答" };
    p[me] = r.topic; p[me === "q" ? "a" : "q"] = other;
    return p;
  }
  function qaPair(r) {
    var wb = workbookPair(r);
    if (wb) return wb;
    if (r.unit && isGenpon(r.topic) && qaOK(r)) {   // 原本の画面：同じ単元の問題・解説とつなぐ
      var gq = r.unit.topics.filter(function (t) { var k = t.url && qaKind(t.title); return k && k.kind === "q"; })[0];
      var gp = gq && qaPair({ subject: r.subject, unit: r.unit, topic: gq });
      if (gp) gp.now = "k";
      return gp || null;
    }
    if (r.unit && isYomi(r.topic) && qaOK(r)) {   // 読み方マップの画面：同じ単元の問題・解説とつなぐ
      var yq = r.unit.topics.filter(function (t) { var k = t.url && qaKind(t.title); return k && k.kind === "q"; })[0];
      var yp = yq && qaPair({ subject: r.subject, unit: r.unit, topic: yq });
      if (yp) yp.now = "y";
      return yp || null;
    }
    if (isBook(r.topic) && isSmart(r)) {   // 教科書の画面：同じ単元の問題・解説とつなぐ
      var bq = smartTopic(r.unit, "q"), bp = bq && qaPair({ subject: r.subject, unit: r.unit, topic: bq });
      if (bp) bp.now = "b";
      return bp;
    }
    var pp = qaPair0(r), bk = pp && isSmart(r) && smartTopic(r.unit, "b");
    if (bk) { pp.b = bk; pp.bUnit = r.unit; }
    var gk = pp && r.unit.topics.filter(isGenpon);
    if (gk && gk.length === 1) { pp.k = gk[0]; pp.kUnit = r.unit; }
    var yk = pp && r.unit.topics.filter(isYomi), yu = r.unit;
    if (yk && !yk.length && pp.qUnit && pp.qUnit !== r.unit) { yu = pp.qUnit; yk = yu.topics.filter(isYomi); }   // 問題が別フォルダ（正智深谷）：読み方マップは問題と同じ単元に置く
    if (yk && yk.length === 1) { pp.y = yk[0]; pp.yUnit = yu; }
    return pp;
  }
  function qaPair0(r) {
    var mk = r.topic && qaOK(r) && qaKind(r.topic.title);
    if (mk && mk.kind === "e") {
      // やさしい解説の画面：同じ単元の問題を探し、問題⇔解説のペアに「やさしい解説」を足す
      var qs = r.unit.topics.filter(function (t) { var k = t.url && qaKind(t.title); return k && k.kind === "q"; });
      var qq = qs.filter(function (t) { return qaKind(t.title).key === mk.key; })[0] || (qs.length === 1 ? qs[0] : null);
      var pe = qq ? qaPair1({ subject: r.subject, unit: r.unit, topic: qq }) : null;
      if (!pe && !qq) {
        // 正智深谷のように問題が別フォルダのとき：同じ単元の「くわしい解説」から問題を探す（2026-12-09）
        var as = r.unit.topics.filter(function (t) { var k = t.url && qaKind(t.title); return k && k.kind === "a"; });
        if (as.length) pe = qaPair1({ subject: r.subject, unit: r.unit, topic: as[0] });
      }
      if (!pe) { if (!qq) return null; pe = { q: qq, a: null, qUnit: r.unit, aUnit: null }; }
      pe.e = r.topic; pe.eUnit = r.unit; pe.now = "e";
      return pe;
    }
    var p0 = qaPair1(r);
    if (p0 && !p0.e) {
      var ee = easyIn(p0.aUnit, mk && mk.key) || easyIn(p0.qUnit, mk && mk.key);
      if (ee) { p0.e = ee; p0.eUnit = p0.aUnit && easyIn(p0.aUnit, mk && mk.key) ? p0.aUnit : p0.qUnit; }
    }
    return p0;
  }
  function qaPair1(r) {
    var p = qaPair2(r);
    if (!p) {
      // リスニング・1問ずつ学習の画面：同じ単元の問題・解説とつなぐ
      var pk = isListening(r.topic) ? "l" : isStudy(r.topic) ? "t" : "";
      if (!r.subject || !r.unit || !pk || !qaOK(r)) return null;
      var q = null, a = null;
      r.unit.topics.forEach(function (t) {
        var k = t.url && qaKind(t.title);
        if (k && k.kind === "q" && !q) q = t;
        if (k && k.kind === "a" && !a) a = t;
      });
      if (!q && !a) return null;
      p = { q: q, a: a, qUnit: r.unit, aUnit: r.unit, now: pk };
      if (q && !a) { var pq = qaPair2({ subject: r.subject, unit: r.unit, topic: q }); if (pq) { p.a = pq.a; p.aUnit = pq.aUnit; } }
      if (a && !q) { var pa = qaPair2({ subject: r.subject, unit: r.unit, topic: a }); if (pa) { p.q = pa.q; p.qUnit = pa.qUnit; } }
      p[pk] = r.topic; p[pk + "Unit"] = r.unit;
      if (pk === "t") { var l2 = listenIn(r.unit); if (l2) { p.l = l2; p.lUnit = r.unit; } }
      else { var t2 = studyIn(r.unit); if (t2) { p.t = t2; p.tUnit = r.unit; } }
      return p;
    }
    var l = listenIn(p.qUnit) || listenIn(p.aUnit);
    if (l) { p.l = l; p.lUnit = listenIn(p.qUnit) ? p.qUnit : p.aUnit; }
    var st = studyIn(p.qUnit) || studyIn(p.aUnit);
    if (st) { p.t = st; p.tUnit = studyIn(p.qUnit) ? p.qUnit : p.aUnit; }
    return p;
  }
  function qaPair2(r) {
    if (!r.subject || !r.unit || !r.topic || !qaOK(r)) return null;
    var me = qaKind(r.topic.title);
    if (!me) return null;
    var other = null;
    r.unit.topics.some(function (t) {
      if (t === r.topic || !t.url) return false;
      var k = qaKind(t.title);
      if (k && k.kind !== "e" && k.kind !== me.kind && k.key === me.key) { other = t; return true; }
      return false;
    });
    if (!other) {
      var ones = r.unit.topics.filter(function (t) { var k = t !== r.topic && t.url && qaKind(t.title); return k && k.kind !== "e" && k.kind !== me.kind; });
      var mine = r.unit.topics.filter(function (t) { var k = t.url && qaKind(t.title); return k && k.kind === me.kind; });
      if (ones.length === 1 && mine.length === 1) other = ones[0];
    }
    var otherUnit = r.unit;
    if (!other) {
      // 私立入試対策（正智深谷など）：問題と解説が別のフォルダにあるとき（2026-12-06）
      //   「…/2026年度/問題/数学」⇔「…/2026年度/くわしい解説/数学」のように、フォルダ名が1か所だけ
      //   「問題」と「…解説…」でちがい、単元名が同じなら、その単元の中の問題／解説とペアにする。
      var hit = qaOtherFolderTopic(r, me);
      if (hit) { other = hit.topic; otherUnit = hit.unit; }
    }
    if (!other) return null;
    return me.kind === "q"
      ? { q: r.topic, a: other, qUnit: r.unit, aUnit: otherUnit, now: "q" }
      : { q: other, a: r.topic, qUnit: otherUnit, aUnit: r.unit, now: "a" };
  }
  function qaFolderKind(name) {
    var n = norm(name);
    if (n === norm("問題")) return "q";
    if (/解説/.test(name)) return "a";
    return "";
  }
  function qaOtherFolderTopic(r, me) {
    var f = r.unit.folder;
    if (!f) return null;
    var mine = folderChain(f).map(function (x) { return x.name; });
    var found = null;
    (function walk(list, chain) {
      list.forEach(function (fd) {
        if (found) return;
        var c = chain.concat(fd.name);
        if (c.length === mine.length) {
          if (fd === f) return;
          var diff = [];
          for (var i = 0; i < c.length; i++) if (norm(c[i]) !== norm(mine[i])) diff.push(i);
          if (diff.length !== 1) return;
          var a = qaFolderKind(mine[diff[0]]), b = qaFolderKind(c[diff[0]]);
          if (!a || !b || a === b) return;
          fd.units.some(function (u) {
            if (norm(u.name) !== norm(r.unit.name)) return false;
            var cands = u.topics.filter(function (t) { var k = t.url && qaKind(t.title); return k && k.kind !== "e" && k.kind !== me.kind; });
            var same = cands.filter(function (t) { return qaKind(t.title).key === me.key; });
            var pick1 = same.length === 1 ? same[0] : cands.length === 1 ? cands[0] : null;
            if (pick1) { found = { unit: u, topic: pick1 }; return true; }
            return false;
          });
        } else if (c.length < mine.length) {
          walk(fd.folders, c);
        }
      });
    })(FOLDERS[r.subject] || [], []);
    return found;
  }
  function qaSwitchHTML(r) {
    var p = qaPair(r);
    if (!p) return "";
    var list = [["q", "問題"], ["a", "解説"], ["e", "やさしい解説"], ["b", "教科書"], ["l", "リスニング"], ["t", "1問ずつ"], ["y", "読み方"], ["k", "原本の解答"]].filter(function (x) { return p[x[0]]; });
    if (list.length < 2) return "";
    return '<div class="set-row qa-row"><div class="set-tabs qa-tabs' + (list.length > 5 || (list.length === 5 && p.y) ? " qa-many" : "") + '" id="qaTabs" role="tablist" aria-label="問題・解説・やさしい解説・リスニング・1問ずつ学習・読み方マップ・原本の解答の切りかえ">' +
      list.map(function (x) {
        return '<button type="button" role="tab" data-qa="' + x[0] + '"' + (x[0] === "t" ? ' class="qa-tablet"' : x[0] === "y" ? ' class="qa-yomi"' : "") + ' aria-selected="' + (p.now === x[0]) + '">' + (x[0] === "a" && p.aLabel ? p.aLabel : x[1]) + "</button>";
      }).join("") + "</div></div>";
  }
  function bindQaSwitch(r) {
    var tabs = document.getElementById("qaTabs");
    if (!tabs) return;
    var p = qaPair(r);
    var me = p.now === "l" || p.now === "t" ? null : p[p.now];
    if (me) { ["q", "a", "e", "b", "k", "y"].forEach(function (k) { if (p[k]) loadDaimon(p[k].url); }); }
    var busy = false;
    tabs.addEventListener("click", function (e) {
      var b = e.target.closest("[data-qa]");
      if (!b || busy) return;
      var k = b.getAttribute("data-qa");
      if (k === p.now) return;
      var to = p[k], toUnit = p[k + "Unit"];
      // 見ていた問題（大問・小問）と同じ所へジャンプ（先生の指示：2026-12-08 大問、2026-12-09 小問）
      var pos = currentPdfTask && currentPdfTask.pages.length ? currentPos(currentPdfTask) : null;
      if (isSmart(r)) {   // スマートワーク：いま見ている番号と同じ番号へ
        smartOpenAt(r, toUnit, to, currentPdfTask && currentPdfTask.smartWhere ? currentPdfTask.smartWhere() : null);
        return;
      }
      busy = true;
      jumpTarget(me, pos, to, p.now === "l" ? 1 : p.now === "t" ? 3 : 0).then(function (at) {
        // 学校ワークの章まとめPDF ⇔ 解答PDF：位置データがないので、冊子の中の同じ割合の所へ（ページ数は pagesizes.json）
        if (at || !p.aLabel || !pos || !currentPdfTask || !currentPdfTask.pages.length) return at;
        var nFrom = currentPdfTask.pages.length, tm = resolveMaterial(to.url);
        return loadPageSizes().then(function (sz) {
          var e = tm && sz[decodeURI(tm.src).replace(/^.*\//, "")], nTo = e ? (typeof e[0] === "number" ? e[0] : e.length) : 0;
          if (!nTo) return null;
          var f = Math.min(nTo - 0.001, (pos.page - 1 + pos.y) / nFrom * nTo);
          return { page: Math.floor(f) + 1, y: f - Math.floor(f) };
        });
      }).then(function (at) {
        busy = false;
        // 履歴を積まずに入れかえる（「もどる」で一覧にもどれるように）
        var st = history.state || {};
        var url = urlFor(r.subject, toUnit, to);
        if (at && (at.page > 1 || at.y > 0.02)) {
          url += (url.indexOf("?") < 0 ? "?" : "&") + "page=" + at.page;
          if (at.y > 0.02) url += "&y=" + at.y.toFixed(3);
        }
        history.replaceState({ app: true, depth: st.depth, fromParent: st.fromParent }, "", url);
        window.scrollTo(0, 0);
        render(true);
      });
    });
  }

  function jumpToPageParam(task) {
    var q = new URLSearchParams(location.search);
    var n = Number(q.get("page"));
    var yf = Math.max(0, Math.min(1, Number(q.get("y")) || 0));   // ページの上から何割の所（小問の位置）
    if (!n) return;
    q.delete("page"); q.delete("y");
    history.replaceState(history.state, "", location.pathname + "?" + q.toString());
    var p = task.pages.filter(function (x) { return x.num === n; })[0];
    if (!p) return;
    requestAnimationFrame(function () {
      var tools = document.querySelector(".viewer-tools");
      var off = (tools ? tools.getBoundingClientRect().bottom : 0) + 8;
      var rc = p.box.getBoundingClientRect();
      window.scrollTo(0, Math.max(0, rc.top + rc.height * yf + window.scrollY - off));
    });
  }

  /* ---------- 英語：解説・問題の画面でリスニングの音声を流す（先生の指示：2026-12-08） ----------
     同じ単元のリスニング台本ページ（listen/*.html）の音声リスト（var P = [...]）を読み、
     画面の下に No.1〜 のボタンを出す。解説PDFの「放送台本（No.N）」の横にも ▶ ボタンを置く。 */
  var listenAudio = null;
  function setupListenBar(task, r) {
    var p = qaPair(r);
    if (!p || !p.l || r.topic === p.l || isYomi(r.topic)) return;   // 読み方マップの画面には音声ボタンを出さない
    var lm = resolveMaterial(p.l.url);
    if (!lm || lm.type !== "page") return;
    var base = lm.src.replace(/[^/]+$/, "");
    fetch(lm.src, { cache: "no-cache" }).then(function (res) { return res.ok ? res.text() : ""; }).then(function (html) {
      if (task.cancelled) return;
      var mm = html.match(/var\s+P\s*=\s*(\[[\s\S]*?\]);\s*var\s+Q\b/) || html.match(/var\s+P\s*=\s*(\[[\s\S]*?\]);/);
      if (!mm) return;
      var list;
      try { list = JSON.parse(mm[1]); } catch (e) { return; }
      list = list.filter(function (x) { return x && x.audio; }).map(function (x) {
        var no = String(x.no || "").replace(/^No\.?\s*/i, "");
        return { no: no, label: x.label || "No." + no, src: base + encodeURI(decodeURI(x.audio)) };
      });
      if (!list.length) return;
      buildListenBar(task, list);
      addListenMarks(task, list);
    }).catch(function () {});
  }
  function buildListenBar(task, list) {
    var old = document.getElementById("listenBar");
    if (old) old.remove();
    if (!listenAudio) { listenAudio = new Audio(); listenAudio.preload = "none"; }
    var au = listenAudio;
    au.pause();
    var bar = document.createElement("div");
    bar.className = "listen-bar";
    bar.id = "listenBar";
    bar.innerHTML = '<button type="button" class="lb-fold" aria-expanded="true" aria-label="音声のボタンをたたむ">🔊<span>音声</span></button>' +
      '<div class="lb-list">' + list.map(function (x, i) {
        return '<button type="button" class="lb-no" data-i="' + i + '" aria-pressed="false"><span class="lb-ic" aria-hidden="true">▶</span>' + esc(x.label) + "</button>";
      }).join("") +
      '<button type="button" class="lb-rate" aria-label="再生の速さ">1.0倍</button></div>' +
      '<div class="lb-seek" aria-hidden="true"><i></i></div>';
    document.body.appendChild(bar);
    document.body.classList.add("has-listen");
    var cur = -1, rate = 1;
    function mark() {
      document.querySelectorAll(".lb-no, .listen-mark").forEach(function (b) {
        var on = Number(b.getAttribute("data-i")) === cur && !au.paused;
        b.setAttribute("aria-pressed", String(on));
        var ic = b.querySelector(".lb-ic");
        if (ic) ic.textContent = on ? "❚❚" : "▶";
      });
    }
    task.playListen = function (i) {
      if (cur === i && !au.paused) { au.pause(); return; }
      if (cur !== i) { cur = i; au.src = list[i].src; }
      au.playbackRate = rate;
      var pr = au.play();
      if (pr && pr.catch) pr.catch(function () {});
    };
    bar.addEventListener("click", function (e) {
      var b = e.target.closest(".lb-no");
      if (b) { task.playListen(Number(b.getAttribute("data-i"))); return; }
      if (e.target.closest(".lb-rate")) {
        rate = rate === 1 ? 0.8 : rate === 0.8 ? 1.2 : 1;
        au.playbackRate = rate;
        bar.querySelector(".lb-rate").textContent = rate.toFixed(1) + "倍";
        return;
      }
      if (e.target.closest(".lb-fold")) {
        var f = bar.classList.toggle("folded");
        bar.querySelector(".lb-fold").setAttribute("aria-expanded", String(!f));
      }
    });
    var seek = bar.querySelector(".lb-seek i");
    function onTime() { seek.style.width = (au.duration ? au.currentTime / au.duration * 100 : 0) + "%"; }
    au.addEventListener("play", mark); au.addEventListener("pause", mark); au.addEventListener("ended", mark);
    au.addEventListener("timeupdate", onTime);
    au.addEventListener("loadedmetadata", function () { au.playbackRate = rate; });
    task.observers.push({ disconnect: function () {
      au.pause();
      au.removeEventListener("play", mark); au.removeEventListener("pause", mark); au.removeEventListener("ended", mark);
      au.removeEventListener("timeupdate", onTime);
      bar.remove();
      document.body.classList.remove("has-listen");
    } });
  }
  // 解説PDFの「放送台本（No.N）」（なければ見出しの「No.N」）の横に ▶ を置く
  function addListenMarks(task, list) {
    var byNo = {};
    list.forEach(function (x, i) { byNo[x.no] = i; });
    var done = {};
    var pages = task.pages.slice(0, 14);
    var chain = Promise.resolve();
    var found = [];
    pages.forEach(function (p) {
      chain = chain.then(function () {
        if (task.cancelled) return;
        return p.page.getTextContent().then(function (tc) {
          var vp = p.page.getViewport({ scale: 1 });
          tc.items.forEach(function (it) {
            var str = it.str || "";
            var m = str.match(/放送(?:台本|文)[^0-9]{0,6}No\.?\s*([0-9]+)/) || str.match(/^\s*No\.?\s*([0-9]+)\s*$/);
            if (!m || byNo[m[1]] === undefined) return;
            var pt = vp.convertToViewportPoint(it.transform[4], it.transform[5]);
            var h = Math.abs(it.transform[3]) || it.height || 10;
            found.push({ p: p, no: m[1], strong: /放送/.test(str), x: (pt[0] + it.width) / vp.width, y: (pt[1] - h) / vp.height, h: h / vp.height });
          });
        });
      });
    });
    chain.then(function () {
      if (task.cancelled) return;
      var useStrong = found.some(function (f) { return f.strong; });
      found.forEach(function (f) {
        if (useStrong && !f.strong) return;
        if (done[f.no]) return;
        done[f.no] = true;
        var b = document.createElement("button");
        b.type = "button";
        b.className = "listen-mark";
        b.setAttribute("data-i", String(byNo[f.no]));
        b.setAttribute("aria-label", "No." + f.no + " の音声を流す");
        b.innerHTML = '<span class="lb-ic" aria-hidden="true">▶</span>音声';
        b.style.left = (f.x * 100) + "%";
        b.style.top = ((f.y + f.h / 2) * 100) + "%";
        b.addEventListener("click", function () { if (task.playListen) task.playListen(byNo[f.no]); });
        f.p.box.appendChild(b);
      });
    }).catch(function () {});
  }

  /* ---------- 問題 ⇔ 解説：同じ小問（なければ同じ大問）の所へ ----------
     「PDF名.daimon.json」の pages（各ページの大問）と marks（[ページ, 上からの位置, 大問, 小問]。小問0は大問の始まり）を使う。
     marks は tools/make_shomon_map.py で作る（先生の指示：2026-12-09 見ていた問題と同じ問題の解説へ）。
     どちらもないときは1ページ目から。 */
  var daimonCache = {};
  function loadDaimon(url) {
    var m = resolveMaterial(url);
    if (!m || m.type !== "pdf") return Promise.resolve(null);
    var j = m.src.replace(/\.pdf$/i, ".daimon.json");
    if (!daimonCache[j]) {
      daimonCache[j] = fetch(j, { cache: "no-cache" })
        .then(function (res) { return res.ok ? res.json() : null; })
        .then(function (d) {
          if (!d) return null;
          var pages = d.pages && d.pages.length ? d.pages : null;
          var marks = d.marks && d.marks.length ? d.marks : null;
          var nav = d.nav && d.nav.length ? d.nav : null;
          return pages || marks || nav ? { pages: pages, marks: marks, nav: nav, btn: d.btn || null } : null;
        })
        .catch(function () { return null; });
    }
    return daimonCache[j];
  }
  // 見ている所（ページと上からの位置）の大問・小問
  function whereAt(mp, pos) {
    if (!mp || !pos || !pos.page) return null;
    if (mp.marks) {
      var hit = null;
      mp.marks.forEach(function (m) {
        if (m[0] < pos.page || (m[0] === pos.page && m[1] <= pos.y + 0.01)) hit = m;
      });
      if (hit) {
        // 前のページの終わりですでに先の大問に進んでいる（その大問の印が読めなかった）ときは、大問だけ使う
        var prev = mp.pages && pos.page >= 2 ? mp.pages[pos.page - 2] : 0;
        if (hit[0] < pos.page && prev > hit[2]) return { d: prev, s: 0 };
        return { d: hit[2], s: hit[3] };
      }
    }
    var d = mp.pages ? mp.pages[pos.page - 1] : 0;
    return d ? { d: d, s: 0 } : null;
  }
  // 行き先の PDF で、その大問・小問の所 {page, y}
  function placeOf(mp, w) {
    if (!mp || !w) return null;
    if (mp.marks) {
      var i, m, first = null, start = null;
      for (i = 0; i < mp.marks.length; i++) {
        m = mp.marks[i];
        if (m[2] !== w.d) continue;
        if (w.s && m[3] === w.s) return { page: m[0], y: m[1] };
        if (!m[3] && !start) start = m;
        if (!first) first = m;
      }
      m = start || first;
      if (m) return { page: m[0], y: m[1] };
    }
    if (mp.pages) {
      for (i = 0; i < mp.pages.length; i++) if (mp.pages[i] === w.d) return { page: i + 1, y: 0 };
      for (i = 0; i < mp.pages.length; i++) if (mp.pages[i] > w.d) return { page: i + 1, y: 0 };
    }
    return null;
  }
  function jumpTarget(from, pos, to, fromListening) {
    if (!to || !/\.pdf$/i.test(to.url || "")) return Promise.resolve(null);
    return Promise.all([from ? loadDaimon(from.url) : Promise.resolve(null), loadDaimon(to.url)]).then(function (mp) {
      if (!mp[1]) return null;
      var w = fromListening ? { d: fromListening, s: 0 } : whereAt(mp[0], pos);   // リスニングは大問1、1問ずつ学習は大問3
      return placeOf(mp[1], w);
    });
  }
  // いま見ている所：ページ番号と、ページの上から何割の所か（currentPageNum と同じ線で）
  function currentPos(task) {
    var n = currentPageNum(task);
    var p = task.pages.filter(function (x) { return x.num === n; })[0];
    if (!p) return { page: n, y: 0 };
    var tools = document.querySelector(".viewer-tools");
    var top = tools ? tools.getBoundingClientRect().bottom : 0;
    var line = top + (window.innerHeight - top) / 3;
    var rc = p.box.getBoundingClientRect();
    var y = rc.height ? (line - rc.top) / rc.height : 0;
    return { page: n, y: Math.max(0, Math.min(1, y)) };
  }
  // いま画面で見ているページ（道具の帯の下、画面の上から1/3あたりにあるページ）
  function currentPageNum(task) {
    var tools = document.querySelector(".viewer-tools");
    var top = tools ? tools.getBoundingClientRect().bottom : 0;
    var y = top + (window.innerHeight - top) / 3;
    var best = task.pages[0], bd = Infinity;
    task.pages.forEach(function (p) {
      var rc = p.box.getBoundingClientRect();
      var dist = y < rc.top ? rc.top - y : y > rc.bottom ? y - rc.bottom : 0;
      if (dist < bd) { bd = dist; best = p; }
    });
    return best ? best.num : 1;
  }

  /* ---------- 大問・番号へジャンプ（先生の指示：2026-12-10） ----------
     公立入試対策・私立入試対策の 問題／解説／やさしい解説 の画面で、［問題｜解説｜やさしい解説］の下に
     「大問・番号へジャンプ」のボタンを出す。押すと大問ごとに (1)(2)… のボタンがならび、選ぶとその問題の所へ動く。
     「PDF名.daimon.json」の nav（[ページ, 上からの位置, 大問, 小問, ボタンの字]。小問0は大問の始まり）を使う。
     nav は tools/make_nav_map.py で作る。nav がない教材は marks、それもなければ pages（大問だけ）で出す。 */
  var NAV_SUBJECTS = ["公立入試対策", "私立入試対策"];
  function navJumpHTML(r) {
    if (!r || NAV_SUBJECTS.indexOf(r.subject) < 0) return "";
    return '<div class="set-row nav-row" id="navRow" hidden>' +
      '<button type="button" class="nav-open" id="navOpen" aria-expanded="false" aria-controls="navPanel">' +
      '<span class="nav-open-t">大問・番号<i style="font-style:normal">へジャンプ</i></span><span class="nav-now" id="navNow"></span>' +
      '<span class="nav-caret" aria-hidden="true">▾</span></button>' +
      '<button type="button" class="ura-open" id="uraOpen" aria-expanded="false" aria-controls="uraPanel" hidden></button></div>' +
      '<div class="nav-panel" id="navPanel" hidden></div><div class="nav-panel" id="uraPanel" hidden></div>';
  }
  /* 解説・やさしい解説の［⚡裏技］（先生の指示：2026-12-28）：その年度の解説に入っている裏技の一覧（むずかしさ順）。選ぶとその裏技のページへ。
     nav の裏技の行（小問 900〜）の [.., 名前, むずかしさ] を使う（tools/urawaza/ura_label.py）。いちばん下から、その学校の裏技集も開ける */
  function uraFolderURL(r) {
    var top = String((r.unit && r.unit.folder && r.unit.folder.path) || "").split("/")[0];
    var fo = r.subject === "公立入試対策" ? "裏技集" : top + "/数学の裏技";
    return "?subject=" + encodeURIComponent(r.subject) + "&folder=" + encodeURIComponent(fo) + "&unit=" + encodeURIComponent("過去問で使える裏技");
  }
  function setupUra(mp, r, groups, jumpTo) {
    var btn = document.getElementById("uraOpen"), panel = document.getElementById("uraPanel");
    if (!btn || !panel) return null;
    var list = ((mp && mp.nav) || []).filter(function (m) { return m[3] >= 900 && m[5]; });
    if (!list.length) return null;
    var names = Object.keys(URA_LEVELS), html = '<p class="ura-lead">この解説に入っている裏技</p>';
    names.forEach(function (nm) {
      var lv = URA_LEVELS[nm][0], a = list.filter(function (m) { return m[6] === lv; });
      if (!a.length) return;
      html += '<h3 class="ura-level lv' + lv + '"><b>' + esc(nm) + "</b><span>" + esc(URA_LEVELS[nm][1]) + "</span></h3>" + a.map(function (m) {
        return '<button type="button" class="ura-item" data-u="' + list.indexOf(m) + '"><b>' + esc((groups.filter(function (g) { return g.d === m[2]; })[0] || { label: "大問" + m[2] }).label) + " " + esc(String(m[4]).replace(/^⚡|の裏技$/g, "")) + "</b><span>" + esc(m[5]) + '</span><i aria-hidden="true">›</i></button>';
      }).join("");
    });
    panel.innerHTML = html + '<a class="ura-all" href="' + esc(uraFolderURL(r)) + '">裏技集をひらく（全部の年度）</a>';
    btn.innerHTML = '<span aria-hidden="true">⚡</span>裏技<small>' + list.length + "</small>";
    btn.setAttribute("aria-label", "この解説に入っている裏技 " + list.length + "こ");
    btn.hidden = false;
    function setOpen(on) { panel.hidden = !on; btn.setAttribute("aria-expanded", String(on)); }
    btn.addEventListener("click", function () { setOpen(panel.hidden); });
    panel.addEventListener("click", function (e) {
      var b = e.target.closest("[data-u]");
      if (b) { setOpen(false); jumpTo(list[Number(b.getAttribute("data-u"))]); }
    });
    return { close: function () { setOpen(false); }, has: function (t) { return panel.contains(t) || btn.contains(t); } };
  }
  // 大問ごとにまとめる：[{d, label, page, y, items:[{s, label, page, y}]}]
  function navModel(mp) {
    if (!mp) return null;
    var src = mp.nav || mp.marks, groups = [], by = {};
    function group(d, label) {
      if (!by[d]) { by[d] = { d: d, label: label || "大問" + d, page: 0, y: 0, items: [] }; groups.push(by[d]); }
      else if (label && !by[d].named) by[d].label = label;
      if (label) by[d].named = true;
      return by[d];
    }
    if (src) {
      src.forEach(function (m) {
        var g = group(m[2], m[3] ? "" : m[4]);
        if (!m[3]) { if (!g.page) { g.page = m[0]; g.y = m[1]; } return; }
        if (!g.page) { g.page = m[0]; g.y = m[1]; }
        if (g.items.some(function (x) { return x.s === m[3]; })) return;
        g.items.push({ s: m[3], label: m[4] || "(" + m[3] + ")", page: m[0], y: m[1] });
      });
    } else if (mp.pages) {
      mp.pages.forEach(function (d, i) {
        if (d && !by[d]) { var g = group(d, ""); g.page = i + 1; g.y = 0; }
      });
    }
    groups = groups.filter(function (g) { return g.page; });
    return groups.length >= 2 || (groups.length === 1 && groups[0].items.length >= 2) ? groups : null;
  }
  function setupNavJump(task, r) {
    var row = document.getElementById("navRow"), panel = document.getElementById("navPanel");
    if (!row || !panel || !r || !r.topic) return Promise.resolve();
    return loadDaimon(r.topic.url).then(function (mp) {
      var groups = navModel(mp);
      if (task.cancelled || !groups) return;
      var flat = [];   // 上から順の一覧（いま見ている所をさがす）
      groups.forEach(function (g, gi) {
        flat.push({ gi: gi, si: -1, page: g.page, y: g.y });
        g.items.forEach(function (it, si) { flat.push({ gi: gi, si: si, page: it.page, y: it.y }); });
      });
      flat.sort(function (a, b) { return a.page - b.page || a.y - b.y; });
      panel.innerHTML = groups.map(function (g, gi) {
        return '<div class="nav-group"><button type="button" class="nav-d" data-g="' + gi + '" data-s="-1">' + esc(g.label) + "</button>" +
          (g.items.length ? '<div class="nav-items">' + g.items.map(function (it, si) {
            return '<button type="button" class="nav-s" data-g="' + gi + '" data-s="' + si + '">' + esc(it.label) + "</button>";
          }).join("") + "</div>" : "") + "</div>";
      }).join("");
      row.hidden = false;
      var openBtn = document.getElementById("navOpen"), now = document.getElementById("navNow");
      var hold = null;   // 選んだ直後は、少し動かすまでその番号を表示
      function name(gi, si) {
        var g = groups[gi];
        return g.label + (si >= 0 ? " " + g.items[si].label : "");
      }
      function setOpen(on) {
        panel.hidden = !on;
        openBtn.setAttribute("aria-expanded", String(on));
        if (on) {
          var cur = panel.querySelector(".is-now");
          if (cur && cur.scrollIntoView) cur.scrollIntoView({ block: "nearest" });
        }
      }
      function linePos() {
        // 道具の帯のすぐ下の線で「いま見ている所」を決める（ジャンプした問題がそのまま「いま」になる）
        var tools = document.querySelector(".viewer-tools");
        var line = (tools ? tools.getBoundingClientRect().bottom : 0) + 16;
        var best = null;
        task.pages.forEach(function (p) {
          var rc = p.box.getBoundingClientRect();
          if (rc.top <= line && rc.height) best = { page: p.num, y: Math.min(1, (line - rc.top) / rc.height) };
        });
        return best;
      }
      function show() {
        var hit = null;
        if (hold && Math.abs(window.scrollY - hold.y) < 30) hit = hold;
        else {
          hold = null;
          var pos = linePos();
          if (pos) flat.forEach(function (f) {
            if (f.page < pos.page || (f.page === pos.page && f.y <= pos.y + 0.005)) {
              // 同じ位置に並ぶ番号（縦書きの国語など）は、はじめの番号
              if (!hit || f.page !== hit.page || f.y !== hit.y) hit = f;
            }
          });
        }
        now.textContent = hit ? name(hit.gi, hit.si) : "";
        panel.querySelectorAll(".is-now").forEach(function (b) { b.classList.remove("is-now"); });
        if (hit) {
          var b = panel.querySelector('[data-g="' + hit.gi + '"][data-s="' + hit.si + '"]');
          if (b) b.classList.add("is-now");
          if (hit.si >= 0) { b = panel.querySelector('.nav-d[data-g="' + hit.gi + '"]'); if (b) b.classList.add("is-now"); }
        }
      }
      function jump(gi, si) {
        var g = groups[gi], at = si >= 0 ? g.items[si] : g;
        var p = task.pages.filter(function (x) { return x.num === at.page; })[0];
        setOpen(false);
        if (!p) return;
        var tools = document.querySelector(".viewer-tools");
        var off = (tools ? tools.getBoundingClientRect().bottom : 0) + 8;
        var rc = p.box.getBoundingClientRect();
        var to = Math.max(0, Math.round(rc.top + rc.height * at.y + window.scrollY - off));
        window.scrollTo(0, to);
        // ページの終わりで下まで動けないときも、選んだ番号を表示
        hold = { gi: gi, si: si, y: window.scrollY };
        show();
      }
      var ura = setupUra(mp, r, groups, function (m) {
        groups.forEach(function (g, gi) { if (g.d === m[2]) g.items.forEach(function (it, si) { if (it.s === m[3]) jump(gi, si); }); });
      });
      openBtn.addEventListener("click", function () { if (ura) ura.close(); setOpen(panel.hidden); });
      panel.addEventListener("click", function (e) {
        var b = e.target.closest("[data-g]");
        if (b) jump(Number(b.getAttribute("data-g")), Number(b.getAttribute("data-s")));
      });
      function outside(e) {
        if (!panel.hidden && !panel.contains(e.target) && !openBtn.contains(e.target)) setOpen(false);
        if (ura && !ura.has(e.target)) ura.close();
      }
      function esc2(e) { if (e.key === "Escape") { setOpen(false); if (ura) ura.close(); } }
      var raf = 0;
      function onScroll() {
        if (raf) return;
        raf = requestAnimationFrame(function () { raf = 0; if (!task.cancelled) show(); });
      }
      document.addEventListener("pointerdown", outside, true);
      document.addEventListener("keydown", esc2);
      window.addEventListener("scroll", onScroll, { passive: true });
      task.observers.push({ disconnect: function () {
        document.removeEventListener("pointerdown", outside, true);
        document.removeEventListener("keydown", esc2);
        window.removeEventListener("scroll", onScroll);
      } });
      show();
    }).catch(function () {});
  }

  /* ---------------- 理科：まとめ／A問題／B問題 の切りかえとダウンロード ---------------- */
  // PDFと同じ名前の .sets.json があるときだけ「まとめ／A問題／B問題」のボタンが出ます（tools/split_rika.py で作成）
  // "print": false のセットは印刷ボタンを出しません（B問題・C問題も印刷できるようにした：先生の指示 2026-12-28。今は使っていない）
  function loadSets(m) {
    var url = m.src.replace(/\.pdf$/i, ".sets.json");
    if (url === m.src) return Promise.resolve(null);
    return fetch(url, { cache: "no-cache" })
      .then(function (res) { return res.ok ? res.json() : null; })
      .then(function (j) { return j && j.sets && j.sets.length ? j.sets : null; })
      .catch(function () { return null; });
  }

  /* ---------- 1冊の中の 問題 ⇔ 解説（先生の指示：2026-12-24 問題のページは解説とリンクして見くらべる） ----------
     .sets.json で、解説のセットに "of": "問題のセットの key" があると、［問題｜解説］と番号（問1〜）のボタンが出る。
     切りかえると、見ていた番号と同じ番号の所が開く。位置は、分けたPDFと同じ名前の .daimon.json（marks・nav）。 */
  function setupSetQa(task, sets, set, w, choose) {
    var row = document.getElementById("sqRow");
    if (!row || !task) return;
    var q = set && sets.filter(function (x) { return x.key === (set.of || set.key); })[0];
    var a = q && sets.filter(function (x) { return x.of === q.key; })[0];
    row.hidden = !a;
    row.innerHTML = "";
    if (!a) return;
    row.innerHTML = '<div class="set-tabs sq-tabs" role="tablist" aria-label="問題と解説の切りかえ">' +
      [[q, "問題"], [a, "解説"]].map(function (x) {
        return '<button type="button" role="tab" data-sq="' + esc(x[0].key) + '" aria-selected="' + (x[0] === set) + '">' + x[1] + "</button>";
      }).join("") + '</div><div class="sq-nums" role="group" aria-label="番号をえらぶ"></div>';
    var nums = row.querySelector(".sq-nums"), map = null;
    row.querySelector(".sq-tabs").addEventListener("click", function (e) {
      var b = e.target.closest("[data-sq]");
      if (!b || b.getAttribute("data-sq") === set.key) return;
      choose(b.getAttribute("data-sq"), true, map ? smartWhere(task, map) : w);
    });
    function show() {
      if (task.smartHold && Math.abs(window.scrollY - task.smartHold.y) >= 40) task.smartHold = null;   // 自分で動かしたら、見ている所で決める
      var now = smartWhere(task, map);
      nums.querySelectorAll("button").forEach(function (b) {
        var on = !!now && Number(b.getAttribute("data-s")) === now.s && Number(b.getAttribute("data-d")) === now.d;
        b.classList.toggle("is-now", on);
        if (on) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current");
      });
    }
    function land(to) {
      var at = placeOf(map, to), p = at && task.pages.filter(function (x) { return x.num === at.page; })[0];
      if (!p) return;
      var tools = document.querySelector(".viewer-tools"), rc = p.box.getBoundingClientRect();
      window.scrollTo(0, Math.max(0, Math.round(rc.top + rc.height * at.y + window.scrollY - (tools ? tools.getBoundingClientRect().bottom : 0) - 8)));
      task.smartHold = { w: to, y: window.scrollY };   // ページの終わりで動けないときも、選んだ番号を覚える
      var end = 0.955;
      map.marks.forEach(function (m) { if (m[0] === at.page && m[1] > at.y + 0.005 && m[1] < end) end = m[1]; });
      p.box.querySelectorAll(".sw-flash").forEach(function (x) { x.remove(); });
      var f = document.createElement("div");
      f.className = "sw-flash"; f.style.top = at.y * 100 + "%"; f.style.height = (end - at.y) * 100 + "%";
      p.box.appendChild(f); setTimeout(function () { f.remove(); }, 1600);
      show();
    }
    task.setQaReady = function () {
      loadDaimon("materials/" + set.file).then(function (mp) {
        if (task.cancelled || !mp || !mp.marks) return;
        map = mp;
        nums.innerHTML = (mp.nav || []).filter(function (m) { return m[3]; }).map(function (m) {
          return '<button type="button" data-d="' + m[2] + '" data-s="' + m[3] + '" aria-label="' + esc(m[4]) + 'へ">' + esc(m[4]) + "</button>";
        }).join("");
        nums.addEventListener("click", function (e) {
          var b = e.target.closest("[data-s]");
          if (b) land({ d: Number(b.getAttribute("data-d")), s: Number(b.getAttribute("data-s")) });
        });
        var raf = 0;
        function onScroll() { if (!raf) raf = requestAnimationFrame(function () { raf = 0; if (!task.cancelled) show(); }); }
        window.addEventListener("scroll", onScroll, { passive: true });
        task.observers.push({ disconnect: function () { window.removeEventListener("scroll", onScroll); } });
        requestAnimationFrame(function () { if (task.cancelled) return; if (w) land(w); else show(); });
      });
    };
  }

  function dlName(title, setName) {
    var t = String(title || "教材").replace(/[\\/:*?"<>|]/g, "・").trim();
    return "Gトレ_" + t + (setName ? "（" + setName + "）" : "") + ".pdf";
  }

  var DL_ICON_SVG = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' +
    '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>';

  function sizeDriveFrame() {
    var f = view.querySelector(".drive-frame");
    if (!f) return;
    var top = f.getBoundingClientRect().top + window.scrollY;
    f.style.height = Math.max(420, window.innerHeight - top) + "px";
  }

  function stopPdf() {
    clearPrintArea();
    var ps = document.getElementById("printSheet");
    if (ps) { ps.remove(); document.body.classList.remove("has-sheet"); }
    document.body.classList.remove("has-quiz"); document.body.classList.remove("quiz-many");
    if (currentPdfTask) { currentPdfTask.cancelled = true; currentPdfTask.cleanup(); currentPdfTask = null; }
  }

  function openPdf(m, label, r) {
    var task = { cancelled: false, observers: [], doc: null, zoom: 1, pages: [], cleanup: function () {
      if (task.ink) task.ink.destroy();   // 書きこみはここで消える（どこにも保存しない）
      task.observers.forEach(function (o) { o.disconnect(); });
      window.removeEventListener("resize", task.onResize);
      if (task.doc) task.doc.destroy();
    } };
    task.material = m;
    currentPdfTask = task;
    var msg = document.getElementById("pdfMsg");
    var stack = document.getElementById("pdfStack");
    var info = document.getElementById("pgInfo");

    function fail(text) {
      if (task.cancelled) return;
      msg.innerHTML = '<p class="notice error">' + text + '</p><a class="big-link" href="' + esc(m.open) + '" target="_blank" rel="noopener">PDFをそのまま開く</a>';
    }

    if (!window.pdfjsLib) { fail("PDFを表示する部品が読みこめませんでした。"); return; }
    pdfjsLib.GlobalWorkerOptions.workerSrc = "vendor/pdfjs/pdf.worker.min.js";

    (m.bundle ? loadBundleDoc(task, m.bundle, msg) : fetch(m.src).then(function (res) {
      // 開いたままの画面で、教材が差しかえられて古いPDFが消えていたら、一覧を読みなおすため1回だけ画面を再読みこみ（2026-12-05）
      if (res.status === 404) {
        var key = "gtore-reload-" + m.src;
        if (!sessionStorage.getItem(key)) { sessionStorage.setItem(key, "1"); location.reload(); return new Promise(function () {}); }
      }
      if (!res.ok) throw new Error(res.status === 404
        ? "PDFファイルが見つかりません。\n（" + decodeURI(m.src) + "）\nファイル名と materials.json のURLが同じか確認してください。"
        : "PDFが読みこめませんでした（" + res.status + "）");
      return res.arrayBuffer();
    }).then(function (buf) {
      if (task.cancelled) return;
      task.bytes = buf.slice(0);   // 書きこみ付きPDFを作るときに使う元のPDF
      return pdfjsLib.getDocument({
        data: buf,
        cMapUrl: "vendor/pdfjs/cmaps/",
        cMapPacked: true,
        standardFontDataUrl: "vendor/pdfjs/standard_fonts/"
      }).promise;
    })).then(function (doc) {
      if (!doc || task.cancelled) { if (doc) doc.destroy(); return; }
      task.doc = doc;
      msg.remove();
      var pb = document.getElementById("printBtn");
      if (pb) pb.disabled = !!m.noPrint;
      return setupPages(task, doc, stack, info, label).then(function () {
        setupInk(task);
        if (m.bundle) return setupMatome(task, r, m.bundle);
        return isSmart(r) ? setupSmart(task, r) : setupNavJump(task, r);
      }).then(function () {
        if (task.cancelled) return;
        if (m.bundle) {   // まとめて見る：切りかえ先の単元・番号へ
          if (task.matomeLand) requestAnimationFrame(function () { requestAnimationFrame(function () { if (!task.cancelled) task.matomeLand(); }); });
          return;
        }
        setupInQaFor(task, m);   // 1冊の中の［問題｜解説］（.qa.json があるGトレ教材）
        jumpToPageParam(task);
        if (task.setQaReady) task.setQaReady();
        if (task.smartLand) requestAnimationFrame(function () { requestAnimationFrame(task.smartLand); });
        if (r) setupListenBar(task, r);
        return initQuiz(task, m);
      });
    }).catch(function (e) {
      fail(esc(e && e.message ? e.message : "PDFが読みこめませんでした。"));
    });
  }

  function setupPages(task, doc, stack, info, label) {
    var n = doc.numPages;
    var visible = new Set();
    var chain = Promise.resolve();
    for (var i = 1; i <= n; i++) {
      (function (num) {
        chain = chain.then(function () { return doc.getPage(num); }).then(function (page) {
          if (task.cancelled) return;
          var vp = page.getViewport({ scale: 1 });
          var box = document.createElement("div");
          box.className = "pdf-page";
          box.style.aspectRatio = vp.width + " / " + vp.height;
          stack.appendChild(box);
          task.pages.push({ num: num, page: page, box: box, canvas: null, renderedWidth: 0, rendering: null });
        });
      })(i);
    }
    return chain.then(function () {
      if (task.cancelled) return;
      applyZoom(task, stack);

      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          var p = task.pages.find(function (x) { return x.box === en.target; });
          if (!p) return;
          if (en.isIntersecting) { visible.add(p); renderPage(task, p); } else visible.delete(p);
        });
        showPg();
      }, { rootMargin: "600px 0px" });
      // ページ番号表示（いま見ているページ）
      var pgRaf = 0;
      function showPg() {
        if (pgRaf) return;
        pgRaf = requestAnimationFrame(function () {
          pgRaf = 0;
          if (task.cancelled || !task.pages.length) return;
          info.textContent = currentPageNum(task) + " / " + n + " ページ";
        });
      }
      window.addEventListener("scroll", showPg, { passive: true });
      task.observers.push({ disconnect: function () { window.removeEventListener("scroll", showPg); } });
      task.pages.forEach(function (p) { io.observe(p.box); });
      task.observers.push(io);

      var zoomTimer;
      function rerender() {
        clearTimeout(zoomTimer);
        zoomTimer = setTimeout(function () { visible.forEach(function (p) { renderPage(task, p); }); }, 150);
      }
      // －で縮小・＋で拡大。見ている所（画面のまん中）を中心に大きさを変える（2026-12-08 タブレットで見ている所がずれないように）
      // cx, cy を指定すると、その点（2本指のまん中）を中心に大きさを変える（ペンで書くときのピンチ：2026-12-09）
      function zoomTo(z, px, py) {
        z = Math.max(0.5, Math.min(3, Math.round(z * 100) / 100));
        if (z === task.zoom) return;
        var wrap = stack.parentElement;
        var tools = document.querySelector(".viewer-tools");
        var top = tools ? tools.getBoundingClientRect().bottom : 0;
        var sr = stack.getBoundingClientRect();
        var cx = px != null ? px : Math.min(window.innerWidth, wrap.getBoundingClientRect().right) / 2;
        var cy = py != null ? py : top + (window.innerHeight - top) / 2;
        var fx = sr.width ? (cx - sr.left) / sr.width : 0.5;
        var fy = sr.height ? (cy - sr.top) / sr.height : 0;
        task.zoom = z;
        applyZoom(task, stack);
        var nr = stack.getBoundingClientRect();
        window.scrollTo(0, window.scrollY + (nr.top + fy * nr.height) - cy);
        wrap.scrollLeft += (nr.left + fx * nr.width) - cx;
        rerender();
      }
      task.zoomTo = zoomTo;
      // ピンチの確定（2026-12-10）：教材の割合 (fx, fy) の点が画面の (cx, cy) に来るように、大きさを z にする
      task.pinchCommit = function (z, fx, fy, cx, cy) {
        z = Math.max(0.5, Math.min(3, Math.round(z * 100) / 100));
        var wrap = stack.parentElement;
        if (z !== task.zoom) { task.zoom = z; applyZoom(task, stack); rerender(); }
        var nr = stack.getBoundingClientRect();
        window.scrollTo(0, Math.max(0, window.scrollY + (nr.top + fy * nr.height) - cy));
        wrap.scrollLeft += (nr.left + fx * nr.width) - cx;
      };
      document.getElementById("zoomIn").addEventListener("click", function () { zoomTo(task.zoom + 0.25); });
      document.getElementById("zoomOut").addEventListener("click", function () { zoomTo(task.zoom - 0.25); });
      task.onResize = function () { applyZoom(task, stack); rerender(); };
      window.addEventListener("resize", task.onResize);
      if (!task.pages.length) info.textContent = "";
    });
  }


  /* ---------------- ○×チェック（確認問題 → 解説 → チェックテスト） ----------------
     PDFと同じ名前の .json（位置データ）があるときだけ動きます。
     ・確認問題の下の表をタップして ○ × をつける
     ・×の単元の解説に色がつく → 読み終えたらチェックテストへ → ×の番号の問題に色がつく
     ・記録はこのスマホの中だけに残ります（ログイン・サーバーなし）            */
  var CIRC = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫";

  function loadQuizState(key) {
    try {
      var v = JSON.parse(localStorage.getItem(key) || "null");
      if (v && v.marks) return v;
    } catch (e) {}
    return { marks: {}, phase: "mark" };
  }
  function saveQuizState(q) {
    try { localStorage.setItem(q.key, JSON.stringify(q.st)); } catch (e) {}
  }

  function initQuiz(task, m) {
    var url = m.src.replace(/\.pdf$/i, ".json");
    if (url === m.src) return;
    return fetch(url, { cache: "no-cache" }).then(function (res) {
      return res.ok ? res.json() : null;
    }).then(function (cfg) {
      if (!cfg || task.cancelled || !cfg.questions || !cfg.questions.length) return;
      task.quiz = { cfg: cfg, key: "gtore-quiz:" + m.src, st: null, resetArmed: false };
      task.quiz.st = loadQuizState(task.quiz.key);
      document.body.classList.add("has-quiz");
      buildQuizBar(task);
      refreshQuiz(task);
    }).catch(function () {});
  }

  function quizWrong(q) {
    return q.cfg.questions.filter(function (x) { return q.st.marks[x.n] === "x"; });
  }

  function placeRect(el, r) {
    el.style.left = (r.x * 100) + "%";
    el.style.top = (r.y * 100) + "%";
    el.style.width = (r.w * 100) + "%";
    el.style.height = (r.h * 100) + "%";
  }

  function mkEl(cls, text) {
    var d = document.createElement("div");
    d.className = cls;
    if (text) d.textContent = text;
    return d;
  }

  function renderQuizLayers(task) {
    var q = task.quiz, cfg = q.cfg, st = q.st;
    var wrong = quizWrong(q);
    var wrongUnits = {};
    wrong.forEach(function (x) { (wrongUnits[x.unit] = wrongUnits[x.unit] || []).push(x); });

    task.pages.forEach(function (p) {
      var old = p.box.querySelector(".quiz-layer");
      if (old) old.remove();
      var layer = mkEl("quiz-layer");
      var any = false;

      // 確認問題の表：○×のマス
      if (p.num === cfg.pages.quiz) {
        (cfg.cells || []).forEach(function (c) {
          var b = document.createElement("button");
          b.type = "button";
          b.className = "q-cell";
          b.setAttribute("aria-label", (cfg.mode === "hokushin" ? "問題" + c.n : "確認問題" + CIRC[c.n - 1]) + " " + ({ o: "○", x: "×" }[st.marks[c.n]] || "まだ"));
          placeRect(b, c);
          var mark = st.marks[c.n];
          if (mark) {
            var g = mkEl("q-glyph " + mark, mark === "o" ? "○" : "×");
            b.appendChild(g);
          }
          b.addEventListener("click", function () { cycleMark(task, c.n); });
          layer.appendChild(b);
          any = true;
        });
      }

      // 解説：×だった問題の単元に色をつける
      if (st.phase === "explain" || st.phase === "test") {
        (cfg.explain || []).forEach(function (e) {
          if (e.page !== p.num) return;
          // e.for：この解説を読むべき問題の番号（位置データに入っている）
          var hit = e.for ? wrong.filter(function (x) { return e.for.indexOf(x.n) !== -1; }) : (wrongUnits[e.unit] || []);
          if (!hit.length) return;
          var nums = hit.map(function (x) { return CIRC[x.n - 1]; }).join("");
          var area = mkEl("hl hl-area hl-explain");
          placeRect(area, e.area);
          var head = mkEl("hl hl-head hl-explain");
          placeRect(head, e.heading);
          head.appendChild(mkEl("hl-badge", "確認問題" + nums + "が × → ここを読もう"));
          layer.appendChild(area); layer.appendChild(head);
          any = true;
        });
      }

      // チェックテスト：×だった番号の問題に色をつける
      if (st.phase === "test") {
        (cfg.test || []).forEach(function (t) {
          if (t.page !== p.num || st.marks[t.n] !== "x") return;
          var box = mkEl("hl hl-area hl-test");
          placeRect(box, t.rect);
          box.appendChild(mkEl("hl-badge", "確認問題" + CIRC[t.n - 1] + "が ×"));
          layer.appendChild(box);
          any = true;
        });
      }

      if (any) p.box.appendChild(layer);
    });
  }

  function cycleMark(task, n) {
    var q = task.quiz, cur = q.st.marks[n];
    var next = !cur ? "o" : cur === "o" ? "x" : null;
    if (next) q.st.marks[n] = next; else delete q.st.marks[n];
    // ○×を変えたら、まず解説の段階からやり直し（色がずれないように）
    if (q.st.phase === "test") q.st.phase = "explain";
    if (q.cfg.mode === "hokushin") q.st.phase = "mark";
    if (!quizWrong(q).length) q.st.phase = "mark";
    q.resetArmed = false;
    saveQuizState(q);
    refreshQuiz(task);
  }

  function buildQuizBar(task) {
    var bar = document.createElement("div");
    bar.className = "quiz-bar";
    bar.id = "quizBar";
    bar.innerHTML = '<div class="qb-chips" id="qbChips"></div>' +
      '<div class="qb-row"><span class="qb-hint" id="qbHint"></span>' +
      '<button type="button" class="qb-reset" id="qbReset">やり直す</button></div>' +
      '<button type="button" class="qb-main" id="qbMain"></button>';
    view.appendChild(bar);
    document.getElementById("qbMain").addEventListener("click", function () {
      var act = task.quiz.action;
      if (act) act();
    });
    document.getElementById("qbReset").addEventListener("click", function () {
      var q = task.quiz;
      if (!q.resetArmed) {
        q.resetArmed = true;
        this.textContent = "ほんとうに消す？";
        setTimeout(function () {
          if (q.resetArmed) { q.resetArmed = false; var b = document.getElementById("qbReset"); if (b) b.textContent = "やり直す"; }
        }, 3000);
        return;
      }
      q.st = { marks: {}, phase: "mark" };
      q.resetArmed = false;
      saveQuizState(q);
      refreshQuiz(task);
      this.textContent = "やり直す";
    });
  }

  function refreshQuiz(task) {
    var q = task.quiz;
    renderQuizLayers(task);
    var chips = document.getElementById("qbChips");
    if (!chips) return;
    chips.innerHTML = "";
    chips.classList.toggle("many", q.cfg.questions.length > 12);
    document.body.classList.toggle("quiz-many", q.cfg.questions.length > 12);
    q.cfg.questions.forEach(function (x) {
      var b = document.createElement("button");
      b.type = "button";
      var mk = q.st.marks[x.n];
      b.className = "qc" + (mk ? " " + mk : "");
      b.innerHTML = '<span class="qc-n">' + esc(x.label || CIRC[x.n - 1] || x.n) + '</span><span class="qc-m">' + (mk === "o" ? "○" : mk === "x" ? "×" : "−") + "</span>";
      b.addEventListener("click", function () { cycleMark(task, x.n); });
      chips.appendChild(b);
    });

    var wrong = quizWrong(q);
    var marked = Object.keys(q.st.marks).length, total = q.cfg.questions.length;
    var hint = document.getElementById("qbHint"), main = document.getElementById("qbMain");
    var phase = q.st.phase;
    q.action = null;
    main.hidden = false;
    var panel = document.getElementById("qbPanel");
    if (panel) panel.remove();
    if (q.cfg.mode === "hokushin") {
      // 北辰チェックテスト：×の問題 → もどるGトレ教材を開く
      if (phase === "review" && wrong.length) {
        hint.textContent = "×の問題は、この教材にもどって復習しよう";
        buildReviewPanel(task, wrong);
        main.textContent = "‹ ○×にもどる";
        q.action = function () { q.st.phase = "mark"; saveQuizState(q); refreshQuiz(task); };
      } else if (wrong.length) {
        hint.textContent = "× が " + wrong.length + "問";
        main.textContent = "×の問題のGトレ教材を見る ›";
        q.action = function () { q.st.phase = "review"; saveQuizState(q); refreshQuiz(task); quizScrollTo("#qbPanel", q.cfg.pages.quiz, task); };
      } else if (marked === total) {
        hint.textContent = "ぜんぶ ○！ すごい";
        main.hidden = true;
      } else {
        hint.textContent = "答え合わせ表をタップして ○ × をつけよう（" + marked + "／" + total + "）";
        main.hidden = true;
      }
      return;
    }
    if (phase === "mark") {
      if (wrong.length) {
        hint.textContent = "× が " + wrong.length + "問";
        main.textContent = "×の解説を読む ›";
        q.action = function () { goExplain(task); };
      } else if (marked === total) {
        hint.textContent = "ぜんぶ ○！ すごい";
        main.textContent = "チェックテストへ ›";
        q.action = function () { goTest(task); };
      } else {
        // 記録表のない教材は、下の番号ボタンでつける
        var where = (q.cfg.cells && q.cfg.cells.length) ? "表" : "番号";
        hint.textContent = where + "をタップして ○ × をつけよう（" + marked + "／" + total + "）";
        main.hidden = true;
      }
    } else if (phase === "explain") {
      hint.textContent = "色のついた解説を読もう";
      main.textContent = "読み終えた → チェックテストへ ›";
      q.action = function () { goTest(task); };
    } else {
      hint.textContent = "色のついた問題を解こう";
      main.textContent = "‹ 解説にもどる";
      q.action = function () { goExplain(task); };
    }
  }

  // 北辰モード：×の問題を、もどるGトレ教材ごとにまとめて表示
  function buildReviewPanel(task, wrong) {
    var bar = document.getElementById("quizBar");
    if (!bar) return;
    var groups = [], map = {};
    wrong.forEach(function (x) {
      var k = (x.unit || "") + "|" + (x.topic || "");
      if (!map[k]) { map[k] = { unit: x.unit, topic: x.topic, qs: [] }; groups.push(map[k]); }
      map[k].qs.push(x.label || CIRC[x.n - 1] || x.n);
    });
    var panel = mkEl("qb-panel");
    panel.id = "qbPanel";
    groups.forEach(function (g) {
      var units = DATA["数学"] || [];
      var unit = findByName(units, g.unit, function (u) { return u.name; });
      var topic = null;
      if (unit) {
        var byCode = unit.topics.filter(function (t) { return norm(splitTopic(t.title).code) === norm(g.topic); });
        topic = byCode.length === 1 ? byCode[0] : findByName(unit.topics, g.topic, function (t) { return t.title; });
      }
      var b = document.createElement("button");
      b.type = "button";
      b.className = "qb-link" + (topic ? "" : " none");
      var title = topic ? topic.title : (g.unit + " " + g.topic);
      b.innerHTML = '<span class="qb-link-q">× ' + esc(g.qs.join("・")) + '</span>' +
        '<span class="qb-link-t">' + esc(title) + (topic ? " ›" : "（準備中）") + "</span>";
      if (topic) b.addEventListener("click", function () { go("数学", unit, topic); });
      panel.appendChild(b);
    });
    bar.insertBefore(panel, document.getElementById("qbMain"));
  }

  function quizScrollTo(sel, fallbackPageNum, task) {
    requestAnimationFrame(function () {
      var el = document.querySelector(sel);
      if (!el) {
        var pg = task.pages.filter(function (p) { return p.num === fallbackPageNum; })[0];
        el = pg && pg.box;
      }
      if (!el) return;
      var tools = document.querySelector(".viewer-tools");
      var off = (navBar.offsetHeight || 0) + (tools ? tools.offsetHeight : 0) + 10;
      window.scrollTo({ top: Math.max(0, el.getBoundingClientRect().top + window.scrollY - off), behavior: "smooth" });
    });
  }

  function goExplain(task) {
    var q = task.quiz;
    q.st.phase = "explain";
    saveQuizState(q);
    refreshQuiz(task);
    var first = (q.cfg.pages.explain || [])[0] || 1;
    quizScrollTo(".hl-explain", first, task);
  }
  function goTest(task) {
    var q = task.quiz;
    q.st.phase = quizWrong(q).length ? "test" : "mark";
    saveQuizState(q);
    refreshQuiz(task);
    quizScrollTo(".hl-test", q.cfg.pages.test, task);
  }

  /* ---------------- ペンで書きこみ（iPad の Apple Pencil・指・マウス） ----------------
     ・「書く」ボタンでオン／オフ。オンのときだけページに書ける。
     ・書きこみは教材ごとに、この機種のブラウザの中（IndexedDB）に残る。サーバーには送らない。
       次に同じ教材を開くと続きから書ける（生徒は1人1台の自分の機種：2026-12-04）。
       「全部消す」で消すと、残したものも消える。
     ・Apple Pencil で書き、指はスクロール（「指でも書く」をオンにすると指でも書ける）。
     ・座標はページの大きさに対する割合で持つので、＋－で大きさを変えてもずれない。      */
  var PEN_ICON_SVG = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
    '<path d="M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10L4 20z"/><path d="M13.5 7.5l3 3"/></svg>';
  var HAND_ICON_SVG = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
    '<path d="M12 3v18M3 12h18M12 3l-3 3M12 3l3 3M12 21l-3-3M12 21l3-3M3 12l3-3M3 12l3 3M21 12l-3-3M21 12l-3 3"/></svg>';
  var INK_COLORS = [
    { key: "k", name: "黒", c: "#1f2430" },
    { key: "r", name: "赤", c: "#dc2626" },
    { key: "b", name: "青", c: "#1d4ed8" },
    { key: "g", name: "緑", c: "#15803d" }
  ];
  var INK_SIZES = [{ key: "s", name: "細", w: 0.0018 }, { key: "m", name: "中", w: 0.0032 }, { key: "l", name: "太", w: 0.006 }];
  // 道具の選び方だけは画面をまたいで覚える（書いた中身は覚えない）
  var inkPrefs = { on: false, tool: "pen", color: "k", size: "m", finger: false, folded: false };

  // 道具は1行（はみ出したぶんは横にスクロール）。「しまう」でたたむと
  // 「動かす」「いま選んでいるペン」「戻す」「ひらく」だけの小さい列になる
  function inkBarHTML() {
    return '<div class="ink-bar" id="inkBar" hidden role="toolbar" aria-label="書きこみの道具">' +
      '<button type="button" class="ink-tool ink-text ink-fold" id="inkFold" aria-expanded="true"></button>' +
      '<button type="button" class="ink-tool ink-hand" data-tool="hand" aria-label="動かす（ペンでスクロール）">' + HAND_ICON_SVG + "<span>動かす</span></button>" +
      '<span class="ink-sep ink-opt"></span>' +
      INK_COLORS.map(function (x) {
        return '<button type="button" class="ink-tool ink-color ink-more" data-tool="pen" data-color="' + x.key + '" aria-label="ペン（' + x.name + '）">' +
          '<i style="background:' + x.c + '"></i></button>';
      }).join("") +
      '<button type="button" class="ink-tool ink-mark ink-more" data-tool="marker" aria-label="マーカー（黄色）"><i></i></button>' +
      '<button type="button" class="ink-tool ink-text ink-more" data-tool="eraser" aria-label="消しゴム（なぞった線を消す）">消す</button>' +
      '<span class="ink-sep ink-opt"></span>' +
      INK_SIZES.map(function (x) {
        return '<button type="button" class="ink-tool ink-size ink-opt" data-size="' + x.key + '" aria-label="線の太さ（' + x.name + '）">' + x.name + "</button>";
      }).join("") +
      '<span class="ink-sep ink-opt"></span>' +
      '<button type="button" class="ink-tool ink-text" id="inkUndo" aria-label="1つもどす">戻す</button>' +
      '<button type="button" class="ink-tool ink-text ink-save" id="inkSave" aria-label="書きこみ付きの教材を保存">保存</button>' +
      '<button type="button" class="ink-tool ink-text ink-clear ink-opt" id="inkClear" aria-label="書きこみを全部消す">全部消す</button>' +
      '<button type="button" class="ink-tool ink-text ink-finger ink-opt" id="inkFinger" aria-pressed="false" aria-label="指・タッチペンで書く（2本指でスクロール）">指・タッチペンで書く</button>' +
      "</div>";
  }

  // 「書く」をオンにしたとき、保存されないことを少しだけ表示する
  function inkToast(text) {
    var old = document.getElementById("inkToast");
    if (old) old.remove();
    var t = document.createElement("div");
    t.id = "inkToast";
    t.className = "ink-toast";
    t.setAttribute("role", "status");
    t.textContent = text || "書きこみはこの機種に残ります（次に開くと続きから）";
    document.body.appendChild(t);
    setTimeout(function () { t.classList.add("out"); }, 2600);
    setTimeout(function () { t.remove(); }, 3200);
  }

  function bindInkBar() {
    var btn = document.getElementById("inkBtn");
    var bar = document.getElementById("inkBar");
    if (!btn || !bar) return;
    btn.addEventListener("click", function () {
      inkPrefs.on = !inkPrefs.on;
      refreshInkBar();
      if (inkPrefs.on) inkToast();
    });
    bar.addEventListener("click", function (e) {
      var b = e.target.closest("button");
      if (!b) return;
      if (b.id === "inkUndo") { if (currentPdfTask && currentPdfTask.ink) currentPdfTask.ink.undo(); return; }
      if (b.id === "inkClear") {
        // まちがって消さないよう、2回押しで全部消す
        if (!b.classList.contains("armed")) {
          b.classList.add("armed"); b.textContent = "もう一度で消す";
          clearTimeout(b._t);
          b._t = setTimeout(function () { b.classList.remove("armed"); b.textContent = "全部消す"; }, 3000);
          return;
        }
        clearTimeout(b._t); b.classList.remove("armed"); b.textContent = "全部消す";
        if (currentPdfTask && currentPdfTask.ink) currentPdfTask.ink.clearAll();
        return;
      }
      if (b.id === "inkSave") { saveInkPdf(b); return; }
      if (b.id === "inkFold") { inkPrefs.folded = !inkPrefs.folded; refreshInkBar(); return; }
      if (b.id === "inkFinger") {
        inkPrefs.finger = !inkPrefs.finger;
        refreshInkBar();
        if (inkPrefs.finger) inkToast("1本で書く・2本指でスクロール");
        return;
      }
      if (b.hasAttribute("data-size")) { inkPrefs.size = b.getAttribute("data-size"); if (inkPrefs.tool === "eraser" || inkPrefs.tool === "hand") inkPrefs.tool = "pen"; refreshInkBar(); return; }
      if (b.hasAttribute("data-tool")) {
        inkPrefs.tool = b.getAttribute("data-tool");
        if (b.hasAttribute("data-color")) inkPrefs.color = b.getAttribute("data-color");
        refreshInkBar();
      }
    });
    refreshInkBar();
  }

  function refreshInkBar() {
    var btn = document.getElementById("inkBtn");
    var bar = document.getElementById("inkBar");
    if (!btn || !bar) return;
    btn.setAttribute("aria-pressed", String(inkPrefs.on));
    btn.classList.toggle("on", inkPrefs.on);
    bar.hidden = !inkPrefs.on;
    document.body.classList.toggle("ink-on", inkPrefs.on);
    // 「動かす」のときは書かない：ペンでも指でもスクロールでき、○×の表もタップできる
    document.body.classList.toggle("ink-hand", inkPrefs.on && inkPrefs.tool === "hand");
    document.body.classList.toggle("ink-finger-on", inkPrefs.on && inkPrefs.finger && inkPrefs.tool !== "hand");
    bar.querySelectorAll("[data-tool]").forEach(function (b) {
      var t = b.getAttribute("data-tool");
      var sel = t === inkPrefs.tool && (t !== "pen" || b.getAttribute("data-color") === inkPrefs.color);
      b.setAttribute("aria-pressed", String(sel));
    });
    bar.querySelectorAll("[data-size]").forEach(function (b) {
      b.setAttribute("aria-pressed", String(inkPrefs.tool !== "eraser" && inkPrefs.tool !== "hand" && b.getAttribute("data-size") === inkPrefs.size));
    });
    var f = document.getElementById("inkFinger");
    if (f) f.setAttribute("aria-pressed", String(inkPrefs.finger));
    bar.classList.toggle("folded", inkPrefs.folded);
    var fold = document.getElementById("inkFold");
    if (fold) {
      fold.textContent = inkPrefs.folded ? "ひらく" : "しまう";
      fold.setAttribute("aria-expanded", String(!inkPrefs.folded));
      fold.setAttribute("aria-label", inkPrefs.folded ? "道具をぜんぶ出す" : "道具を小さくしまう");
    }
  }

  // 書きこみをしまう場所（この機種のブラウザの中だけ。サーバーには送らない）
  var inkDbP = null;
  function inkStore(op, key, val) {
    if (!window.indexedDB) return Promise.resolve(null);
    if (!inkDbP) inkDbP = new Promise(function (ok, ng) {
      var rq = indexedDB.open("gtore-ink", 1);
      rq.onupgradeneeded = function () { rq.result.createObjectStore("ink"); };
      rq.onsuccess = function () { ok(rq.result); };
      rq.onerror = function () { ng(rq.error); };
    });
    return inkDbP.then(function (db) {
      return new Promise(function (ok) {
        var tx = db.transaction("ink", op === "get" ? "readonly" : "readwrite");
        var st = tx.objectStore("ink");
        var rq = op === "get" ? st.get(key) : op === "put" ? st.put(val, key) : st.delete(key);
        rq.onsuccess = function () { ok(op === "get" ? rq.result : true); };
        rq.onerror = function () { ok(null); };
      });
    }).catch(function () { inkDbP = null; return null; });
  }

  function setupInk(task) {
    if (task.cancelled || !task.pages.length) return;
    var pages = {};          // ページ番号 → { canvas, ctx, strokes: [] }
    var history = [];        // 戻す用 { type: "add"|"erase"|"clear", ... }
    var drawing = null;      // 書いている途中の線
    var frame = 0;
    var dirty = new Set();
    var ro = new ResizeObserver(function (ents) {
      ents.forEach(function (en) {
        var pg = pages[en.target.getAttribute("data-ink-page")];
        if (pg) { sizeCanvas(pg); dirty.add(pg); }
      });
      schedule();
    });

    task.pages.forEach(function (p) {
      var c = document.createElement("canvas");
      c.className = "ink-layer";
      c.setAttribute("aria-hidden", "true");
      c.setAttribute("data-ink-page", p.num);
      p.box.appendChild(c);
      var pg = { num: p.num, canvas: c, ctx: c.getContext("2d"), strokes: [], box: p.box };
      pages[p.num] = pg;
      sizeCanvas(pg);
      ro.observe(c);

      c.addEventListener("pointerdown", function (e) { down(pg, e); });
      c.addEventListener("pointermove", function (e) { move(pg, e); });
      c.addEventListener("pointerup", function (e) { up(pg, e); });
      c.addEventListener("pointercancel", function (e) { up(pg, e); });
    });
    // iPad の Safari：Apple Pencil で書くときはスクロールを止める（指のスクロールはそのまま）
    // 「指・タッチペンで書く」のときは、1本で書き、2本指でスクロール
    // 2本指のピンチはページのすき間で始めても効くよう、教材全体（#pdfPages）で受ける（2026-12-10）
    var stackEl = task.pages[0].box.parentElement;
    var wrapEl = stackEl.parentElement;
    wrapEl.addEventListener("touchstart", onTouch, { passive: false });
    wrapEl.addEventListener("touchmove", onTouch, { passive: false });
    wrapEl.addEventListener("touchend", onTouch);
    wrapEl.addEventListener("touchcancel", onTouch);
    // iPad の Safari 独自のピンチ（画面ごと拡大して位置が飛ぶ）を止める
    function noGesture(e) { if (inkPrefs.on) e.preventDefault(); }
    wrapEl.addEventListener("gesturestart", noGesture);
    wrapEl.addEventListener("gesturechange", noGesture);

    // ---- 手のひら・2本指スクロール（「指・タッチペンで書く」のとき） ----
    var PALM = 44;   // これより大きく触れているものは手のひらとみなして書かない（CSS px）
    var pan = null;  // 2本指でピンチ・スクロール中
    var pinchHold = false;   // ピンチのあと、指をすべて離すまで書かない
    function isPalmPointer(e) {
      return e.pointerType === "touch" && Math.max(e.width || 0, e.height || 0) > PALM;
    }
    function isPalmTouch(t) {
      return Math.max(t.radiusX || 0, t.radiusY || 0) * 2 > PALM;
    }
    function center(list) {
      var x = 0, y = 0;
      list.forEach(function (t) { x += t.clientX; y += t.clientY; });
      return { x: x / list.length, y: y / list.length };
    }
    // ピンチ中は教材を「見た目だけ」拡大・移動し（transform）、指を離したときに1回だけ大きさとスクロールを確定する。
    // 指を動かすたびにページを組み直すと、iPad のスクロールとぶつかって別のページや先頭へ飛ぶため（2026-12-10 先生の指示）。
    function pinchStart(cpt, dist) {
      var r = stackEl.getBoundingClientRect();
      pan = {
        c0: cpt, d: dist, s: 1, c: cpt,
        z0: task.zoom,
        ax: cpt.x - r.left, ay: cpt.y - r.top,                        // 教材の中の点（px）
        fx: r.width ? (cpt.x - r.left) / r.width : 0.5,
        fy: r.height ? (cpt.y - r.top) / r.height : 0,
        sy: window.scrollY, sx: wrapEl.scrollLeft
      };
      stackEl.style.transformOrigin = pan.ax + "px " + pan.ay + "px";
      stackEl.style.willChange = "transform";
    }
    function pinchMove(cpt, dist) {
      var s = pan.d > 30 ? dist / pan.d : 1;
      s = Math.max(0.5 / pan.z0, Math.min(3 / pan.z0, s));
      pan.s = s; pan.c = cpt;
      // ブラウザが動かしたスクロールの分も足して、指の下の点がずれないようにする
      var tx = cpt.x - pan.c0.x + (wrapEl.scrollLeft - pan.sx);
      var ty = cpt.y - pan.c0.y + (window.scrollY - pan.sy);
      stackEl.style.transform = "translate(" + tx + "px," + ty + "px) scale(" + s + ")";
    }
    function pinchEnd() {
      if (!pan) return;
      var p = pan; pan = null;
      stackEl.style.transform = ""; stackEl.style.transformOrigin = ""; stackEl.style.willChange = "";
      wrapEl.scrollTop = 0;
      if (task.cancelled || !task.pinchCommit) return;
      task.pinchCommit(p.z0 * p.s, p.fx, p.fy, p.c.x, p.c.y);
    }
    task.inkPinchEnd = pinchEnd;
    function onTouch(e) {
      if (!inkPrefs.on) { if (pan) pinchEnd(); return; }
      var fingers = [], stylus = false;
      for (var i = 0; i < e.touches.length; i++) {
        var t = e.touches[i];
        if (t.touchType === "stylus") stylus = true;
        else if (!isPalmTouch(t)) fingers.push(t);
      }
      var penBusy = drawing && drawing.ptype === "pen";
      // 2本指：スクロール＋ピンチで拡大・縮小（「書く」のときも大きさを変えられる：先生の希望 2026-12-09）
      if (!stylus && !penBusy && fingers.length >= 2) {
        if (e.cancelable) e.preventDefault();
        if (drawing) cancelStroke();   // 1本目の指で書きはじめた線は取り消す
        var cpt = center(fingers);
        var dist = Math.hypot(fingers[0].clientX - fingers[1].clientX, fingers[0].clientY - fingers[1].clientY);
        if (!pan) pinchStart(cpt, dist); else pinchMove(cpt, dist);
        return;
      }
      if (pan) {
        // 指が1本になった（または離れた）ところで確定。残った指はそのまま書かない
        pinchEnd();
        pinchHold = true;
      }
      if (e.touches.length === 0) pinchHold = false;
      if (e.type === "touchend" || e.type === "touchcancel") return;
      if (pinchHold) { if (e.cancelable) e.preventDefault(); return; }
      if (inkPrefs.tool === "hand") return;
      var onInk = e.target && e.target.classList && e.target.classList.contains("ink-layer");
      if (onInk && (stylus || inkPrefs.finger) && e.cancelable) e.preventDefault();
    }
    function cancelStroke() {
      if (!drawing) return;
      var pg = drawing.pg;
      if (drawing.eraser) {
        drawing.removed.slice().reverse().forEach(function (it) { pg.strokes.splice(Math.min(it.index, pg.strokes.length), 0, it.stroke); });
      } else {
        var k = pg.strokes.indexOf(drawing.stroke);
        if (k >= 0) pg.strokes.splice(k, 1);
      }
      drawing = null;
      dirty.add(pg); schedule();
    }

    // ---- この機種に残す（教材ごと。IndexedDB。1人1台の機種で使う前提：2026-12-04） ----
    var inkKey = "gtore-ink:" + (task.material ? task.material.src : "");
    var saveTimer = 0;
    function persist() {
      // 線を書き終えるたびにすぐ残す（すぐアプリを閉じても消えないように）
      clearTimeout(saveTimer);
      saveTimer = setTimeout(saveNow, 0);
    }
    function saveNow() {
      saveTimer = 0;
      var data = {}, any = false;
      Object.keys(pages).forEach(function (k) {
        var list = pages[k].strokes;
        if (!list.length) return;
        any = true;
        data[k] = list.map(function (s) {
          return { tool: s.tool, color: s.color, w: s.w,
                   pts: s.pts.map(function (q) { return [Math.round(q[0] * 1e4) / 1e4, Math.round(q[1] * 1e4) / 1e4, Math.round(q[2] * 100) / 100]; }) };
        });
      });
      if (any) inkStore("put", inkKey, { saved: Date.now(), pages: data });
      else inkStore("delete", inkKey);
    }
    // 前に書いたものを読みこむ
    inkStore("get", inkKey).then(function (rec) {
      if (!rec || !rec.pages || task.cancelled) return;
      Object.keys(rec.pages).forEach(function (k) {
        var pg = pages[k];
        if (!pg || pg.strokes.length) return;
        pg.strokes = rec.pages[k];
        dirty.add(pg);
      });
      schedule();
    });

    function sizeCanvas(pg) {
      var w = pg.box.clientWidth, h = pg.box.clientHeight;
      if (!w || !h) return;
      var dpr = Math.min(window.devicePixelRatio || 1, 2.5);
      var cw = Math.min(Math.round(w * dpr), 2600);
      var ch = Math.round(cw * h / w);
      if (pg.canvas.width !== cw || pg.canvas.height !== ch) { pg.canvas.width = cw; pg.canvas.height = ch; }
    }

    function canDraw(e) {
      if (!inkPrefs.on || inkPrefs.tool === "hand") return false;
      if (e.pointerType === "touch") return inkPrefs.finger;
      return true;   // pen（Apple Pencil）・mouse
    }

    function pt(pg, e) {
      var r = pg.canvas.getBoundingClientRect();
      var pr = e.pointerType === "pen" && e.pressure > 0 ? e.pressure : 0.5;
      return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height, pr];
    }

    function down(pg, e) {
      if (!canDraw(e) || drawing || pan || pinchHold) return;
      if (isPalmPointer(e)) return;   // 手のひらは書かない
      e.preventDefault();
      try { pg.canvas.setPointerCapture(e.pointerId); } catch (err) {}
      var tool = inkPrefs.tool;
      if (tool === "eraser") {
        drawing = { pg: pg, id: e.pointerId, ptype: e.pointerType, eraser: true, removed: [] };
        eraseAt(pg, pt(pg, e));
        return;
      }
      var color = tool === "marker" ? "#facc15" : INK_COLORS.filter(function (x) { return x.key === inkPrefs.color; })[0].c;
      var size = INK_SIZES.filter(function (x) { return x.key === inkPrefs.size; })[0].w;
      var s = { tool: tool, color: color, w: tool === "marker" ? size * 5 : size, pts: [pt(pg, e)] };
      pg.strokes.push(s);
      drawing = { pg: pg, id: e.pointerId, ptype: e.pointerType, stroke: s };
      dirty.add(pg); schedule();
    }

    function move(pg, e) {
      if (!drawing || drawing.id !== e.pointerId || drawing.pg !== pg) return;
      e.preventDefault();
      if (isPalmPointer(e)) { cancelStroke(); return; }   // 途中で手のひらとわかったら取り消す
      var evs = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
      if (!evs.length) evs = [e];
      evs.forEach(function (ev) {
        if (drawing.eraser) eraseAt(pg, pt(pg, ev));
        else drawing.stroke.pts.push(pt(pg, ev));
      });
      dirty.add(pg); schedule();
    }

    function up(pg, e) {
      if (!drawing || drawing.id !== e.pointerId) return;
      if (drawing.eraser) {
        if (drawing.removed.length) history.push({ type: "erase", pg: pg, items: drawing.removed });
      } else {
        history.push({ type: "add", pg: pg, stroke: drawing.stroke });
      }
      drawing = null;
      dirty.add(pg); schedule();
      persist();
    }

    // 消しゴム：なぞったところを通る線を1本まるごと消す
    function eraseAt(pg, p) {
      var aspect = pg.canvas.height / pg.canvas.width;
      var r = 0.018;
      for (var i = pg.strokes.length - 1; i >= 0; i--) {
        var s = pg.strokes[i], hit = false;
        for (var j = 0; j < s.pts.length && !hit; j++) {
          var dx = s.pts[j][0] - p[0], dy = (s.pts[j][1] - p[1]) * aspect;
          if (dx * dx + dy * dy < (r + s.w) * (r + s.w)) hit = true;
        }
        if (hit) {
          drawing.removed.push({ stroke: s, index: i });
          pg.strokes.splice(i, 1);
          dirty.add(pg);
        }
      }
    }

    function schedule() {
      if (frame) return;
      frame = requestAnimationFrame(function () {
        frame = 0;
        dirty.forEach(draw);
        dirty.clear();
      });
    }

    function draw(pg) {
      var ctx = pg.ctx, W = pg.canvas.width, H = pg.canvas.height;
      ctx.clearRect(0, 0, W, H);
      ctx.lineCap = "round"; ctx.lineJoin = "round";
      // マーカーを先（文字の下）に、ペンをあと（上）に描く
      pg.strokes.forEach(function (s) { if (s.tool === "marker") drawStroke(ctx, s, W, H); });
      pg.strokes.forEach(function (s) { if (s.tool !== "marker") drawStroke(ctx, s, W, H); });
    }

    function drawStroke(ctx, s, W, H) {
      var pts = s.pts;
      if (s.tool === "marker") {
        ctx.save();
        ctx.globalAlpha = 0.38;
        ctx.globalCompositeOperation = ctx.canvas._inkExport ? "source-over" : "multiply";
        ctx.strokeStyle = s.color;
        ctx.lineWidth = s.w * W;
        ctx.beginPath();
        ctx.moveTo(pts[0][0] * W, pts[0][1] * H);
        for (var i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0] * W, pts[i][1] * H);
        if (pts.length === 1) ctx.lineTo(pts[0][0] * W + 0.1, pts[0][1] * H);
        ctx.stroke();
        ctx.restore();
        return;
      }
      ctx.strokeStyle = s.color;
      ctx.fillStyle = s.color;
      if (pts.length === 1) {
        ctx.beginPath();
        ctx.arc(pts[0][0] * W, pts[0][1] * H, s.w * W * (0.5 + pts[0][2]) / 2, 0, Math.PI * 2);
        ctx.fill();
        return;
      }
      // 筆圧で太さを少し変える（なめらかにするため中点をつないで描く）
      var prevX = pts[0][0] * W, prevY = pts[0][1] * H;
      for (var k = 1; k < pts.length; k++) {
        var a = pts[k - 1], b = pts[k];
        var mx = (a[0] + b[0]) / 2 * W, my = (a[1] + b[1]) / 2 * H;
        ctx.beginPath();
        ctx.lineWidth = s.w * W * (0.5 + (a[2] + b[2]) / 2);
        ctx.moveTo(prevX, prevY);
        ctx.quadraticCurveTo(a[0] * W, a[1] * H, mx, my);
        if (k === pts.length - 1) ctx.lineTo(b[0] * W, b[1] * H);
        ctx.stroke();
        prevX = mx; prevY = my;
      }
    }

    task.ink = {
      hasInk: function () { return Object.keys(pages).some(function (k) { return pages[k].strokes.length > 0; }); },
      // 保存用：ページの書きこみを、マーカー（"marker"）かペン（"pen"）だけ別の canvas に描く
      paint: function (num, ctx, W, H, which) {
        var pg = pages[num];
        if (!pg) return false;
        var list = pg.strokes.filter(function (s) { return (s.tool === "marker") === (which === "marker"); });
        ctx.lineCap = "round"; ctx.lineJoin = "round";
        list.forEach(function (s) { drawStroke(ctx, s, W, H); });
        return list.length > 0;
      },
      undo: function () {
        var h = history.pop();
        if (!h) return;
        if (h.type === "add") {
          var i = h.pg.strokes.indexOf(h.stroke);
          if (i >= 0) h.pg.strokes.splice(i, 1);
          dirty.add(h.pg);
        } else if (h.type === "erase") {
          h.items.slice().reverse().forEach(function (it) { h.pg.strokes.splice(Math.min(it.index, h.pg.strokes.length), 0, it.stroke); });
          dirty.add(h.pg);
        } else if (h.type === "clear") {
          h.saved.forEach(function (sv) { sv.pg.strokes = sv.strokes; dirty.add(sv.pg); });
        }
        schedule();
        persist();
      },
      clearAll: function () {
        var saved = [];
        Object.keys(pages).forEach(function (k) {
          var pg = pages[k];
          if (pg.strokes.length) { saved.push({ pg: pg, strokes: pg.strokes }); pg.strokes = []; dirty.add(pg); }
        });
        if (saved.length) history.push({ type: "clear", saved: saved });
        schedule();
        persist();
      },
      wipe: function () {   // 戻すこともできないように全部消す
        Object.keys(pages).forEach(function (k) {
          var pg = pages[k];
          pg.strokes = [];
          pg.ctx.clearRect(0, 0, pg.canvas.width, pg.canvas.height);
        });
        history = []; drawing = null;
      },
      flush: function () { if (saveTimer) { clearTimeout(saveTimer); saveNow(); } },
      destroy: function () {
        if (saveTimer) { clearTimeout(saveTimer); saveNow(); }   // 閉じる前に最後の書きこみを残す
        ro.disconnect();
        if (frame) cancelAnimationFrame(frame);
        Object.keys(pages).forEach(function (k) { pages[k].strokes = []; pages[k].canvas.remove(); });
        history = []; drawing = null;
      }
    };
  }

  /* ---------------- 書きこみ付きの教材を保存（ファイルとして書き出す） ----------------
     元のPDFの各ページに、書きこみを透明な画像として重ねたPDFを作る（文字はきれいなまま）。
     アプリの中には何も残さない。保存先（ファイル・写真・AirDrop・印刷）は iPad の共有メニューで選ぶ。 */
  var inkSaveUrl = null;

  function loadScriptOnce(src) {
    return new Promise(function (ok, ng) {
      if (document.querySelector('script[data-src="' + src + '"]')) return ok();
      var sc = document.createElement("script");
      sc.src = src; sc.setAttribute("data-src", src);
      sc.onload = function () { ok(); };
      sc.onerror = function () { sc.remove(); ng(new Error("部品が読みこめませんでした")); };
      document.head.appendChild(sc);
    });
  }

  function canvasPng(c) {
    return new Promise(function (ok) {
      c.toBlob(function (b) { b.arrayBuffer().then(ok); }, "image/png");
    });
  }

  // 書きこみを重ねたPDFを作る（できたら PDF のバイト列を返す）
  function buildInkPdf(task) {
    return loadScriptOnce("vendor/pdf-lib/pdf-lib.min.js").then(function () {
      var L = window.PDFLib;
      return L.PDFDocument.load(task.bytes.slice(0)).then(function (doc) {
        var chain = Promise.resolve();
        doc.getPages().forEach(function (page, i) {
          chain = chain.then(function () {
            var box = page.getCropBox ? page.getCropBox() : page.getMediaBox();
            var rot = (page.getRotation().angle % 360 + 360) % 360;
            var sideways = rot === 90 || rot === 270;
            var vw = sideways ? box.height : box.width, vh = sideways ? box.width : box.height;   // 画面で見ている向きの大きさ
            var scale = Math.min(2.5, 2400 / vw);
            var layers = ["marker", "pen"].map(function (which) {
              var c = document.createElement("canvas");
              c._inkExport = true;
              c.width = Math.round(vw * scale); c.height = Math.round(vh * scale);
              var drew = task.ink.paint(i + 1, c.getContext("2d"), c.width, c.height, which);
              return drew ? { which: which, c: c } : null;
            }).filter(Boolean);
            return layers.reduce(function (p2, ly) {
              return p2.then(function () { return canvasPng(ly.c); }).then(function (png) {
                return doc.embedPng(png);
              }).then(function (img) {
                var o = { width: vw, height: vh, x: box.x, y: box.y,
                          blendMode: ly.which === "marker" ? L.BlendMode.Multiply : L.BlendMode.Normal };
                // 回転しているページは、見ている向きに合わせて画像を回す
                if (rot === 90)  { o = Object.assign(o, { x: box.x, y: box.y, rotate: L.degrees(90), width: vw, height: vh }); o.x = box.x + box.width; }
                if (rot === 180) { o = Object.assign(o, { rotate: L.degrees(180) }); o.x = box.x + box.width; o.y = box.y + box.height; }
                if (rot === 270) { o = Object.assign(o, { rotate: L.degrees(270) }); o.y = box.y + box.height; }
                page.drawImage(img, o);
              });
            }, Promise.resolve());
          });
        });
        return chain.then(function () { return doc.save(); });
      });
    });
  }

  // 保存場所は、使っている機種で生徒が自分で選ぶ
  //  ・パソコン（Chrome・Edge）：「名前を付けて保存」の画面
  //  ・iPad / iPhone / Android：共有メニュー →「ファイルに保存」などで保存先を選ぶ
  //  ・それ以外：ダウンロード
  function saveInkPdf(btn) {
    var task = currentPdfTask;
    if (!task || !task.ink || !task.bytes) return;
    if (!task.ink.hasInk()) { inkToast("まだ書きこみがありません"); return; }
    if (btn.disabled) return;
    var name = task.saveName || "Gトレ_書きこみ.pdf";
    var old = btn.textContent;
    function busy(on) { btn.disabled = on; btn.textContent = on ? "作成中…" : old; }

    if (window.showSaveFilePicker && !isTouchOnly()) {
      // 先に保存場所を選んでもらう（タップの直後でないと画面が出せないため）
      window.showSaveFilePicker({
        suggestedName: name,
        types: [{ description: "PDF", accept: { "application/pdf": [".pdf"] } }]
      }).then(function (handle) {
        busy(true);
        return buildInkPdf(task).then(function (bytes) {
          return handle.createWritable().then(function (w) {
            return w.write(bytes).then(function () { return w.close(); });
          });
        }).then(function () { inkToast("保存しました"); });
      }).catch(function (e) {
        if (e && e.name === "AbortError") return;   // 保存場所を選ばずにやめた
        inkToast("保存できませんでした");
      }).then(function () { busy(false); });
      return;
    }

    busy(true);
    buildInkPdf(task).then(function (bytes) {
      if (task.cancelled) return;
      showInkSaveSheet(new File([bytes], name, { type: "application/pdf" }));
    }).catch(function () {
      inkToast("保存用のPDFが作れませんでした");
    }).then(function () { busy(false); });
  }

  function isTouchOnly() {
    return window.matchMedia && window.matchMedia("(hover: none) and (pointer: coarse)").matches;
  }

  // 共有メニューは「タップしてすぐ」でないと開けないので、できあがったら確認の画面を出す
  function showInkSaveSheet(file) {
    if (inkSaveUrl) URL.revokeObjectURL(inkSaveUrl);
    inkSaveUrl = URL.createObjectURL(file);
    var canShare = !!(navigator.canShare && navigator.share && navigator.canShare({ files: [file] }));
    var ios = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    var tip = canShare
      ? (ios ? "「保存する」を押したあと、<b>「“ファイル”に保存」</b>を選ぶと、保存する場所（フォルダ）を選べます。"
             : "「保存する」を押したあと、保存したいアプリや場所を選んでください。")
      : "ダウンロードしたファイルは、ブラウザの「ダウンロード」から開けます。";
    var body =
      '<p class="ink-save-name">' + esc(file.name) + "</p>" +
      (canShare ? '<button type="button" class="big-link ink-save-go" id="inkShareGo">保存する</button>' : "") +
      '<a class="' + (canShare ? "ink-save-dl" : "big-link ink-save-go") + '" href="' + inkSaveUrl + '" download="' + esc(file.name) + '">' +
      (canShare ? "うまくいかないときはこちら（ダウンロード）" : "ダウンロードする") + "</a>" +
      '<p class="ink-save-tips">' + tip + "</p>";
    var sh = openGuideSheet("inkSaveSheet", "書きこみ付きで保存", body);
    var go = document.getElementById("inkShareGo");
    if (go) go.addEventListener("click", function () {
      navigator.share({ files: [file], title: file.name }).then(function () { sh.close(); }).catch(function () {});
    });
  }

  // アプリを閉じる・ほかのページへ移るときは、書きこみを必ず消す（戻るボタンで復活させない）
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden" && currentPdfTask && currentPdfTask.ink) currentPdfTask.ink.flush();
  });
  window.addEventListener("pagehide", function () {
    if (currentPdfTask && currentPdfTask.ink) currentPdfTask.ink.flush();   // 最後の書きこみを残す
    if (inkSaveUrl) { URL.revokeObjectURL(inkSaveUrl); inkSaveUrl = null; }
  });

  function applyZoom(task, stack) {
    var wrap = stack.parentElement;
    var avail = wrap.clientWidth - 16;
    var w = Math.min(avail, 900) * task.zoom;
    stack.style.width = Math.round(w) + "px";
  }

  function renderPage(task, p) {
    var cssW = p.box.clientWidth;
    if (!cssW) return;
    var dpr = Math.min(window.devicePixelRatio || 1, 3);
    var targetW = Math.min(Math.round(cssW * dpr), 3000);   // メモリを使いすぎないよう上限
    if (Math.abs(targetW - p.renderedWidth) < 4 || p.rendering) return;
    var base = p.page.getViewport({ scale: 1 });
    var vp = p.page.getViewport({ scale: targetW / base.width });
    var canvas = document.createElement("canvas");
    canvas.width = Math.round(vp.width);
    canvas.height = Math.round(vp.height);
    var t = p.page.render({ canvasContext: canvas.getContext("2d", { alpha: false }), viewport: vp });
    p.rendering = t;
    t.promise.then(function () {
      p.rendering = null;
      if (task.cancelled) return;
      if (p.canvas) p.canvas.remove();
      p.box.insertBefore(canvas, p.box.firstChild);
      p.canvas = canvas;
      p.renderedWidth = targetW;
      // 大きくした後に戻した場合も、もう一度きれいに描く
      if (Math.abs(Math.round(p.box.clientWidth * dpr) - targetW) > 4) renderPage(task, p);
    }).catch(function () { p.rendering = null; });
  }

  /* ---------------- 共通：下から出る案内パネル ---------------- */
  function openGuideSheet(id, title, bodyHTML) {
    var old = document.getElementById(id);
    if (old) old.remove();
    var sheet = document.createElement("div");
    sheet.className = "qr-sheet";
    sheet.id = id;
    sheet.innerHTML =
      '<div class="qr-panel guide-panel" role="dialog" aria-modal="true" aria-labelledby="' + id + 'Title">' +
      '<button type="button" class="install-close qr-close" data-close aria-label="とじる">×</button>' +
      '<h2 class="qr-title" id="' + id + 'Title">' + title + "</h2>" + bodyHTML + "</div>";
    document.body.appendChild(sheet);
    document.body.classList.add("has-sheet");
    function close() {
      sheet.remove();
      document.body.classList.remove("has-sheet");
      document.removeEventListener("keydown", onKey);
    }
    function onKey(e) { if (e.key === "Escape") close(); }
    document.addEventListener("keydown", onKey);
    sheet.addEventListener("click", function (e) { if (e.target === sheet) close(); });
    sheet.querySelectorAll("[data-close]").forEach(function (b) { b.addEventListener("click", close); });
    sheet.querySelector("[data-close]").focus();
    return { el: sheet, close: close };
  }

  // 使っている端末（iPhone / Android / それ以外）とアプリ内ブラウザかどうか
  function deviceInfo() {
    var ua = navigator.userAgent;
    var ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    var android = /Android/.test(ua);
    var line = / Line\//i.test(ua);
    var inApp = line || /FBAN|FBAV|Instagram|MicroMessenger|; wv\)/.test(ua);
    var iosOther = ios && /CriOS|FxiOS|EdgiOS|OPiOS/.test(ua);
    return { ios: ios, android: android, line: line, inApp: inApp, iosOther: iosOther, kind: ios ? "ios" : android ? "android" : "pc" };
  }

  function stepsHTML(list) {
    return '<ol class="guide-steps">' + list.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>";
  }

  function tabsHTML(active, panes) {
    // panes: { ios: html, android: html, pc: html（なくてもよい） }
    return '<div class="guide-tabs" role="tablist">' +
      '<button type="button" role="tab" data-tab="ios" aria-selected="' + (active === "ios") + '">iPhone・iPad</button>' +
      '<button type="button" role="tab" data-tab="android" aria-selected="' + (active === "android") + '">Android</button>' +
      (panes.pc ? '<button type="button" role="tab" data-tab="pc" aria-selected="' + (active === "pc") + '">パソコン</button>' : "") +
      "</div>" +
      '<div class="guide-pane" data-pane="ios"' + (active === "ios" ? "" : " hidden") + ">" + panes.ios + "</div>" +
      '<div class="guide-pane" data-pane="android"' + (active === "android" ? "" : " hidden") + ">" + panes.android + "</div>" +
      (panes.pc ? '<div class="guide-pane" data-pane="pc"' + (active === "pc" ? "" : " hidden") + ">" + panes.pc + "</div>" : "");
  }
  function wireTabs(root) {
    root.querySelectorAll("[data-tab]").forEach(function (b) {
      b.addEventListener("click", function () {
        var t = b.getAttribute("data-tab");
        root.querySelectorAll("[data-tab]").forEach(function (x) { x.setAttribute("aria-selected", String(x === b)); });
        root.querySelectorAll("[data-pane]").forEach(function (p) { p.hidden = p.getAttribute("data-pane") !== t; });
      });
    });
  }

  /* ---------------- ホーム画面に追加（Android / iPhone） ---------------- */
  var deferredPrompt = null;
  window.addEventListener("beforeinstallprompt", function (e) {
    e.preventDefault();
    deferredPrompt = e;
    if (document.body.getAttribute("data-screen") === "home") { render(false); maybeAutoAsk(); }
  });
  window.addEventListener("appinstalled", function () {
    deferredPrompt = null;
    var s = document.getElementById("installSheet");
    if (s) s.remove();
    document.body.classList.remove("has-sheet");
    if (document.body.getAttribute("data-screen") === "home") render(false);
  });

  function isStandalone() {
    return window.matchMedia("(display-mode: standalone)").matches || window.navigator.standalone === true;
  }

  var HOME_ICON_SVG = '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
    '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M12 8v6M9 11h6"/><path d="M10.5 18.5h3"/></svg>';

  // Android：初めて開いたとき、自動で「ホーム画面に追加しますか？」を出す
  // 「あとで」をえらんだら3日間は出さない（ホームの「ホーム画面に追加」ボタンからはいつでも追加できる）
  var ASK_KEY = "gtore-install-ask";
  var ASK_WAIT = 3 * 24 * 60 * 60 * 1000;
  var askTimer = null;
  function maybeAutoAsk() {
    if (!deferredPrompt || isStandalone() || askTimer) return;
    var d = deviceInfo();
    if (!d.android || d.inApp) return;
    try {
      var last = Number(localStorage.getItem(ASK_KEY) || 0);
      if (last && Date.now() - last < ASK_WAIT) return;
    } catch (e) {}
    askTimer = setTimeout(function () {
      askTimer = null;
      if (!deferredPrompt || document.body.getAttribute("data-screen") !== "home") return;
      if (document.body.classList.contains("has-sheet")) return; // ほかの画面が開いているときは出さない
      openAutoAsk();
    }, 800);
  }
  function openAutoAsk() {
    var s = openGuideSheet("installAsk", "ホーム画面に追加しますか？",
      '<p class="qr-lead">追加すると、次からはアイコンをタップするだけで「Gトレ教材」が開けます。</p>' +
      '<div class="ask-btns">' +
      '<button type="button" class="qr-copy big" id="askYes">はい</button>' +
      '<button type="button" class="qr-copy sub big" id="askLater">あとで</button></div>' +
      '<p class="guide-small">次の画面で「インストール」をおせば完了です。</p>');
    function later() { try { localStorage.setItem(ASK_KEY, String(Date.now())); } catch (e) {} }
    s.el.querySelectorAll("[data-close]").forEach(function (b) { b.addEventListener("click", later); });
    s.el.addEventListener("click", function (e) { if (e.target === s.el) later(); });
    document.getElementById("askLater").addEventListener("click", function () { later(); s.close(); });
    document.getElementById("askYes").addEventListener("click", function () {
      if (!deferredPrompt) { s.close(); return; }
      var dp = deferredPrompt;
      deferredPrompt = null;
      s.close();
      dp.prompt();
      dp.userChoice.then(function (r) {
        if (!r || r.outcome !== "accepted") later();
      }).catch(later).then(function () { render(false); });
    });
    document.getElementById("askYes").focus();
  }

  // ホームの「ホーム画面に追加」ボタン（すでにホーム画面から開いているときは出さない）
  function installCardHTML() {
    if (isStandalone()) return "";
    var pc = deviceInfo().kind === "pc";
    return '<button type="button" class="qr-open-btn install-open-btn" id="installOpenBtn">' +
      '<span class="qr-open-icon install-icon" aria-hidden="true">' + HOME_ICON_SVG + "</span>" +
      (pc ? '<span class="qr-open-text"><strong>Chromeのショートカットを作る</strong>デスクトップのアイコンから1回で開けます</span>'
          : '<span class="qr-open-text"><strong>ホーム画面に追加</strong>アプリのように1回タップで開けます</span>') +
      '<span class="chev" aria-hidden="true">›</span></button>';
  }
  function wireInstallCard() {
    var b = document.getElementById("installOpenBtn");
    if (b) b.addEventListener("click", openInstallSheet);
  }

  function openInstallSheet() {
    var d = deviceInfo();
    var head = "";

    // LINE などのアプリの中のブラウザでは、ホーム画面に追加できない
    if (d.inApp) {
      var ext = location.href + (location.search ? "&" : "?") + "openExternalBrowser=1";
      head = '<div class="guide-warn"><strong>いまはLINEなどのアプリの中で開いています。</strong>' +
        "このままではホーム画面に追加できません。" + (d.ios ? "Safari" : "Chrome") + "で開きなおしてください。" +
        '<div class="guide-btns">' +
        (d.line ? '<a class="qr-copy" href="' + esc(ext) + '">' + (d.ios ? "Safari" : "Chrome") + "で開く</a>" : "") +
        '<button type="button" class="qr-copy sub" id="installCopy">URLをコピー</button></div>' +
        '<p class="guide-small">コピーしたら' + (d.ios ? "Safari" : "Chrome") + "を開いて、上のアドレス欄に貼りつけます。</p></div>";
    } else if ((d.android || d.kind === "pc") && deferredPrompt) {
      head = '<div class="guide-quick"><button type="button" class="qr-copy big" id="installNow">' +
        (d.kind === "pc" ? "ショートカットを作る" : "ホーム画面に追加する") + "</button>" +
        '<p class="guide-small">出てきた画面で「インストール」をおせば完了です。</p></div>';
    } else if (d.kind === "pc" && !/Chrome\//.test(navigator.userAgent)) {
      head = '<div class="guide-warn"><strong>Chrome</strong>（または Microsoft Edge）で開くと、ショートカットを作れます。</div>';
    } else if (d.iosOther) {
      head = '<div class="guide-warn">Safari で開くといちばん確実です。Chrome の場合は、アドレス欄の右にある共有ボタン（□に↑）から「ホーム画面に追加」をえらびます。</div>';
    }

    var ios = stepsHTML([
      "<b>Safari</b>でこの画面を開く",
      "画面の下（または上）にある<b>共有ボタン</b>" + '<span class="key">□に↑</span>' + "をおす<br><span class=\"guide-small\">見つからないときは、右下の<span class=\"key\">…</span>をおすと出てきます</span>",
      "下にスクロールして<b>「ホーム画面に追加」</b>をおす",
      "「Webアプリとして開く」が出たら<b>オン</b>のまま、右上の<b>「追加」</b>をおす",
      "ホーム画面に<b>「Gトレ教材」</b>のアイコンができたら完了"
    ]);
    var android = stepsHTML([
      "<b>Chrome</b>でこの画面を開く",
      "右上の<span class=\"key\">︙</span>（点が3つ）をおす",
      "<b>「ホーム画面に追加」</b>（または「アプリをインストール」）をおす",
      "<b>「インストール」</b>（または「追加」）をおす",
      "ホーム画面に<b>「Gトレ教材」</b>のアイコンができたら完了"
    ]);
    var pcSteps = stepsHTML([
      "パソコンの<b>Chrome</b>でこの画面を開く",
      "アドレス欄の右はしにある<b>インストールのマーク</b>" + '<span class="key">□に↓</span>' + "をおす<br><span class=\"guide-small\">見つからないときは、右上の<span class=\"key\">︙</span>→<b>「キャスト、保存、共有」</b>→<b>「ページをアプリとしてインストール」</b>（または「ショートカットを作成」）</span>",
      "<b>「インストール」</b>をおす<br><span class=\"guide-small\">「ショートカットを作成」のときは<b>「ウィンドウとして開く」</b>にチェックを入れて「作成」</span>",
      "デスクトップやスタートメニューに<b>「Gトレ教材」</b>のアイコンができたら完了",
      "次からは、そのアイコンを<b>ダブルクリック</b>するだけで開けます"
    ]);

    var pcMode = d.kind === "pc";
    var s = openGuideSheet("installSheet", pcMode ? "Chromeのショートカットを作る" : "ホーム画面に追加",
      '<p class="qr-lead">' + (pcMode ? "一度作ると、次からはアイコンをダブルクリックするだけで開けます。" : "一度追加すると、次からはアイコンをタップするだけで開けます。") + "</p>" + head +
      tabsHTML(pcMode ? "pc" : d.kind === "android" ? "android" : "ios", { ios: ios, android: android, pc: pcSteps }) +
      '<p class="guide-small guide-foot">一度開いた教材は、電波が弱いときも見られます。</p>');
    wireTabs(s.el);

    var now = document.getElementById("installNow");
    if (now) now.addEventListener("click", function () {
      if (!deferredPrompt) return;
      deferredPrompt.prompt();
      deferredPrompt.userChoice.finally(function () { deferredPrompt = null; s.close(); render(false); });
    });
    var cp = document.getElementById("installCopy");
    if (cp) cp.addEventListener("click", function () {
      var url = appHomeURL();
      var done = function () { cp.textContent = "コピーしました ✓"; };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () { fallbackCopy(url); done(); });
      else { fallbackCopy(url); done(); }
    });
  }

  /* ---------------- 教室のプリンターで印刷 ---------------- */
  // 先生が print.json に「プリンター名」「Wi-Fi名」を書いておくと、生徒の画面にその名前が出ます
  var PRINT_CFG = null;
  function loadPrintCfg() {
    if (PRINT_CFG) return Promise.resolve(PRINT_CFG);
    return fetch("print.json", { cache: "no-cache" })
      .then(function (r) { return r.ok ? r.json() : {}; })
      .catch(function () { return {}; })
      .then(function (j) {
        PRINT_CFG = {
          printer: String(j["プリンター名"] || "").trim(),
          wifi: String(j["Wi-Fi名"] || "").trim(),
          note: String(j["ひとこと"] || "").trim(),
          // 割り付け：書かない or "2in1" → 2in1（1枚に2ページ）／ "1in1" → 1枚に1ページ
          nup: /^\s*1\s*in\s*1\s*$/i.test(String(j["割り付け"] || "")) ? 1 : 2,
          // 色：書かない or "モノクロ" → 白黒（グレー）で印刷／ "カラー" → カラー
          mono: !/カラー|color/i.test(String(j["色"] || "")),
          // 品質：書かない or "下書き" → 軽いデータで速く印刷／ "標準" → きれいに印刷
          draft: !/標準|きれい|normal|high/i.test(String(j["品質"] || ""))
        };
        return PRINT_CFG;
      });
  }

  var PRINT_ICON_SVG = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
    '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 14h12v7H6z"/></svg>';

  var printUrls = [];
  function clearPrintArea() {
    printUrls.forEach(function (u) { URL.revokeObjectURL(u); });
    printUrls = [];
    ["printArea", "printPageCss"].forEach(function (id) { var a = document.getElementById(id); if (a) a.remove(); });
  }

  // 印刷の画面の、共通の案内（Wi-Fiの確認・印刷画面での操作・困ったとき）
  function printHelp(cfg, d, openUrl) {
    var pname = cfg.printer ? "「" + esc(cfg.printer) + "」" : "教室のプリンター";
    var ios = stepsHTML([
      "<b>「印刷する」</b>をおす",
      "<b>「プリンタ」</b>をおして、<b class=\"pname\">" + pname + "</b>をえらぶ",
      "部数などを確かめて、右上の<b>「プリント」</b>をおす"
    ]);
    var android = stepsHTML([
      "<b>「印刷する」</b>をおす",
      "上の<b>「プリンタを選択」</b>（またはプリンタ名）をおし、<b>「すべてのプリンタ」</b>から<b class=\"pname\">" + pname + "</b>をえらぶ",
      "<span class=\"key\">プリンタの絵</span>のボタンをおす<br><span class=\"guide-small\">はじめての時は「印刷サービスを使いますか」と出たら「OK」</span>"
    ]);
    return {
      top: '<div class="guide-check">' +
        "<b>印刷の前に</b>" +
        (cfg.wifi ? "教室のWi-Fi<b class=\"pname\">「" + esc(cfg.wifi) + "」</b>につながっているか確かめよう。"
                  : "教室のWi-Fiにつながっているか確かめよう。") +
        "<span class=\"guide-small\">ほかのWi-Fiやモバイル通信では、教室のプリンターは出てきません。</span></div>" +
        (cfg.note ? '<p class="guide-note">' + esc(cfg.note) + "</p>" : ""),
      bottom: '<h3 class="guide-h">印刷画面での操作</h3>' +
        tabsHTML(d.kind === "android" ? "android" : "ios", { ios: ios, android: android }) +
        '<details class="guide-more"><summary>プリンターが出てこないとき</summary>' +
        stepsHTML([
          "Wi-Fiが教室のものか、もう一度確かめる",
          "プリンターの電源が入っているか、先生に聞く",
          "Androidは「設定」→「接続済みのデバイス」（または「接続」）→「印刷」→<b>「デフォルトの印刷サービス」をオン</b>にする",
          '印刷画面が出ないときは <a href="' + esc(openUrl || "#") + '" target="_blank" rel="noopener">教材を別の画面で開いて</a>、共有ボタン（iPhone）か「︙」（Android）から「プリント／印刷」をえらぶ'
        ]) + "</details>"
    };
  }

  /* ---------- 音声つきの教材（リスニング台本）・英検の問題ページの印刷（先生の指示：2026-12-28） ----------
     リスニング台本（listen/・eiken/listen/）：もとのページを読みなおし、［問題だけ｜問題と解説・台本］とNo.をえらんで印刷する。
       iPad は iframe の中だけを印刷できないので、中身を #printArea（Shadow DOM）に写して、アプリの画面から印刷する。
     英検の問題（eiken/mondai/）：くわしい解説・やさしい解説・リスニング解説をここから印刷。問題は英検協会のPDFを開いて印刷。
     1問ずつ解くアプリ（drill/・study/・eiken/study/）と、面接の本番練習には出さない（先生の選択：アプリの印刷はいらない）。 */
  function pagePrintKind(m) {
    if (/^eiken\/mondai\//.test(m.src)) return "eiken";
    if (/^(eiken\/)?listen\//.test(m.src) && !/niji|nyushi-2025-eigo-renshu\.html/.test(m.src)) return "page";   // 後ろの1つは音声だけのページ
    return "";
  }
  var PAGE_PRINT_CSS =
    ":host{all:initial;display:block}" +
    ".pbody{background:#fff!important;-webkit-print-color-adjust:exact;print-color-adjust:exact;zoom:.8}" +
    ".wrap{max-width:none!important;padding:0 3px!important}" +
    ".howto,.settings,.player,.checkrow,.score,.btn,audio,.lk-note,summary,.sub a{display:none!important}" +
    ".prob,.card{margin:10px 0!important}" +
    ".turn,.qq,.expl,.pre,.chmean,table,img,svg,.sent,.bub{break-inside:avoid;page-break-inside:avoid}" +
    ".chs.p1{display:grid!important}" +
    "h1,h2,h3,.inst,.inst-en,.pre{break-after:avoid;page-break-after:avoid}" +
    ".sec,.part{break-inside:avoid;break-after:avoid;page-break-after:avoid}" +
    ".en{line-height:2!important}" +
    ".q-only .expl,.q-only details,.q-only .hint{display:none!important}" +
    ".q-only .prob,.q-only .card{break-inside:avoid;page-break-inside:avoid}";
  function pageProbs(doc) { return Array.from(doc.querySelectorAll(".prob, .card")); }
  function buildPagePrint(doc, base, picked, qOnly) {
    clearPrintArea();
    var probs = pageProbs(doc), keep = {};
    picked.forEach(function (i) { keep[i] = true; });
    // えらばなかった問題と、その前だけにあった見出しを外す
    var heads = Array.from(doc.querySelectorAll(".sec, .part, .prob, .card")), pend = [];
    heads.forEach(function (e) {
      var i = probs.indexOf(e);
      if (i < 0) { if (!e.querySelector(".prob, .card")) pend.push({ e: e, used: false }); return; }
      if (keep[i]) { if (pend.length) pend[pend.length - 1].used = true; } else e.remove();
    });
    pend.forEach(function (h) { if (!h.used) h.e.remove(); });
    doc.querySelectorAll("script, audio").forEach(function (e) { e.remove(); });
    if (!qOnly) {
      doc.querySelectorAll("details").forEach(function (e) { e.open = true; });
      doc.querySelectorAll("[hidden]").forEach(function (e) { e.removeAttribute("hidden"); });
    }
    doc.querySelectorAll(".note").forEach(function (e) {   // 紙では使わない言葉
      if (e.lastChild && e.lastChild.nodeType === 3) e.lastChild.textContent = e.lastChild.textContent.replace(/行をタップ.*$/, "");
    });
    doc.querySelectorAll("img[src]").forEach(function (e) { e.src = new URL(e.getAttribute("src"), base).href; });
    var css = Array.from(doc.querySelectorAll("style")).map(function (x) { return x.textContent; }).join("\n")
      .replace(/:root(?=\s*\{)/g, ":host").replace(/html\s*,\s*body(?=\s*\{)/g, ".pbody").replace(/(^|[}\s])body(?=\s*\{)/g, "$1.pbody");
    var area = document.createElement("div");
    area.id = "printArea";
    area.className = "is-page";
    area.setAttribute("aria-hidden", "true");
    var root = area.attachShadow({ mode: "open" });
    root.innerHTML = "<style>" + css + "\n[hidden]{display:none!important}\n" + PAGE_PRINT_CSS + '</style><div class="pbody' + (qOnly ? " q-only" : "") + '">' + doc.body.innerHTML + "</div>";
    document.body.appendChild(area);
    // 紙のふち（PDFの教材はふちなし）と、下のページ番号
    var st = document.createElement("style");
    st.id = "printPageCss";
    st.textContent = '@page { size: A4; margin: 12mm 12mm 14mm; @bottom-center { content: counter(page) " / " counter(pages); font: 9pt sans-serif; } }';
    document.head.appendChild(st);
    return Promise.all(Array.from(root.querySelectorAll("img")).map(function (g) {
      return g.complete ? null : new Promise(function (ok) { g.onload = g.onerror = ok; });
    }));
  }
  function openPagePrint(src) {
    var here = location.href, base = new URL(src, document.baseURI).href;
    var html = fetch(src).then(function (res) { if (!res.ok) throw new Error(String(res.status)); return res.text(); });
    Promise.all([loadPrintCfg(), html]).then(function (x) {
      if (location.href !== here) return;
      var parse = function () { return new DOMParser().parseFromString(x[1], "text/html"); };
      var names = pageProbs(parse()).map(function (e, i) {
        var h = e.querySelector("h3, h2");
        return h ? h.textContent.replace(/（トラック.*$/, "").trim() : String(i + 1);
      });
      var help = printHelp(x[0], deviceInfo(), src), n = names.length, qOnly = false;
      var s = openGuideSheet("printSheet", "教室のプリンターで印刷", help.top +
        '<div class="pset"><b class="pset-title">印刷するもの</b><div class="pset-row"><div class="pset-seg" id="ppKind">' +
        '<button type="button" data-v="all">問題と解説・台本</button><button type="button" data-v="q">問題だけ</button></div></div></div>' +
        '<div class="pg-pick"><div class="pg-pick-head"><b>印刷する問題</b><button type="button" class="pg-all" id="pgAll">すべて外す</button></div>' +
        '<div class="pg-chips" id="pgChips">' + names.map(function (t, i) {
          return '<button type="button" class="pg-chip pg-name" data-pg="' + i + '" aria-pressed="true">' + esc(t) + "</button>";
        }).join("") + '</div><p class="guide-small" id="pgCount"></p></div>' +
        '<button type="button" class="qr-copy big" id="printGo">印刷する</button>' + help.bottom);
      wireTabs(s.el);
      var chips = Array.from(s.el.querySelectorAll(".pg-chip")), go = s.el.querySelector("#printGo"), all = s.el.querySelector("#pgAll"), kind = s.el.querySelector("#ppKind");
      function picked() { return chips.filter(function (c) { return c.getAttribute("aria-pressed") === "true"; }).map(function (c) { return Number(c.getAttribute("data-pg")); }); }
      function paint() {
        var k = picked().length;
        s.el.querySelector("#pgCount").textContent = k === n ? "全部で " + n + " 問" : k + " 問えらんでいます（全部で " + n + " 問）";
        all.textContent = k === n ? "すべて外す" : "すべてえらぶ";
        go.disabled = !k;
        kind.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String((b.getAttribute("data-v") === "q") === qOnly)); });
      }
      chips.forEach(function (c) { c.addEventListener("click", function () { c.setAttribute("aria-pressed", String(c.getAttribute("aria-pressed") !== "true")); paint(); }); });
      all.addEventListener("click", function () { var on = picked().length !== n; chips.forEach(function (c) { c.setAttribute("aria-pressed", String(on)); }); paint(); });
      kind.addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) { qOnly = b.getAttribute("data-v") === "q"; paint(); } });
      go.addEventListener("click", function () {
        go.disabled = true; go.textContent = "じゅんび中…";
        buildPagePrint(parse(), base, picked(), qOnly).then(function () {
          s.close();
          setTimeout(function () { window.print(); }, 60);
        });
      });
      paint();
    }).catch(function () { alert("印刷のじゅんびができませんでした。Wi-Fiを確かめて、もう一度おしてください。"); });
  }
  // 英検の問題ページ：何を印刷するかをえらぶ
  function openEikenPrint(m, r) {
    var f = view.querySelector(".drive-frame"), w = f && f.contentWindow;
    var to = function (u) { return new URL(u, new URL(m.src, document.baseURI)).href; };
    if (!w || !w.PQ) return;   // まだ読みこみ中
    var s = openGuideSheet("printSheet", "何を印刷する？",
      '<div class="pp-list">' +
      '<a class="pp-item" href="' + esc(w.PQ) + '" target="_blank" rel="noopener"><b>問題</b><small>英検協会のPDFがひらきます。ひらいた画面の印刷ボタン（iPad・iPhoneは共有ボタン →「プリント」）から印刷しよう</small></a>' +
      [["PK", "くわしい解説（筆記）"], ["PY", "やさしい解説（筆記・図つき）"], ["PL", "リスニング解説（台本つき）"]].filter(function (x) { return w[x[0]]; }).map(function (x) {
        return '<button type="button" class="pp-item" data-k="' + x[0] + '"><b>' + x[1] + "</b></button>";
      }).join("") + "</div>");
    s.el.querySelectorAll("[data-k]").forEach(function (b) {
      b.addEventListener("click", function () {
        var k = b.getAttribute("data-k"), u = to(w[k]);
        if (k === "PL") { s.close(); openPagePrint(u); return; }
        b.disabled = true; b.querySelector("b").textContent = "読みこみ中…";
        openPdfPrint(u).then(s.close, function () { s.close(); alert("読みこめませんでした。Wi-Fiを確かめて、もう一度おしてください。"); });
      });
    });
  }
  // 画面に出していないPDFを、印刷の画面で開く
  function openPdfPrint(u) {
    var here = location.href;
    pdfjsLib.GlobalWorkerOptions.workerSrc = "vendor/pdfjs/pdf.worker.min.js";
    return pdfjsLib.getDocument({ url: u, cMapUrl: "vendor/pdfjs/cmaps/", cMapPacked: true, standardFontDataUrl: "vendor/pdfjs/standard_fonts/" }).promise.then(function (doc) {
      if (location.href !== here) { doc.destroy(); return; }
      setTimeout(function () { openPrintSheet({ doc: doc, material: { open: u } }); }, 0);
    });
  }

  // えらんだページを、印刷用のきれいな画像にする
  // 1ページ分を、指定の大きさにおさまるように描いた canvas にする
  function renderPageCanvas(doc, n, boxW, boxH) {
    return doc.getPage(n).then(function (page) {
      var v1 = page.getViewport({ scale: 1 });
      var scale = Math.min(boxW / v1.width, boxH / v1.height);
      var vp = page.getViewport({ scale: scale });
      var c = document.createElement("canvas");
      c.width = Math.floor(vp.width); c.height = Math.floor(vp.height);
      var ctx = c.getContext("2d");
      ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, c.width, c.height);
      return page.render({ canvasContext: ctx, viewport: vp }).promise.then(function () { return c; });
    });
  }

  // えらんだページを、印刷用の画像（A4たて1枚＝1画像）にする
  //  nup=2 … 2in1：A4よこに2ページならべた形を、A4たての紙に向きを変えて1枚にする
  //           （スマホ・プリンターの設定に関係なく、だれが印刷しても必ず2in1になる）
  //  nup=1 … 1ページずつ
  //  下書き … A4を約150dpi・JPEGを軽め（プリンターに送るデータが小さくなり、速く出る）
  //  標準   … A4を約200dpi
  //  モノクロ … 絵をグレーに変えてから送る（黒インク・トナーだけで印刷される）
  var SHEET_W = 1654, SHEET_H = 2339;
  function toGray(ctx, w, h) {
    var img = ctx.getImageData(0, 0, w, h), d = img.data;
    for (var i = 0; i < d.length; i += 4) {
      var g = (d[i] * 77 + d[i + 1] * 151 + d[i + 2] * 28) >> 8;
      d[i] = d[i + 1] = d[i + 2] = g;
    }
    ctx.putImageData(img, 0, 0);
  }
  function buildPrintPages(doc, nums, cfg, onProgress) {
    var nup = cfg.nup;
    var k = cfg.draft ? 150 / 200 : 1;
    var SW = Math.round(SHEET_W * k), SH = Math.round(SHEET_H * k);
    clearPrintArea();
    var area = document.createElement("div");
    area.id = "printArea";
    area.setAttribute("aria-hidden", "true");
    document.body.appendChild(area);

    var sheets = [];
    for (var i = 0; i < nums.length; i += nup) sheets.push(nums.slice(i, i + nup));
    var done = 0;
    var chain = Promise.resolve();

    sheets.forEach(function (group) {
      chain = chain.then(function () {
        var sheet = document.createElement("canvas");
        sheet.width = SW; sheet.height = SH;
        var sx = sheet.getContext("2d");
        sx.fillStyle = "#fff"; sx.fillRect(0, 0, SW, SH);

        var inner = Promise.resolve();
        if (nup === 1) {
          inner = inner.then(function () {
            onProgress(++done, nums.length);
            return renderPageCanvas(doc, group[0], SW, SH);
          }).then(function (c) {
            sx.drawImage(c, (SW - c.width) / 2, (SH - c.height) / 2);
            c.width = c.height = 0;
          });
        } else {
          // A4よこ（2339×1654）を左右半分ずつに分けて、それぞれに1ページ
          var LW = SH, LH = SW, gap = Math.round(40 * k), pad = Math.round(30 * k);
          var halfW = (LW - pad * 2 - gap) / 2, halfH = LH - pad * 2;
          // よこの絵を時計まわりに90°回して、たての紙に描く（1ページ目が上、2ページ目が下）
          sx.translate(SW, 0);
          sx.rotate(Math.PI / 2);
          group.forEach(function (n, k) {
            inner = inner.then(function () {
              onProgress(++done, nums.length);
              return renderPageCanvas(doc, n, halfW, halfH);
            }).then(function (c) {
              var x0 = pad + k * (halfW + gap);
              sx.drawImage(c, x0 + (halfW - c.width) / 2, pad + (halfH - c.height) / 2);
              c.width = c.height = 0;
            });
          });
          // まん中に細い区切り線
          inner = inner.then(function () {
            sx.strokeStyle = "#d0d0d0"; sx.lineWidth = 2; sx.setLineDash([10, 10]);
            sx.beginPath(); sx.moveTo(LW / 2, pad); sx.lineTo(LW / 2, LH - pad); sx.stroke();
          });
        }

        return inner.then(function () {
          if (cfg.mono) { sx.setTransform(1, 0, 0, 1, 0, 0); toGray(sx, SW, SH); }
          return new Promise(function (ok) { sheet.toBlob(ok, "image/jpeg", cfg.draft ? 0.8 : 0.92); });
        }).then(function (blob) {
          sheet.width = sheet.height = 0;
          var url = URL.createObjectURL(blob);
          printUrls.push(url);
          var box = document.createElement("div");
          box.className = "print-page";
          var img = new Image();
          img.alt = "";
          box.appendChild(img);
          area.appendChild(box);
          return new Promise(function (ok) { img.onload = img.onerror = ok; img.src = url; });
        });
      });
    });
    return chain.then(function () { return sheets.length; });
  }

  // given：画面に出していないPDF（英検の解説）を印刷するとき { doc, material }
  function openPrintSheet(given) {
    var task = given || currentPdfTask;
    if (!task || !task.doc) return;
    if (task.material && task.material.noPrint) return;
    var doc = task.doc;
    var n = doc.numPages;
    var d = deviceInfo();

    // まとめて見る：単元ごとにえらぶ。はじめは、いま見ている単元だけ（全部だと枚数が多いため）
    var parts = task.material && task.material.bundle ? task.material.bundle.parts : null;
    var first = parts ? parts[Math.max(0, task.curPart ? task.curPart() : 0)] : null;
    function inPart(p, num) { return num > p.off && num <= p.off + p.n; }

    loadPrintCfg().then(function (cfg) {
      if (!given && currentPdfTask !== task) return;
      var help = printHelp(cfg, d, first ? first.src : task.material && task.material.open);
      var chips = "";
      for (var i = 1; i <= n; i++) {
        chips += '<button type="button" class="pg-chip" data-pg="' + i + '" aria-pressed="' + (!first || inPart(first, i)) + '">' + i + "</button>";
      }

      var s = openGuideSheet("printSheet", "教室のプリンターで印刷", help.top +
        '<div class="pset"><b class="pset-title">印刷の設定</b>' +
        '<div class="pset-row"><span class="pset-label">色</span><div class="pset-seg" data-key="color">' +
          '<button type="button" data-v="color">カラー</button>' +
          '<button type="button" data-v="mono">白黒</button>' +
          '</div></div>' +
        '<div class="pset-row"><span class="pset-label">割り付け</span><div class="pset-seg" data-key="nup">' +
          '<button type="button" data-v="1">1枚に1ページ</button>' +
          '<button type="button" data-v="2">2in1</button>' +
          '</div></div>' +
        '<div class="pset-row"><span class="pset-label">品質</span><div class="pset-seg" data-key="quality">' +
          '<button type="button" data-v="draft">はやい</button>' +
          '<button type="button" data-v="fine">きれい</button>' +
          '</div></div>' +
        '<p class="guide-small" id="psetHint"></p></div>' +
        '<div class="pg-pick"><div class="pg-pick-head"><b>印刷するページ</b>' +
        '<button type="button" class="pg-all" id="pgAll">すべて外す</button></div>' +
        (parts ? '<p class="guide-small">単元をおすと、えらぶ／外すを切りかえます。</p><div class="pg-parts" id="pgParts">' + parts.map(function (p, i) {
          return '<button type="button" class="pg-chip pg-name" data-part="' + i + '">' + esc((p.code ? p.code + "　" : "") + p.text) + "<small>" + p.n + "ページ</small></button>";
        }).join("") + "</div>" : "") +
        '<div class="pg-range"><input type="text" id="pgRange" inputmode="numeric" autocomplete="off" placeholder="例：1-3,5">' +
        '<button type="button" class="pg-range-go" id="pgRangeGo">この範囲にする</button></div>' +
        '<div class="pg-chips" id="pgChips">' + chips + "</div>" +
        '<p class="guide-small" id="pgCount"></p></div>' +
        '<button type="button" class="qr-copy big" id="printGo">印刷する</button>' +
        help.bottom);
      wireTabs(s.el);

      var chipBox = document.getElementById("pgChips");
      var allBtn = document.getElementById("pgAll");
      var count = document.getElementById("pgCount");
      var go = document.getElementById("printGo");
      // 生徒がえらぶ設定（はじめは print.json の設定）
      var opt = { nup: cfg.nup, mono: cfg.mono, draft: cfg.draft };
      var hint = document.getElementById("psetHint");
      function paintSeg() {
        var cur = { color: opt.mono ? "mono" : "color", nup: String(opt.nup), quality: opt.draft ? "draft" : "fine" };
        s.el.querySelectorAll(".pset-seg").forEach(function (g) {
          g.querySelectorAll("button").forEach(function (b) {
            b.setAttribute("aria-pressed", String(b.getAttribute("data-v") === cur[g.getAttribute("data-key")]));
          });
        });
        hint.innerHTML = (opt.nup === 2 ? "<b>2in1</b>：1枚の紙に2ページ（上下にならびます）。" : "") +
          "印刷画面の「カラー／白黒」「割り付け」は変えなくてOK。" +
          (opt.mono ? "<br>印刷画面に「白黒」「モノクロ」があればオンにすると、さらに速くなります。" : "");
      }
      s.el.querySelectorAll(".pset-seg").forEach(function (g) {
        g.addEventListener("click", function (e) {
          var b = e.target.closest("button");
          if (!b) return;
          var key = g.getAttribute("data-key"), v = b.getAttribute("data-v");
          if (key === "color") opt.mono = v === "mono";
          if (key === "nup") opt.nup = Number(v);
          if (key === "quality") opt.draft = v === "draft";
          paintSeg(); refresh();
        });
      });
      // 「1-3,5」のような範囲でページをえらぶ
      var rangeIn = document.getElementById("pgRange");
      function applyRange() {
        var txt = rangeIn.value.replace(/[０-９]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0xFEE0); })
          .replace(/[ー－〜～~]/g, "-").replace(/[、，,\s]+/g, ",");
        var set = {}, ok = false;
        txt.split(",").forEach(function (part) {
          var m = part.match(/^(\d+)(?:-(\d+))?$/);
          if (!m) return;
          var a = Number(m[1]), b = m[2] ? Number(m[2]) : a;
          if (a > b) { var t = a; a = b; b = t; }
          for (var i = Math.max(1, a); i <= Math.min(n, b); i++) { set[i] = true; ok = true; }
        });
        if (!ok) { rangeIn.focus(); rangeIn.select(); return; }
        chipBox.querySelectorAll(".pg-chip").forEach(function (c) {
          c.setAttribute("aria-pressed", String(!!set[c.getAttribute("data-pg")]));
        });
        refresh();
      }
      document.getElementById("pgRangeGo").addEventListener("click", applyRange);
      rangeIn.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); applyRange(); } });
      paintSeg();
      var partBox = document.getElementById("pgParts");
      if (partBox) partBox.addEventListener("click", function (e) {
        var b = e.target.closest("[data-part]");
        if (!b) return;
        var pt = parts[Number(b.getAttribute("data-part"))], on = b.getAttribute("aria-pressed") !== "true";
        for (var x = pt.off + 1; x <= pt.off + pt.n; x++) chipBox.children[x - 1].setAttribute("aria-pressed", String(on));
        refresh();
      });
      function picked() {
        return Array.from(chipBox.querySelectorAll(".pg-chip")).filter(function (b) {
          return b.getAttribute("aria-pressed") === "true";
        }).map(function (b) { return Number(b.getAttribute("data-pg")); });
      }
      function refresh() {
        var p = picked();
        var paper = Math.ceil(p.length / opt.nup);
        count.textContent = (p.length === n ? "全部で " + n + " ページ" : p.length + " ページえらんでいます（全部で " + n + " ページ）") +
          " → " + (opt.mono ? "白黒" : "カラー") + "・" + (opt.nup === 2 ? "2in1で " : "") + "A4用紙 " + paper + " 枚";
        allBtn.textContent = p.length === n ? "すべて外す" : "すべてえらぶ";
        go.disabled = p.length === 0;
        if (!parts) return;
        if (paper > 40) count.textContent += "。枚数が多いので、単元をへらすのがおすすめです。";
        // えらんでいる単元のページだけ、番号を出す
        parts.forEach(function (pt, i) {
          var k = p.filter(function (x) { return inPart(pt, x); }).length;
          partBox.querySelector('[data-part="' + i + '"]').setAttribute("aria-pressed", k === pt.n ? "true" : k ? "mixed" : "false");
          for (var x = pt.off + 1; x <= pt.off + pt.n; x++) chipBox.children[x - 1].hidden = !k;
        });
      }
      chipBox.addEventListener("click", function (e) {
        var b = e.target.closest(".pg-chip");
        if (!b) return;
        b.setAttribute("aria-pressed", String(b.getAttribute("aria-pressed") !== "true"));
        refresh();
      });
      allBtn.addEventListener("click", function () {
        var on = picked().length !== n;
        chipBox.querySelectorAll(".pg-chip").forEach(function (b) { b.setAttribute("aria-pressed", String(on)); });
        refresh();
      });
      refresh();

      go.addEventListener("click", function () {
        var nums = picked();
        if (!nums.length) return;
        go.disabled = true;
        buildPrintPages(doc, nums, opt, function (i, total) {
          go.textContent = "じゅんび中… " + i + " / " + total;
        }).then(function () {
          s.close();
          setTimeout(function () { window.print(); }, 60);
        }).catch(function () {
          go.disabled = false;
          go.textContent = "印刷する";
          clearPrintArea();
          alert("印刷のじゅんびができませんでした。「プリンターが出てこないとき」の方法をためしてください。");
        });
      });
    });
  }

  /* ---------------- その他 ---------------- */
  function updateBarHeight() {
    document.documentElement.style.setProperty("--bar-h", navBar.offsetHeight + "px");
  }
  window.addEventListener("resize", function () { updateBarHeight(); sizeDriveFrame(); });

  backBtn.addEventListener("click", goUp);
  document.getElementById("brandLink").addEventListener("click", function (e) { e.preventDefault(); go(null); });
  window.addEventListener("popstate", function () { render(true); });

  if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("sw.js").catch(function () {});
    });
  }

  loadData().then(function () {
    var r = routeFromURL();
    history.replaceState({ app: true, depth: depthOf(r.subject, r.unit, r.topic, r.folder) }, "", location.href);
    render(false);
  });
})();
