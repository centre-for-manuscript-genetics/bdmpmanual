(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");
  var root = document.body.getAttribute("data-root") || "./";

  // Tabs ------------------------------------------------------------------
  function selectTab(btn, focus) {
    var tabs = btn.closest(".tabs");
    tabs.querySelectorAll(":scope > .tab-list > button").forEach(function (b) {
      var on = b === btn;
      b.setAttribute("aria-selected", on ? "true" : "false");
      b.tabIndex = on ? 0 : -1;
      document.getElementById(b.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) btn.focus();
  }

  document.querySelectorAll(".tab-list").forEach(function (list) {
    var buttons = Array.prototype.slice.call(list.querySelectorAll("button"));
    buttons.forEach(function (b, i) {
      b.tabIndex = b.getAttribute("aria-selected") === "true" ? 0 : -1;
      b.addEventListener("click", function () { selectTab(b); });
      b.addEventListener("keydown", function (e) {
        var n = null;
        if (e.key === "ArrowRight") n = buttons[(i + 1) % buttons.length];
        if (e.key === "ArrowLeft") n = buttons[(i - 1 + buttons.length) % buttons.length];
        if (n) { e.preventDefault(); selectTab(n, true); }
      });
    });
  });

  // Open the tab (or anchor) named in the URL hash; case-insensitive fallback.
  function openHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    if (!el) {
      var lower = id.toLowerCase();
      el = Array.prototype.find.call(document.querySelectorAll("[id]"), function (x) {
        return x.id.toLowerCase() === lower;
      });
    }
    if (!el) return;
    var pane = el.closest(".tab-pane");
    while (pane) {
      var btn = document.getElementById(pane.id + "-tab");
      if (btn) selectTab(btn);
      pane = pane.parentElement && pane.parentElement.closest(".tab-pane");
    }
    el.scrollIntoView();
  }
  window.addEventListener("hashchange", openHash);
  openHash();

  // Mobile menu -----------------------------------------------------------
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("topnav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Search ----------------------------------------------------------------
  var input = document.getElementById("search");
  var results = document.getElementById("search-results");
  var index = window.SEARCH_INDEX || [];
  var active = -1;

  function esc(s) {
    return s.replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }
  function mark(text, terms) {
    var out = esc(text);
    terms.forEach(function (t) {
      var re = new RegExp("(" + esc(t).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig");
      out = out.replace(re, "<mark>$1</mark>");
    });
    return out;
  }

  function search(q) {
    var terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!terms.length) return [];
    var hits = [];
    index.forEach(function (p) {
      var t = p.t.toLowerCase(), x = p.x.toLowerCase(), score = 0;
      for (var i = 0; i < terms.length; i++) {
        var term = terms[i], bare = term.replace(/[<>/]/g, "");
        var inTitle = t.indexOf(term) >= 0 || (bare && t.replace(/[<>/]/g, "") === bare);
        var inText = x.indexOf(term) >= 0;
        if (!inTitle && !inText) return;
        if (bare && t.replace(/[<>/]/g, "") === bare) score += 100;
        else if (inTitle) score += 20;
        if (inText) score += 1 + Math.min(x.split(term).length - 1, 10) / 10;
      }
      var pos = x.indexOf(terms[0]);
      var snip = pos >= 0 ? p.x.substr(Math.max(0, pos - 50), 140) : p.x.substr(0, 140);
      hits.push({ p: p, score: score, snip: (pos > 50 ? "…" : "") + snip + "…" });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    return hits.slice(0, 12).map(function (h) { h.terms = terms; return h; });
  }

  function show(q) {
    var hits = search(q);
    active = -1;
    if (!q.trim()) { results.hidden = true; return; }
    results.innerHTML = hits.length ? hits.map(function (h) {
      return '<li><a href="' + root + h.p.u + '"><span class="r-title">' + esc(h.p.t) + "</span>" +
        (h.p.s ? '<span class="r-sec">' + esc(h.p.s) + "</span>" : "") +
        '<span class="r-snip">' + mark(h.snip, h.terms) + "</span></a></li>";
    }).join("") : '<li class="r-empty">No pages found.</li>';
    results.hidden = false;
  }

  if (input && results) {
    input.addEventListener("input", function () { show(input.value); });
    input.addEventListener("focus", function () { if (input.value) show(input.value); });
    input.addEventListener("keydown", function (e) {
      var links = results.querySelectorAll("a");
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (!links.length) return;
        active = (active + (e.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
        links.forEach(function (l, i) { l.classList.toggle("active", i === active); });
        links[active].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter") {
        var target = links[active >= 0 ? active : 0];
        if (target) location.href = target.href;
      } else if (e.key === "Escape") {
        results.hidden = true; input.blur();
      }
    });
    document.addEventListener("click", function (e) {
      if (!e.target.closest(".search")) results.hidden = true;
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "/" && document.activeElement !== input && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) {
        e.preventDefault(); input.focus();
      }
    });
  }
})();
