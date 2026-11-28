
# ---------------- QR landing page (/go/) and short QR routes (/go/<name>/) ----------------
# Print QR codes that point to /go/ (general) or a short route like /go/volunteer/ (one purpose).
# Destinations come from links.js, so printed codes never need to change.
GO_CSS = """
body.go-page { background: var(--mist); min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; }
.go-help { background: var(--ink); color: #fff; }
.go-help .in { max-width: 480px; margin: 0 auto; padding: 10px 16px; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.go-help .lbl { font-weight: 700; margin-right: auto; }
.go-help a.pill { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 16px; border-radius: 999px; background: #fff; color: var(--ink); font-weight: 700; text-decoration: none; }
.go-help a.pill:hover { background: var(--marigold); }
.go-help .quick-exit { min-height: 44px; display: inline-flex; align-items: center; }
.go { flex: 1; width: 100%; max-width: 480px; margin: 0 auto; padding: 18px 16px 28px; }
.go-id { display: flex; gap: 12px; align-items: center; margin-bottom: 14px; }
.go-id img { width: 52px; height: 52px; border-radius: 50%; background: #fff; flex: none; }
.go-id strong { display: block; font-family: var(--font-display); font-size: 1.15rem; letter-spacing: -0.02em; line-height: 1.2; }
.go-id span { display: block; font-size: .92rem; color: var(--ink-soft); line-height: 1.35; }
.go h1 { font-size: clamp(2rem, 9vw, 2.5rem); letter-spacing: -0.035em; margin: 4px 0 14px; }
.choice { display: grid; grid-template-columns: 1fr auto; gap: 2px 12px; align-items: center; background: #fff; border: 2px solid var(--line); border-radius: 18px; padding: 14px 16px; min-height: 72px; text-decoration: none; color: var(--ink); margin-bottom: 10px; }
.choice:hover { border-color: var(--purple); color: var(--ink); }
.choice strong { font-family: var(--font-display); font-size: 1.18rem; letter-spacing: -0.015em; line-height: 1.2; }
.choice small { grid-column: 1; color: var(--ink-soft); font-size: .93rem; line-height: 1.35; }
.choice .dest { grid-column: 2; grid-row: 1 / span 2; font-size: .78rem; font-weight: 700; color: var(--purple-700); background: var(--mist); border-radius: 999px; padding: 4px 10px; white-space: nowrap; }
.choice.primary { background: var(--purple); border-color: var(--purple); color: #fff; }
.choice.primary small { color: #ebe3f8; }
.choice.primary .dest { background: rgba(255,255,255,.16); color: #fff; }
.choice.is-pending .dest { display: none; }
.choice .pending-note { grid-column: 1; justify-self: start; margin: 4px 0 0; }
.go-foot { font-size: .9rem; color: var(--ink-soft); margin-top: 18px; }
.go-foot a { font-weight: 700; }
@media (max-width: 419px) { .go-help .lbl { display: none; } .go-help .quick-exit { margin-left: auto; } }
@media (max-width: 359px) { .choice { gap: 2px 8px; padding-right: 10px; } .choice .dest { font-size: .72rem; padding: 3px 8px; } }
@media (max-height: 700px) {
  .go { padding-top: 12px; }
  .go-id { margin-bottom: 8px; } .go-id img { width: 40px; height: 40px; }
  .go h1 { font-size: 1.6rem; margin-bottom: 10px; }
  .choice { min-height: 56px; padding: 10px 14px; margin-bottom: 8px; }
  .choice small { display: none; }
}
.redirect { text-align: center; padding-top: 12vh; }
.redirect .btn { margin-top: 8px; }
"""

def go_head(title, desc, root):
    return f"""<!doctype html>
<html lang="en" data-root="{root}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#1e1a3c">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="icon" href="{root}assets/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/styles.css">
<style>{GO_CSS}</style>
<script src="{root}links.js" defer></script>
<script src="{root}assets/site.js" defer></script>
</head>
<body class="go-page">
<a class="skip" href="#main">Skip to content</a>
<div class="go-help" role="region" aria-label="Crisis support">
  <div class="in">
    <span class="lbl">Need help now?</span>
    <a class="pill" href="tel:988">Call 988</a>
    <a class="pill" href="sms:988">Text 988</a>
    <a href="#" class="quick-exit" data-quick-exit aria-label="Quick exit: leave this page now">Exit</a>
  </div>
</div>
"""

def choice(label, sub, dest, href, key=None, fallback=None, fallback_dest=None, primary=False):
    attrs = f' data-link="{key}"' if key else ""
    if fallback: attrs += f' data-fallback="{fallback}"'
    fb = f' data-dest-fallback="{fallback_dest}"' if fallback_dest else ""
    return (f'<a class="choice{" primary" if primary else ""}"{attrs} href="{href}">'
            f'<strong>{label}</strong><span class="dest"{fb}>{dest}</span><small>{sub}</small></a>')

go_main = go_head("Teen Minds Matter | Start here", "You scanned the Teen Minds Matter code. Open the free calm-tools app, find support, or sign up to get involved.", "../") + f"""
<main class="go" id="main">
  <div class="go-id">
    <img src="../assets/logo-128.png" alt="Teen Minds Matter logo" width="52" height="52">
    <div><strong>Teen Minds Matter</strong><span>Student-led teen mental health group in Cabarrus County, NC</span></div>
  </div>
  <h1>What do you need?</h1>
  <nav aria-label="Choose where to go">
    {choice("Open the TMM app", "Breathing, grounding, and help lines. Runs in your browser, no download or account.", "In your browser", "../app/", key="appUrl", primary=True)}
    {choice("Find support", "Free 24/7 help lines, Cabarrus County services, and quick guides.", "Our website", "../resources.html")}
    {choice("Volunteer with TMM", "Help at events, make content, or bring TMM to your school.", "Google Form", "../get-involved.html", key="volunteerForm", fallback="get-involved.html", fallback_dest="Our website")}
    {choice("Sign up for an event", "Save your spot at an upcoming TMM event.", "Google Form", "../get-involved.html", key="eventSignupForm", fallback="get-involved.html", fallback_dest="Our website")}
    {choice("Follow @teenmindsmatter3", "Event news and honest posts.", "Instagram", IG, key="instagram")}
    {choice("Visit our website", "Who we are, our impact, and all the ways to get involved.", "Our website", "../index.html", key="siteUrl")}
  </nav>
  <p class="go-foot">No account needed. Nothing on this page tracks you. If someone is in danger, call <a href="tel:911">911</a>.</p>
</main>
</body>
</html>
"""
(ROOT / "go" / "index.html").write_text(go_main, encoding="utf-8")

# Short routes: each sends the visitor straight to one destination from links.js.
# kind "link": a links.js key (Google Forms etc.); kind "path": a page on this site.
GO_ROUTES = [
    ("volunteer", "link", "volunteerForm", "the volunteer sign-up", "Google Form"),
    ("events",    "link", "eventSignupForm", "event sign-up", "Google Form"),
    ("feedback",  "link", "feedbackForm", "the feedback form", "Google Form"),
    ("contact",   "link", "contactForm", "the contact form", "Google Form"),
    ("partner",   "link", "partnerForm", "the partner form", "Google Form"),
    ("help",      "path", "resources.html", "support resources", "our website"),
    ("app",       "link", "appUrl", "the TMM app", "your browser"),
]
for slug, kind, target, what, where in GO_ROUTES:
    root = "../../"
    js_target = f'L["{target}"]' if kind == "link" else f'"{target}"'
    body = go_head(f"Opening {what} | Teen Minds Matter", f"Teen Minds Matter: {what}.", root) + f"""
<main class="go redirect" id="main">
  <img src="{root}assets/logo-128.png" alt="Teen Minds Matter logo" width="72" height="72" style="width:72px;height:72px;border-radius:50%;margin:0 auto 14px;background:#fff">
  <div id="going">
    <h1>Opening {what}…</h1>
    <p>This opens {html.escape(where)}.</p>
    <p><a class="btn btn-primary" id="go-link" href="{root}go/">Continue</a></p>
  </div>
  <div id="not-yet" hidden>
    <h1>This isn't open yet</h1>
    <p>We're still setting up {what}. Check back soon, or follow us for updates.</p>
    <p class="btn-row" style="justify-content:center"><a class="btn btn-primary" href="{root}go/">See all options</a><a class="btn btn-ghost" href="{IG}">Instagram</a></p>
  </div>
</main>
<script>
document.addEventListener("DOMContentLoaded", function () {{
  var L = window.TMM_LINKS || {{}}, root = "{root}", u = {js_target};
  if (!u) {{ document.getElementById("going").hidden = true; document.getElementById("not-yet").hidden = false; return; }}
  if (!/^(https?:|mailto:)/i.test(u)) u = root + u;
  document.getElementById("go-link").href = u;
  location.replace(u);
}});
</script>
</body>
</html>
"""
    d = ROOT / "go" / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(body, encoding="utf-8")
