/* Shared behavior for website, app, and /go page. No tracking, no cookies, no storage. */
(function () {
  var root = document.documentElement.getAttribute("data-root") || "";
  var L = window.TMM_LINKS || {};

  function resolve(v) {
    if (!v) return "";
    if (/^(https?:|mailto:|tel:|sms:)/i.test(v)) return v;
    return root + v;
  }

  // Wire up every [data-link="key"] element from links.js
  document.querySelectorAll("[data-link]").forEach(function (el) {
    var key = el.getAttribute("data-link");
    var url = resolve(L[key]);
    if (key === "email" && L.email) url = "mailto:" + L.email;
    if (!url && el.hasAttribute("data-fallback")) {
      url = root + el.getAttribute("data-fallback");
      // The real destination changed, so update its label (e.g. "Google Form" becomes "On our website")
      var dest = el.querySelector("[data-dest-fallback]");
      if (dest) dest.textContent = dest.getAttribute("data-dest-fallback");
    }
    if (url) {
      el.setAttribute("href", url);
      // External links open in the same tab (NN/g + WCAG G200 guidance); the destination is named in the link text.
      if (/^https?:/i.test(url) && url.indexOf(location.host) === -1) el.setAttribute("rel", "noopener noreferrer");
    } else {
      // Placeholder state: no dead links
      el.removeAttribute("href");
      el.setAttribute("aria-disabled", "true");
      el.classList.add("is-pending");
      var note = el.querySelector(".pending-note");
      if (!note) {
        note = document.createElement("span");
        note.className = "pending-note";
        note.textContent = "Link coming soon";
        el.appendChild(note);
      }
      if (el.hasAttribute("data-hide-if-empty")) el.hidden = true;
    }
  });

  // Mobile nav toggle
  var btn = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("open", !open);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        btn.setAttribute("aria-expanded", "false");
        btn.focus();
      }
    });
  }

  // Quick exit: leaves to a neutral site and replaces history entry
  document.querySelectorAll("[data-quick-exit]").forEach(function (el) {
    el.addEventListener("click", function (e) {
      e.preventDefault();
      window.location.replace("https://www.google.com/search?q=weather");
    });
  });
  // Press Escape 3x quickly to quick-exit (pages with a quick-exit button only)
  if (document.querySelector("[data-quick-exit]")) {
    var presses = [];
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      var now = Date.now();
      presses = presses.filter(function (t) { return now - t < 1200; });
      presses.push(now);
      if (presses.length >= 3) window.location.replace("https://www.google.com/search?q=weather");
    });
  }

  // Home check-in: show the matching reply. Nothing is saved or sent.
  var feelBtns = document.querySelectorAll("[data-feel]");
  feelBtns.forEach(function (b) {
    b.addEventListener("click", function () {
      var id = b.getAttribute("data-feel");
      feelBtns.forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      document.querySelectorAll(".reply").forEach(function (r) { r.hidden = r.id !== "reply-" + id; });
    });
  });

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
