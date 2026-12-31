(function () {
  "use strict";
  var LS = window.localStorage;
  var DATA_URL = window.RECIPES_URL || "data/recipes.json";
  var BUNDLED = window.BUNDLED_URL || "data/recipes.json";
  var lang = LS.getItem("lang") || "ar";
  var R = [], byId = {};
  var favs = JSON.parse(LS.getItem("favs") || "[]");
  var recent = JSON.parse(LS.getItem("recent") || "[]");
  var app = document.getElementById("app");
  var CATS = ["oriental", "cake", "cold", "western", "cookies"];
  var FILTERS = ["all", "oriental", "cake", "cold", "western", "cookies", "quick", "healthy"];
  var chipSel = "all";
  var shown = 0; // how many home-list recipes are visible; 0 means the default for the current chip

  // ---------------------------------------------------------------- helpers
  function T(k, v) {
    var s = (STR[lang] && STR[lang][k]) || STR.ar[k] || k;
    if (v) for (var x in v) s = s.split("{" + x + "}").join(v[x]);
    return s;
  }
  function L(o) { return (o && (o[lang] || o.ar || o.en)) || ""; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function hash(s) { var h = 0; for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0; return Math.abs(h); }
  function norm(s) { // search: ignore diacritics and letter forms
    return String(s).toLowerCase().replace(/[\u064B-\u0652\u0670\u0640]/g, "").replace(/[أإآا]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه");
  }
  function fmtTime(m) {
    if (m < 60) return T("minutes", { n: m });
    var h = Math.floor(m / 60), r = m % 60;
    return r ? T("hours_min", { h: h, m: r }) : T("hours", { h: h });
  }
  function fmtPeople(n) { return n === 1 ? T("person1") : n === 2 && lang === "ar" ? T("person2") : T("people", { n: n }); }
  function toast(t) {
    var el = document.querySelector(".toast");
    el.textContent = t; el.classList.add("on");
    clearTimeout(el._t); el._t = setTimeout(function () { el.classList.remove("on"); }, 1800);
  }
  var ICON = {
    home: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></svg>',
    search: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>',
    heart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 20s-7-4.4-9-9a4.8 4.8 0 0 1 9-3 4.8 4.8 0 0 1 9 3c-2 4.6-9 9-9 9z"/></svg>',
    grid: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/></svg>',
    back: '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    share: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 8l5-5 5 5M5 14v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5"/></svg>'
  };

  // ---------------------------------------------------------------- illustrations
  var PAL = [["#e9a85a", "#f6d39a", "#c98a4a"], ["#d9774e", "#f3b98b", "#a95a36"], ["#c9945f", "#efd5ae", "#8c6239"],
    ["#e58c8a", "#f8cfc4", "#b45c5a"], ["#7a4a2e", "#a8693f", "#e2b07a"], ["#efb34b", "#fbe3a5", "#c7832a"]];
  var TONE = ["#f6e3c8", "#f8dcc9", "#efe1cc", "#f7d9d5", "#ead6c4", "#f8e7c0"];
  function art(r) {
    var p = PAL[hash(r.id) % PAL.length], a = p[0], b = p[1], c = p[2], k = r.art || "cake";
    var nut = '<circle cx="80" cy="74" r="4" fill="#7cb342"/><circle cx="110" cy="80" r="4" fill="#7cb342"/><circle cx="130" cy="72" r="3.5" fill="#7cb342"/>';
    var s = '<svg class="art" viewBox="0 0 200 140" aria-hidden="true">';
    if (k === "kunafa") {
      s += '<ellipse cx="100" cy="106" rx="88" ry="26" fill="' + c + '"/><ellipse cx="100" cy="89" rx="80" ry="26" fill="' + a + '"/><ellipse cx="100" cy="81" rx="80" ry="26" fill="' + b + '"/><g stroke="' + a + '" stroke-width="3" opacity=".6" fill="none">';
      for (var i = 0; i < 10; i++) s += '<path d="M' + (40 + i * 12) + " " + (73 + (i % 3) * 4) + ' q6 6 12 0"/>';
      s += "</g>" + nut;
    } else if (k === "tray") {
      s += '<rect x="30" y="46" width="140" height="70" rx="10" fill="' + c + '"/><g fill="' + b + '">';
      for (var j = 0; j < 8; j++) s += '<rect x="' + (37 + (j % 4) * 33) + '" y="' + (52 + Math.floor(j / 4) * 31) + '" width="28" height="26" rx="4"/>';
      s += '</g><g fill="' + a + '">';
      for (j = 0; j < 8; j++) s += '<circle cx="' + (51 + (j % 4) * 33) + '" cy="' + (65 + Math.floor(j / 4) * 31) + '" r="4"/>';
      s += "</g>";
    } else if (k === "cup") {
      s += '<path d="M60 40 L140 40 L128 122 L72 122 Z" fill="' + b + '" opacity=".95"/><path d="M63 56 L137 56 L133 84 L67 84 Z" fill="' + a + '"/><ellipse cx="100" cy="40" rx="42" ry="10" fill="#fff" opacity=".92"/><circle cx="112" cy="31" r="7" fill="#e53935"/>';
    } else if (k === "cookie") {
      s += '<circle cx="78" cy="78" r="38" fill="' + a + '"/><circle cx="128" cy="86" r="32" fill="' + b + '"/><g fill="' + c + '"><circle cx="66" cy="70" r="5"/><circle cx="88" cy="88" r="5"/><circle cx="80" cy="62" r="4"/><circle cx="124" cy="80" r="4"/><circle cx="136" cy="96" r="5"/></g>';
    } else if (k === "roll") {
      s += '<rect x="30" y="60" width="140" height="52" rx="26" fill="' + a + '"/><circle cx="56" cy="86" r="26" fill="' + b + '"/><path d="M56 86 m-16 0 a16 16 0 1 0 32 0 a10 10 0 1 0 -20 0 a5 5 0 1 0 10 0" fill="none" stroke="' + c + '" stroke-width="5"/><path d="M80 60 q10 -10 20 0 q10 -10 20 0 q10 -10 20 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>';
    } else if (k === "ball") {
      s += '<ellipse cx="100" cy="118" rx="76" ry="12" fill="' + c + '" opacity=".45"/>';
      [[62, 92, 22], [104, 98, 22], [146, 92, 20], [84, 64, 20], [126, 66, 20]].forEach(function (q, n) {
        s += '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + q[2] + '" fill="' + (n % 2 ? b : a) + '"/><path d="M' + (q[0] - 10) + " " + (q[1] - 6) + ' q10 -8 20 0" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>';
      });
    } else if (k === "pie") {
      s += '<ellipse cx="100" cy="98" rx="84" ry="30" fill="' + c + '"/><ellipse cx="100" cy="90" rx="76" ry="26" fill="' + b + '"/><g fill="#e53935">';
      [[70, 86], [96, 80], [124, 88], [110, 98], [82, 98], [140, 84]].forEach(function (q) { s += '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="7"/>'; });
      s += "</g>";
    } else if (k === "donut") {
      s += '<circle cx="100" cy="80" r="50" fill="' + c + '"/><circle cx="100" cy="76" r="46" fill="' + a + '"/><circle cx="100" cy="78" r="16" fill="' + TONE[0] + '"/><g stroke="#fff" stroke-width="4" stroke-linecap="round"><path d="M74 58l6 4"/><path d="M118 52l5 -4"/><path d="M128 84l6 2"/><path d="M76 98l-4 5"/><path d="M104 112l3 5"/></g>';
    } else if (k === "glass") {
      s += '<path d="M66 30 L134 30 L124 118 Q100 128 76 118 Z" fill="#fff" opacity=".55"/><path d="M70 50 L130 50 L127 74 L73 74 Z" fill="' + a + '"/><path d="M73 74 L127 74 L124 98 L76 98 Z" fill="' + b + '"/><path d="M76 98 L124 98 L123 112 Q100 120 77 112 Z" fill="' + c + '"/><circle cx="100" cy="40" r="12" fill="#fff"/><circle cx="104" cy="30" r="6" fill="#e53935"/>';
    } else { // cake slice
      s += '<ellipse cx="100" cy="120" rx="70" ry="10" fill="' + c + '" opacity=".5"/><path d="M40 110 L100 30 L160 110 Z" fill="' + b + '"/><path d="M40 110 L160 110 L160 88 L40 88 Z" fill="' + a + '"/><path d="M58 85 L142 85" stroke="#fff" stroke-width="6" opacity=".85"/><circle cx="100" cy="28" r="9" fill="#e53935"/>';
    }
    return s + "</svg>";
  }
  function tone(r) { return TONE[hash(r.id) % TONE.length]; }

  // ---------------------------------------------------------------- data
  function load() {
    app.innerHTML = '<div class="skel"></div><div class="skel" style="height:80px"></div><div class="skel" style="height:80px"></div>';
    var cached = LS.getItem("rx");
    if (cached) { try { setData(JSON.parse(cached)); route(); } catch (e) {} }
    fetch(DATA_URL, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (d) {
        var fresh = JSON.stringify(d);
        if (fresh !== cached) { try { LS.setItem("rx", fresh); } catch (e) {} setData(d); route(); }
      })
      .catch(function () {
        if (cached) return;
        if (BUNDLED !== DATA_URL) {
          fetch(BUNDLED).then(function (r) { return r.json(); }).then(function (d) { setData(d); route(); }).catch(fail);
        } else fail();
      });
  }
  function fail() {
    app.innerHTML = '<div class="empty"><span class="big">🍰</span>' + esc(T("loading_err")) + '<br><br><button class="pill" id="retry">' + esc(T("retry")) + "</button></div>";
    document.getElementById("retry").onclick = load;
  }
  function setData(d) {
    R = d.recipes || d; byId = {};
    R.forEach(function (r) { byId[r.id] = r; r._s = norm(r.t.ar + " " + r.t.en + " " + r.ing.map(function (i) { return i[2] + " " + i[3]; }).join(" ")); });
  }
  function match(r, f) {
    if (f === "all") return true;
    if (f === "quick") return r.time <= 20;
    if (f === "healthy") return (r.tags || []).indexOf("healthy") >= 0;
    return r.cat === f;
  }
  function daily() { var d = new Date(); var n = d.getFullYear() * 400 + d.getMonth() * 32 + d.getDate(); return R[(n * 7919) % R.length]; }
  function picks(n) { var d = new Date().getDate(); return R.filter(function (r, i) { return (i * 13 + d) % 11 === 0; }).slice(0, n); }

  // ---------------------------------------------------------------- pieces
  function metaLine(r) { return fmtTime(r.time) + " • " + T("d" + r.diff); }
  function item(r) {
    var f = favs.indexOf(r.id) >= 0;
    return '<a class="item" href="#/r/' + r.id + '"><div class="thumb" style="background:' + tone(r) + '">' + art(r) + '</div><div class="it"><b>' +
      esc(L(r.t)) + "</b><span>" + esc(metaLine(r)) + '</span></div><button class="heart" data-fav="' + r.id + '" aria-label="fav">' + (f ? "♥" : "♡") + "</button></a>";
  }
  function nav(on) {
    var b = [["home", "#/", "nav_home", ICON.home], ["search", "#/search", "nav_search", ICON.search], ["fav", "#/fav", "nav_fav", ICON.heart], ["cats", "#/cats", "nav_cats", ICON.grid]];
    return '<nav class="nav"><div class="in">' + b.map(function (x) {
      return '<button class="' + (x[0] === on ? "on" : "") + '" data-go="' + x[1] + '">' + x[3] + "<span>" + esc(T(x[2])) + "</span></button>";
    }).join("") + "</div></nav>";
  }
  function chips(sel) {
    return '<div class="chips">' + FILTERS.map(function (f) {
      return '<button class="chip' + (f === sel ? " on" : "") + '" data-chip="' + f + '">' + esc(f === "all" ? T("all") : T((f === "quick" || f === "healthy" ? "f_" : "cat_") + f)) + "</button>";
    }).join("") + "</div>";
  }
  function langBtn() { return '<button class="pill" data-lang>' + T("lang_btn") + "</button>"; }

  // ---------------------------------------------------------------- views
  function home() {
    var d = daily();
    var all;
    if (chipSel === "all") { var p = picks(8); all = p.concat(R.filter(function (r) { return p.indexOf(r) < 0; })); }
    else all = R.filter(function (r) { return match(r, chipSel); });
    var n = shown || (chipSel === "all" ? 8 : 20), list = all.slice(0, n);
    return '<div class="view"><div class="top"><div><div class="hello">' + esc(T("hello")) + '</div><div class="title h">' + esc(T("ask")) + "</div></div>" + langBtn() + "</div>" +
      '<a class="search" href="#/search">' + ICON.search + '<input readonly tabindex="-1" placeholder="' + esc(T("search")) + '"></a>' + chips(chipSel) +
      (chipSel === "all" ? '<div class="sec"><span class="h">' + esc(T("today")) + "</span><span>" + esc(T("count", { n: R.length })) + "</span></div>" +
        '<a class="hero" href="#/r/' + d.id + '"><div class="tx"><b class="h">' + esc(L(d.t)) + "</b><small>" + esc(fmtTime(d.time) + " • " + fmtPeople(d.serves)) +
        '</small><span class="badge">' + esc(T("cook_now")) + "</span></div>" + art(d) + "</a>" +
        '<div class="sec"><span class="h">' + esc(T("picks")) + '</span><a href="#/cats">' + esc(T("see_all")) + "</a></div>"
        : '<div class="sec"><span class="h">' + esc(T(chipSel === "quick" || chipSel === "healthy" ? "f_" + chipSel : "cat_" + chipSel)) + "</span><span>" + esc(T("count", { n: all.length })) + "</span></div>") +
      '<div class="list">' + list.map(item).join("") + "</div>" +
      (n < all.length ? '<button class="more" data-more="' + n + '">' + esc(T("show_more")) + "</button>" : "") + "</div>" + nav("home");
  }
  function search(q) {
    q = q || "";
    var nq = norm(q.trim()), words = nq.split(/\s+/).filter(Boolean);
    var res = words.length ? R.filter(function (r) { return words.every(function (w) { return r._s.indexOf(w) >= 0; }); }) : [];
    var body;
    if (!words.length) {
      body = recent.length ? '<div class="sec"><span class="h">' + esc(T("recent")) + '</span><button data-clear>' + esc(T("clear")) + '</button></div><div class="chips" style="flex-wrap:wrap">' +
        recent.map(function (x) { return '<button class="chip" data-q="' + esc(x) + '">' + esc(x) + "</button>"; }).join("") + "</div>" : "";
      body += '<div class="sec"><span class="h">' + esc(T("picks")) + '</span></div><div class="list">' + picks(6).map(item).join("") + "</div>";
    } else if (!res.length) body = '<div class="empty"><span class="big">🔍</span>' + esc(T("no_results", { q: q })).replace(/\n/g, "<br>") + "</div>";
    else body = '<div class="sec"><span class="h">' + esc(T("results", { n: res.length })) + '</span></div><div class="list">' + res.map(item).join("") + "</div>";
    return '<div class="view"><div class="top"><div class="title h">' + esc(T("nav_search")) + "</div>" + langBtn() + '</div><label class="search">' + ICON.search +
      '<input id="q" type="search" enterkeyhint="search" autocomplete="off" placeholder="' + esc(T("search")) + '" value="' + esc(q) + '"></label><div id="sres">' + body + "</div></div>" + nav("search");
  }
  function favView() {
    var list = favs.map(function (id) { return byId[id]; }).filter(Boolean);
    return '<div class="view"><div class="top"><div class="title h">' + esc(T("nav_fav")) + "</div>" + langBtn() + "</div>" +
      (list.length ? '<div class="sec"><span>' + esc(T("count", { n: all.length })) + '</span></div><div class="list">' + list.map(item).join("") + "</div>"
        : '<div class="empty"><span class="big">♡</span>' + esc(T("fav_empty")).replace(/\n/g, "<br>") + "</div>") + "</div>" + nav("fav");
  }
  function catsView() {
    var tiles = CATS.concat(["quick", "healthy"]).map(function (c) {
      var list = R.filter(function (r) { return match(r, c); });
      var sample = list[0] || R[0];
      return '<button class="catcard" style="background:' + tone(sample) + '" data-cat="' + c + '"><b>' + esc(T((c === "quick" || c === "healthy" ? "f_" : "cat_") + c)) + "</b><span>" + esc(T("count", { n: all.length })) + "</span>" + art(sample) + "</button>";
    }).join("");
    return '<div class="view"><div class="top"><div class="title h">' + esc(T("cats_title")) + "</div>" + langBtn() + '</div><div class="sec"></div><div class="grid2">' + tiles + "</div></div>" + nav("cats");
  }

  // ---------------------------------------------------------------- recipe
  var cur = null, servings = 0, tab = "ing", checked = {};
  function nice(x, unit) {
    if (x == null) return "";
    if (unit === "g" || unit === "ml") { if (x >= 100) x = Math.round(x / 5) * 5; else x = Math.round(x); return String(x); }
    if (unit === "pc" || unit === "pack" || unit === "can") { var h = Math.round(x * 2) / 2; if (h < 0.5) h = 0.5; return frac(h); }
    return frac(Math.round(x * 4) / 4 || 0.25);
  }
  function frac(x) {
    var w = Math.floor(x), f = x - w, s = { 0.25: "¼", 0.5: "½", 0.75: "¾" }[Math.round(f * 100) / 100] || "";
    if (!s && f > 0) return String(Math.round(x * 10) / 10);
    return (w ? String(w) : "") + s || "0";
  }
  function qty(i) {
    var q = i[0], u = i[1];
    if (q == null) return T("to_taste");
    var x = q * servings / cur.serves, n = nice(x, u), ut = T("u_" + u);
    var whole = parseFloat(n);
    if (lang === "ar" && String(whole) === n && whole >= 3 && whole <= 10 && STR.ar["u_" + u + "_pl"]) ut = STR.ar["u_" + u + "_pl"];
    return ut ? n + " " + ut : n;
  }
  function recipe(id) {
    var r = byId[id];
    if (!r) return home();
    if (cur !== r) { cur = r; servings = r.serves; tab = "ing"; checked = JSON.parse(LS.getItem("chk_" + id) || "{}"); }
    var f = favs.indexOf(r.id) >= 0;
    var ing = '<ul class="ing">' + r.ing.map(function (i, n) {
      return '<li data-chk="' + n + '" class="' + (checked[n] ? "done" : "") + '"><span class="box">' + (checked[n] ? "✓" : "") + '</span><span class="q">' + esc(qty(i)) + "</span><span>" + esc(lang === "en" ? i[3] : i[2]) + "</span></li>";
    }).join("") + "</ul>";
    var steps = '<ol class="steps">' + r.steps.map(function (s, n) {
      return "<li><div>" + esc(lang === "en" ? s[1] : s[0]) + (s[2] ? '<br><button class="timer" data-timer="' + n + '">⏱ ' + esc(T("timer", { t: fmtTime(s[2]) })) + "</button>" : "") + "</div></li>";
    }).join("") + "</ol>" + (r.tip ? '<div class="tip"><b>💡 ' + esc(T("tip")) + ":</b> " + esc(L(r.tip)) + "</div>" : "");
    return '<div class="view"><div class="rh" style="background:' + tone(r) + '">' + art(r) +
      '<a class="rbtn back" href="#/" data-back>' + ICON.back + '</a><button class="rbtn fav" data-fav="' + r.id + '">' + (f ? "♥" : "♡") + '</button><button class="rbtn share" data-share>' + ICON.share + "</button></div>" +
      '<div class="sheet"><h1 class="h">' + esc(L(r.t)) + '</h1><div class="meta"><span>⏱ ' + esc(fmtTime(r.time)) + "</span><span>🔥 " + esc(T("d" + r.diff)) + "</span><span>" + esc(T("cat_" + r.cat)) + "</span>" +
      ((r.tags || []).indexOf("healthy") >= 0 ? "<span>" + esc(T("f_healthy")) + "</span>" : "") + "</div>" +
      '<div class="serv"><span>' + esc(T("serves")) + '</span><div class="step"><button data-sv="-1">−</button><span>' + servings + '</span><button data-sv="1">+</button></div></div>' +
      '<div class="tabs"><button data-tab="ing" class="' + (tab === "ing" ? "on" : "") + '">' + esc(T("ingredients")) + '</button><button data-tab="steps" class="' + (tab === "steps" ? "on" : "") + '">' + esc(T("steps")) + "</button></div>" +
      (tab === "ing" ? ing : steps) + '<div class="cookbar"><button class="cookbtn" data-cook>▶ ' + esc(T("start_cook")) + "</button></div></div></div>" + nav("");
  }

  // Plain-text copy of a recipe, used by the app's share button.
  function recipeText(r) {
    var en = lang === "en", out = [L(r.t), fmtTime(r.time) + " • " + fmtPeople(r.serves), "", T("ingredients") + ":"];
    r.ing.forEach(function (g) { out.push("• " + (g[0] == null ? "" : qty(g) + " ") + (en ? g[3] : g[2])); });
    out.push("", T("steps") + ":");
    r.steps.forEach(function (s, i) { out.push((i + 1) + ". " + (en ? s[1] : s[0])); });
    out.push("", T("app"));
    return out.join("\n");
  }

  // ---------------------------------------------------------------- cook mode
  var wake = null;
  function cookMode(r) {
    var i = 0, el = document.createElement("div");
    el.className = "cook";
    document.body.appendChild(el);
    try { if (window.Android) Android.keepOn(true); else if (navigator.wakeLock) navigator.wakeLock.request("screen").then(function (w) { wake = w; }); } catch (e) {}
    window.appBack = function () { close(); return true; };
    function draw() {
      var s = r.steps[i];
      el.innerHTML = '<div class="bar"><span>' + esc(L(r.t)) + '</span><button class="pill" data-x>' + esc(T("exit")) + '</button></div><div class="prog"><i style="width:' + ((i + 1) / r.steps.length * 100) + '%"></i></div>' +
        '<div class="num">' + esc(T("step_n", { i: i + 1, n: r.steps.length })) + '</div><div class="txt">' + esc(lang === "en" ? s[1] : s[0]) +
        (s[2] ? '<br><button class="timer" data-timer="' + i + '">⏱ ' + esc(T("timer", { t: fmtTime(s[2]) })) + "</button>" : "") + "</div>" +
        '<div class="nav2"><button data-p ' + (i ? "" : 'style="visibility:hidden"') + ">" + esc(T("prev")) + '</button><button class="next" data-n>' + esc(i === r.steps.length - 1 ? T("finish") : T("next")) + "</button></div>";
    }
    function close() { window.appBack = null; el.remove(); try { if (window.Android) Android.keepOn(false); } catch (e) {} if (wake) { try { wake.release(); } catch (e) {} wake = null; } }
    el.addEventListener("click", function (e) {
      var t = e.target.closest("button"); if (!t) return;
      if (t.hasAttribute("data-x")) close();
      else if (t.hasAttribute("data-p")) { i = Math.max(0, i - 1); draw(); }
      else if (t.hasAttribute("data-n")) { if (i === r.steps.length - 1) close(); else { i++; draw(); } }
      else if (t.hasAttribute("data-timer")) startTimer(t, r.steps[+t.getAttribute("data-timer")][2]);
    });
    var x0 = null;
    el.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    el.addEventListener("touchend", function (e) {
      if (x0 == null) return; var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) < 60) return;
      var fwd = lang === "ar" ? dx > 0 : dx < 0;
      if (fwd && i < r.steps.length - 1) i++; else if (!fwd && i > 0) i--; draw();
    });
    draw();
  }
  var timers = {};
  function beep() {
    try {
      var c = new (window.AudioContext || window.webkitAudioContext)();
      [0, 0.35, 0.7].forEach(function (d) { var o = c.createOscillator(), g = c.createGain(); o.frequency.value = 880; o.connect(g); g.connect(c.destination); g.gain.value = 0.2; o.start(c.currentTime + d); o.stop(c.currentTime + d + 0.2); });
    } catch (e) {}
    if (navigator.vibrate) navigator.vibrate([300, 150, 300]);
  }
  function startTimer(btn, mins) {
    var key = cur ? cur.id + btn.getAttribute("data-timer") : btn.getAttribute("data-timer");
    if (timers[key]) { clearInterval(timers[key]); delete timers[key]; btn.classList.remove("run"); btn.textContent = "⏱ " + T("timer", { t: fmtTime(mins) }); return; }
    var end = Date.now() + mins * 60000;
    btn.classList.add("run");
    timers[key] = setInterval(function () {
      var left = Math.max(0, end - Date.now()), m = Math.floor(left / 60000), s = Math.floor(left / 1000) % 60;
      if (document.body.contains(btn)) btn.textContent = "⏸ " + m + ":" + (s < 10 ? "0" : "") + s;
      if (!left) { clearInterval(timers[key]); delete timers[key]; btn.classList.remove("run"); btn.textContent = T("timer_done"); beep(); toast(T("timer_done")); }
    }, 500);
  }

  // ---------------------------------------------------------------- routing and events
  function route() {
    if (!R.length) return;
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
    document.title = T("app");
    var h = location.hash.slice(1) || "/", parts = h.split("/");
    var html;
    if (parts[1] === "r") html = recipe(parts[2]);
    else if (parts[1] === "search") html = search(decodeURIComponent(parts[2] || ""));
    else if (parts[1] === "fav") html = favView();
    else if (parts[1] === "cats") html = catsView();
    else html = home();
    app.innerHTML = html;
    if (parts[1] !== "r") cur = null;
    var q = document.getElementById("q");
    if (q) { q.focus(); q.setSelectionRange(q.value.length, q.value.length); }
  }
  var qTimer = null;
  document.addEventListener("input", function (e) {
    if (e.target.id !== "q") return;
    clearTimeout(qTimer);
    var v = e.target.value;
    qTimer = setTimeout(function () {
      history.replaceState(null, "", "#/search/" + encodeURIComponent(v));
      var tmp = document.createElement("div"); tmp.innerHTML = search(v);
      document.getElementById("sres").innerHTML = tmp.querySelector("#sres").innerHTML;
    }, 120);
  });
  document.addEventListener("change", function (e) {
    if (e.target.id !== "q") return;
    var v = e.target.value.trim(); if (!v) return;
    recent = [v].concat(recent.filter(function (x) { return x !== v; })).slice(0, 8);
    LS.setItem("recent", JSON.stringify(recent));
  });
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-fav],[data-go],[data-chip],[data-lang],[data-cat],[data-sv],[data-tab],[data-chk],[data-cook],[data-timer],[data-share],[data-back],[data-q],[data-clear],[data-more]");
    if (!t || t.closest(".cook")) return;
    if (t.hasAttribute("data-fav")) {
      e.preventDefault(); e.stopPropagation();
      var id = t.getAttribute("data-fav"), k = favs.indexOf(id);
      if (k >= 0) { favs.splice(k, 1); toast(T("fav_del")); } else { favs.unshift(id); toast(T("fav_add")); }
      LS.setItem("favs", JSON.stringify(favs)); t.textContent = favs.indexOf(id) >= 0 ? "♥" : "♡";
      if (location.hash === "#/fav") route();
    } else if (t.hasAttribute("data-go")) location.hash = t.getAttribute("data-go");
    else if (t.hasAttribute("data-chip")) { chipSel = t.getAttribute("data-chip"); shown = 0; route(); }
    else if (t.hasAttribute("data-more")) { shown = +t.getAttribute("data-more") + 20; route(); }
    else if (t.hasAttribute("data-cat")) { chipSel = t.getAttribute("data-cat"); shown = 0; location.hash = "#/"; route(); window.scrollTo(0, 0); }
    else if (t.hasAttribute("data-lang")) { lang = lang === "ar" ? "en" : "ar"; LS.setItem("lang", lang); route(); }
    else if (t.hasAttribute("data-sv")) { servings = Math.max(1, Math.min(40, servings + +t.getAttribute("data-sv"))); keepScroll(route); }
    else if (t.hasAttribute("data-tab")) { tab = t.getAttribute("data-tab"); keepScroll(route); }
    else if (t.hasAttribute("data-chk")) {
      var n = t.getAttribute("data-chk"); checked[n] = !checked[n]; LS.setItem("chk_" + cur.id, JSON.stringify(checked));
      t.classList.toggle("done", !!checked[n]); t.querySelector(".box").textContent = checked[n] ? "✓" : "";
    } else if (t.hasAttribute("data-cook")) cookMode(cur);
    else if (t.hasAttribute("data-timer")) startTimer(t, cur.steps[+t.getAttribute("data-timer")][2]);
    else if (t.hasAttribute("data-share")) {
      var url = location.href, title = L(cur.t);
      if (window.Android) { Android.share(title, recipeText(cur)); return; }
      if (navigator.share) navigator.share({ title: title, url: url }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { toast(T("copied")); });
    } else if (t.hasAttribute("data-back")) { if (history.length > 1) { e.preventDefault(); history.back(); } }
    else if (t.hasAttribute("data-q")) location.hash = "#/search/" + encodeURIComponent(t.getAttribute("data-q"));
    else if (t.hasAttribute("data-clear")) { recent = []; LS.setItem("recent", "[]"); route(); }
  });
  function keepScroll(fn) { var y = window.scrollY; fn(); window.scrollTo(0, y); }
  window.addEventListener("hashchange", function () { route(); if (location.hash.indexOf("#/search") !== 0) window.scrollTo(0, 0); });
  if (!window.IS_APP && "serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js").catch(function () {});
  load();
})();
