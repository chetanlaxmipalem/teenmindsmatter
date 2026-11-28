/* TMM app — no accounts, no storage, no tracking. Everything stays in memory on this device. */
(function () {
  "use strict";
  var D = window.TMM_DATA || { helpNow: [], local: [], topics: [], forms: [] };
  var L = window.TMM_LINKS || {};
  var view = document.getElementById("view");
  var ROOT = "../";
  var timers = [];

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function ext(u) { return /^https?:/i.test(u) ? ' rel="noopener noreferrer"' : ""; }
  function link(key) {
    var v = L[key];
    if (!v) return "";
    return /^(https?:|mailto:|tel:|sms:)/i.test(v) ? v : ROOT + v;
  }
  function clearTimers() { timers.forEach(clearTimeout); timers = []; }

  function helpCard(h) {
    var acts = h.actions.map(function (a) { return '<a href="' + esc(a[1]) + '"' + ext(a[1]) + ">" + esc(a[0]) + "</a>"; }).join("");
    return '<div class="help"><h3>' + esc(h.name) + '</h3><p style="margin:0">' + esc(h.desc) + '</p><div class="actions">' + acts + "</div>" + (h.note ? "<small>" + esc(h.note) + "</small>" : "") + "</div>";
  }

  /* ---------------- Views ---------------- */
  var MOODS = [
    ["great", "😄", "Great", "Love that. Want to pass it on? Check in on a friend today, or see how you can get involved with TMM.", [["#connect", "🤝", "Get involved", "Volunteer or come to an event"]]],
    ["okay", "🙂", "Okay", "Okay is okay. A quick reset can help you keep it that way.", [["#calm/breathe", "🫧", "1-minute breathing", "A short reset"], ["#learn", "📖", "Quick guides", "Stress, sleep, friendships & more"]]],
    ["meh", "😐", "Meh", "Some days are just… meh. Try something small that usually helps — a walk, music, water, or a text to a friend.", [["#calm/breathe", "🫧", "Breathing", "Slow things down"], ["#learn/screens", "🌙", "Sleep & screens", "Small changes that add up"]]],
    ["stressed", "😣", "Stressed", "That sounds like a lot. Let's slow your body down first, then take the next small step.", [["#calm/breathe", "🫧", "Breathe with me", "Exhale longer than you inhale"], ["#calm/ground", "🖐️", "5-4-3-2-1 grounding", "Come back to the present"], ["#learn/stress", "📖", "Stress & school pressure", "What helps"]]],
    ["low", "😔", "Really low", "Thank you for being honest. You don't have to handle this alone — talking to someone can help, even if you're not sure what to say.", [["#help", "🆘", "Talk to someone now", "988 and other free, 24/7 lines"], ["#calm/ground", "🖐️", "Grounding", "For when everything feels like too much"]]]
  ];

  function vToday() {
    var h = new Date().getHours();
    var greet = h < 12 ? "Good morning" : h < 18 ? "Hey there" : "Good evening";
    var moods = MOODS.map(function (m) { return '<button class="mood" type="button" aria-pressed="false" data-mood="' + m[0] + '"><span class="e" aria-hidden="true">' + m[1] + "</span>" + m[2] + "</button>"; }).join("");
    return "<h1>" + greet + " 👋</h1>" +
      '<p class="view-intro">How are you feeling right now?</p>' +
      '<div class="moods" role="group" aria-label="Pick how you feel">' + moods + "</div>" +
      '<p class="privacy-note">🔒 Nothing you tap here is saved or sent anywhere.</p>' +
      '<div class="suggest" id="suggest" aria-live="polite"></div>' +
      "<h2>Quick tools</h2><div class=\"stack\">" +
      tile("#calm/breathe", "🫧", "Breathe", "Guided breathing, 1–3 minutes") +
      tile("#calm/ground", "🖐️", "Ground yourself", "5-4-3-2-1 senses exercise") +
      tile("#help", "🆘", "Talk to someone", "Free, confidential, 24/7", true) +
      "</div>";
  }
  function tile(href, icon, title, sub, urgent) {
    return '<a class="tile' + (urgent ? " urgent" : "") + '" href="' + href + '"' + ext(href) + '><span class="icon" aria-hidden="true">' + icon + "</span><span><strong>" + esc(title) + "</strong><small>" + esc(sub) + "</small></span></a>";
  }
  function bindToday() {
    view.querySelectorAll(".mood").forEach(function (b) {
      b.addEventListener("click", function () {
        view.querySelectorAll(".mood").forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true");
        var m = MOODS.filter(function (x) { return x[0] === b.dataset.mood; })[0];
        document.getElementById("suggest").innerHTML = '<div class="card"><p>' + esc(m[3]) + '</p><div class="stack">' + m[4].map(function (t) { return tile(t[0], t[1], t[2], t[3], t[0] === "#help"); }).join("") + "</div></div>";
      });
    });
  }

  function vHelp() {
    return "<h1>Talk to someone</h1>" +
      '<p class="view-intro">Free and confidential. You don\'t have to be in a “crisis” to reach out — feeling overwhelmed is enough.</p>' +
      '<p class="emergency" role="note">In immediate danger? Call <a href="tel:911">911</a>.</p>' +
      "<h2>Free 24/7 lines</h2>" +
      '<div class="help-list">' + D.helpNow.map(helpCard).join("") + "</div>" +
      "<h2>In Cabarrus County</h2><div class=\"help-list\">" + D.local.map(helpCard).join("") + "</div>" +
      '<h2>Not sure what to say?</h2><div class="card"><p>Try: <em>“I’m not doing great and I don’t really know why.”</em> or <em>“I’m worried about my friend.”</em> That’s enough to start — they’ll take it from there.</p></div>';
  }

  function vCalm() {
    return "<h1>Calm tools</h1><p class=\"view-intro\">Pick one. Each takes a minute or two and works without Wi-Fi.</p><div class=\"stack\">" +
      tile("#calm/breathe", "🫧", "Guided breathing", "Follow the circle — in, hold, out") +
      tile("#calm/ground", "🖐️", "5-4-3-2-1 grounding", "Use your senses to come back to now") +
      tile("#learn/anxiety", "📖", "Why this helps", "Anxiety & worry guide") + "</div>";
  }

  var PATTERNS = {
    box: { label: "Box 4-4-4-4", steps: [["Breathe in", 4, "in"], ["Hold", 4, "hold-in"], ["Breathe out", 4, "out"], ["Hold", 4, "out"]] },
    calm: { label: "Calm 4-6", steps: [["Breathe in", 4, "in"], ["Breathe out", 6, "out"]] }
  };
  var breathState = { pattern: "calm", running: false };
  function vBreathe() {
    return '<a class="back" href="#calm">← Calm tools</a><h1>Breathe with me</h1>' +
      '<p class="view-intro">Follow the circle. Breathing out slowly tells your body it’s safe to relax.</p>' +
      '<div class="seg" role="group" aria-label="Breathing pattern">' +
      Object.keys(PATTERNS).map(function (k) { return '<button type="button" data-pat="' + k + '" aria-pressed="' + (k === breathState.pattern) + '">' + PATTERNS[k].label + "</button>"; }).join("") + "</div>" +
      '<div class="breath"><div class="orb" id="orb" aria-hidden="true"></div><div class="phase" id="phase" aria-live="assertive">Ready when you are</div><div class="count" id="count"></div>' +
      '<div class="btn-row" style="justify-content:center"><button class="btn btn-primary" id="bstart" type="button">Start</button></div></div>' +
      '<p class="privacy-note" style="text-align:center">Runs for about 2 minutes. Stop any time.</p>';
  }
  function bindBreathe() {
    var orb = document.getElementById("orb"), phase = document.getElementById("phase"), count = document.getElementById("count"), btn = document.getElementById("bstart");
    view.querySelectorAll("[data-pat]").forEach(function (b) {
      b.addEventListener("click", function () {
        stop(); breathState.pattern = b.dataset.pat;
        view.querySelectorAll("[data-pat]").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      });
    });
    function stop() {
      clearTimers(); breathState.running = false; btn.textContent = "Start";
      orb.className = "orb"; phase.textContent = "Ready when you are"; count.textContent = "";
    }
    function run() {
      var steps = PATTERNS[breathState.pattern].steps, i = 0, cycles = 0, maxCycles = breathState.pattern === "box" ? 8 : 12;
      function next() {
        if (cycles >= maxCycles) { stop(); phase.textContent = "Nice work 💜"; count.textContent = "Notice how you feel now."; return; }
        var s = steps[i];
        orb.style.transitionDuration = s[1] + "s";
        orb.className = "orb " + s[2];
        phase.textContent = s[0];
        var left = s[1];
        count.textContent = left;
        (function tick() {
          timers.push(setTimeout(function () {
            left--;
            if (left > 0) { count.textContent = left; tick(); }
            else { i = (i + 1) % steps.length; if (i === 0) cycles++; next(); }
          }, 1000));
        })();
      }
      next();
    }
    btn.addEventListener("click", function () {
      if (breathState.running) { stop(); return; }
      breathState.running = true; btn.textContent = "Stop"; run();
    });
  }

  var GROUND = [[5, "things you can see", "Look around. Name them in your head or out loud."], [4, "things you can feel", "Your feet on the floor, your sleeve, the chair…"], [3, "things you can hear", "Near or far. Even tiny sounds count."], [2, "things you can smell", "Or two smells you like, if nothing's around."], [1, "thing you can taste", "Or one kind thing you can say to yourself."]];
  var gi = 0;
  function vGround() {
    if (gi >= GROUND.length) {
      return '<a class="back" href="#calm">← Calm tools</a><h1>You did it</h1><div class="ground-step"><p class="big" aria-hidden="true">💜</p><p>Take one more slow breath. If you still feel overwhelmed, it’s okay to reach out.</p><div class="btn-row" style="justify-content:center"><button class="btn btn-ghost" id="gagain" type="button">Do it again</button><a class="btn btn-primary" href="#help">Talk to someone</a></div></div>';
    }
    var g = GROUND[gi];
    var dots = GROUND.map(function (_, k) { return "<i" + (k <= gi ? ' class="on"' : "") + "></i>"; }).join("");
    return '<a class="back" href="#calm">← Calm tools</a><h1>5-4-3-2-1</h1><p class="view-intro">Slowly notice each one. There’s no wrong answer.</p>' +
      '<div class="ground-step"><div class="dots" aria-hidden="true">' + dots + '</div><p class="big">' + g[0] + '</p><h2 style="margin-top:.3em">' + g[1] + "</h2><p>" + g[2] + '</p><p class="sr-only">Step ' + (gi + 1) + " of 5</p>" +
      '<div class="btn-row" style="justify-content:center">' + (gi > 0 ? '<button class="btn btn-ghost" id="gback" type="button">Back</button>' : "") + '<button class="btn btn-primary" id="gnext" type="button">' + (gi === 4 ? "Finish" : "Next") + "</button></div></div>";
  }
  function bindGround() {
    var n = document.getElementById("gnext"), b = document.getElementById("gback"), a = document.getElementById("gagain");
    if (n) n.addEventListener("click", function () { gi++; render(true); });
    if (b) b.addEventListener("click", function () { gi--; render(true); });
    if (a) a.addEventListener("click", function () { gi = 0; render(true); });
  }

  function vLearn() {
    return "<h1>Quick guides</h1><p class=\"view-intro\">Short, plain-language info. Written by students — not medical advice.</p><div class=\"stack\">" +
      D.topics.map(function (t) { return tile("#learn/" + t.id, "📖", t.title, "Tap to read"); }).join("") + "</div>" +
      '<p style="margin-top:18px"><a href="../resources.html">More on the website →</a></p>';
  }
  function vTopic(id) {
    var t = D.topics.filter(function (x) { return x.id === id; })[0];
    if (!t) return vLearn();
    return '<a class="back" href="#learn">← All guides</a><h1>' + esc(t.title) + "</h1>" +
      '<div class="card">' + t.paras.map(function (p) { return "<p>" + p + "</p>"; }).join("") + "</div>" + // trusted, authored in build.py
      '<div class="stack" style="margin-top:14px">' + tile("#calm", "🫧", "Try a calm tool", "Breathing or grounding") + tile("#help", "🆘", "Talk to someone", "Free, 24/7", true) + "</div>";
  }

  function vConnect() {
    var forms = D.forms.map(function (f) {
      var u = link(f.key);
      return u
        ? tile(u, f.icon, f.title, f.desc + " Opens a Google Form.")
        : '<div class="tile is-pending" aria-disabled="true"><span class="icon" aria-hidden="true">' + f.icon + "</span><span><strong>" + esc(f.title) + '</strong><small>' + esc(f.desc) + '</small><span class="pending-note">Link coming soon</span></span></div>';
    }).join("");
    var ig = link("instagram");
    return "<h1>Connect with TMM</h1><p class=\"view-intro\">Get involved, share feedback, or follow along.</p><div class=\"stack\">" + forms + "</div>" +
      '<p class="privacy-note">Forms only ask for what we need. Please don’t share private health details — forms aren’t checked 24/7.</p>' +
      "<h2>More from TMM</h2><div class=\"stack\">" +
      tile(ROOT + "index.html", "🌐", "Visit our website", "About us, impact, resources") +
      (ig ? tile(ig, "📸", "Instagram @teenmindsmatter3", "Events & updates") : "") +
      tile(ROOT + "impact.html", "🌱", "Our impact", "What we’ve done so far") + "</div>" +
      '<h2>Add TMM to your home screen</h2><div class="card"><p><strong>iPhone:</strong> tap Share <span aria-hidden="true">⬆️</span> → “Add to Home Screen.”</p><p style="margin:0"><strong>Android:</strong> tap the ⋮ menu → “Install app” or “Add to Home screen.” It then opens like a normal app.</p></div>' +
      '<h2>Privacy</h2><div class="card"><p style="margin:0">No account, no sign-in, no cookies, no tracking. Your mood check-ins aren’t saved or sent anywhere. The app saves a copy of itself on your phone so it works without Wi-Fi. That’s it.</p></div>';
  }

  /* ---------------- Router ---------------- */
  var ROUTES = {
    today: [vToday, bindToday], help: [vHelp], calm: [vCalm], "calm/breathe": [vBreathe, bindBreathe], "calm/ground": [vGround, bindGround],
    learn: [vLearn], connect: [vConnect]
  };
  function render(keepFocus) {
    clearTimers();
    var hash = (location.hash || "#today").slice(1);
    var r = ROUTES[hash], tab = hash.split("/")[0];
    if (hash.indexOf("learn/") === 0) { view.innerHTML = vTopic(hash.slice(6)); }
    else if (r) { if (hash === "calm/ground" && !keepFocus) gi = 0; view.innerHTML = r[0](); if (r[1]) r[1](); }
    else { tab = "today"; view.innerHTML = vToday(); bindToday(); }
    document.querySelectorAll(".tabbar a").forEach(function (a) {
      if (a.dataset.tab === tab) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
    var h1 = view.querySelector("h1");
    document.title = (h1 ? h1.textContent + " · " : "") + "TMM App";
    if (!keepFocus) { window.scrollTo(0, 0); view.focus({ preventScroll: true }); }
    else { var btn = view.querySelector("#gnext, #gagain"); if (btn) btn.focus(); }
  }
  window.addEventListener("hashchange", function () { render(false); });

  // Quick exit
  function quickExit() { window.location.replace("https://www.google.com/search?q=weather"); }
  document.querySelectorAll("[data-quick-exit]").forEach(function (el) { el.addEventListener("click", function (e) { e.preventDefault(); quickExit(); }); });
  var presses = [];
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var now = Date.now(); presses = presses.filter(function (t) { return now - t < 1200; }); presses.push(now);
    if (presses.length >= 3) quickExit();
  });

  render(true);
  window.scrollTo(0, 0);

  // Offline support
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    window.addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });
  }
})();
