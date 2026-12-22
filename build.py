#!/usr/bin/env python3
"""Builds the static Teen Minds Matter site. Run: python3 build.py
Edit content here, links in links.js. Output files are plain HTML (no build needed to host)."""
import json, pathlib, html

ROOT = pathlib.Path(__file__).parent

# ---------------- Verified help lines (checked Nov 2026; re-check each school year) ----------------
HELP_NOW = [
    {"name": "988 Suicide & Crisis Lifeline",
     "desc": "Free, confidential, 24/7 support for any kind of emotional distress — or if you're worried about someone else.",
     "actions": [["Call 988", "tel:988"], ["Text 988", "sms:988"], ["Chat online", "https://988lifeline.org/chat/"]],
     "note": "En español: call 988 and press 2, or text AYUDA to 988."},
    {"name": "Crisis Text Line",
     "desc": "Prefer texting? Reach a trained volunteer Crisis Counselor, 24/7.",
     "actions": [["Text HOME to 741741", "sms:741741?&body=HOME"], ["Website", "https://www.crisistextline.org/"]],
     "note": "Spanish: text AYUDA to 741741."},
    {"name": "The Trevor Project",
     "desc": "24/7 support for LGBTQ+ young people by phone, text, or chat.",
     "actions": [["Call 1-866-488-7386", "tel:18664887386"], ["Text START to 678-678", "sms:678678?&body=START"], ["Chat", "https://www.thetrevorproject.org/get-help/"]],
     "note": ""},
    {"name": "Hope4NC Helpline",
     "desc": "North Carolina's free, confidential helpline for stress, emotional fatigue, or just needing someone to talk to. 24/7.",
     "actions": [["Call 1-855-587-3463", "tel:18555873463"], ["Info", "https://www.ncdhhs.gov/divisions/mental-health-developmental-disabilities-and-substance-use-services/hope4nc-helpline-1-855-587-3463"]],
     "note": ""},
]
LOCAL = [
    {"name": "Cabarrus County Mobile Crisis",
     "desc": "For a behavioral health crisis in Cabarrus County. A crisis team can come to you, 24/7.",
     "actions": [["Call 1-866-275-9552", "tel:18662759552"], ["County crisis page", "https://www.cabarruscounty.us/Redirects/Crisis-Support"]],
     "note": "Listed on Cabarrus County's official Crisis Support page."},
    {"name": "Partners Health Management — Access to Care",
     "desc": "Cabarrus County's public behavioral health manager. They can schedule care, point you to a clinic, or send a crisis professional.",
     "actions": [["Call 1-888-235-4673", "tel:18882354673"], ["Website", "https://www.partnersbhm.org/"]],
     "note": "Especially helpful for families with Medicaid or no insurance."},
    {"name": "Your school counselor or social worker",
     "desc": "Every Cabarrus County school has counselors who can listen, help with a plan, and connect you to local support.",
     "actions": [["CCS emotional health page", "https://cabarrus.k12.nc.us/6993_3"]],
     "note": ""},
]

TOPICS = [
    ("Stress & school pressure", "stress", [
        "Feeling stressed is a normal response to a lot on your plate — it doesn't mean you're failing.",
        "<strong>Try:</strong> break big tasks into the next small step; take short breaks; protect sleep before big tests.",
        "<strong>Reach out if:</strong> stress sticks around for weeks, or you're struggling to eat, sleep, or enjoy things you usually like.",
    ]),
    ("Anxiety & worry", "anxiety", [
        "Anxiety can show up as racing thoughts, a tight chest, stomachaches, or avoiding things.",
        "<strong>Try:</strong> slow breathing (exhale longer than you inhale), the 5-4-3-2-1 grounding exercise in our app, and naming the worry out loud or on paper.",
        "<strong>Reach out if:</strong> worry is getting in the way of school, friends, or sleep. A counselor or doctor can help — anxiety is very treatable.",
    ]),
    ("Feeling down or numb", "low", [
        "Everyone has low days. When sadness, emptiness, or irritability lasts most days for two weeks or more, it's worth talking to someone.",
        "<strong>Try:</strong> one small thing you used to enjoy, getting outside, texting a friend, and keeping a regular sleep schedule.",
        "<strong>Reach out:</strong> tell a trusted adult or counselor. If you ever have thoughts of not wanting to be here, call or text <a href=\"tel:988\">988</a> right away.",
    ]),
    ("Sleep, screens & social media", "screens", [
        "Sleep has a big effect on mood, focus, and stress. Late-night scrolling can push bedtime later and keep your brain switched on.",
        "<strong>Try:</strong> a phone-down time 30–60 minutes before bed, charging your phone outside your room, and muting accounts that leave you feeling worse.",
        "<strong>Notice:</strong> how you feel after time online. If certain apps or accounts drag you down, it's okay to step back.",
    ]),
    ("Friendships, conflict & loneliness", "friends", [
        "Friend drama, feeling left out, and loneliness are some of the hardest parts of being a teen — and some of the most common.",
        "<strong>Try:</strong> one honest conversation, joining a club or team, or reconnecting with one person you trust.",
        "<strong>Bullying or harassment</strong> (online or in person) is never your fault. Save evidence and tell a trusted adult.",
    ]),
    ("How to help a friend", "friend", [
        "<strong>Listen</strong> without judging or trying to fix everything. \"That sounds really hard. I'm here.\" goes a long way.",
        "<strong>Take it seriously</strong> if they talk about hurting themselves or not wanting to be here. Don't promise to keep that a secret — tell a trusted adult right away.",
        "<strong>You can contact 988 for a friend</strong> too — it's for people who are worried about someone else.",
        "Look after yourself as well. Supporting a friend is a lot to carry alone.",
    ]),
    ("Talking to a trusted adult", "adult", [
        "A trusted adult could be a parent, relative, coach, teacher, school counselor, faith leader, or doctor.",
        "<strong>Starters:</strong> \"Can I talk to you about something that's been on my mind?\" or \"I haven't been feeling like myself lately.\"",
        "If it's hard to say out loud, write it in a text or note first. If the first person doesn't get it, try someone else — you deserve to be heard.",
    ]),
]

FORMS = [
    ("volunteerForm", "🙋", "Volunteer with TMM", "Help at events, create content, or bring TMM to your school.", "Name, school, grade, email, and how you'd like to help."),
    ("eventSignupForm", "📅", "Sign up for an event", "Save your spot at an upcoming TMM event.", "Name, email, and which event."),
    ("contactForm", "✉️", "Contact us", "Questions, ideas, or media requests.", "Name, email, and your message."),
    ("feedbackForm", "💬", "Share feedback", "Tell us what's helpful and what we should do next. Can be anonymous.", "Only your feedback — no name or email required."),
    ("partnerForm", "🤝", "Partner with us", "Schools, clubs, businesses, and organizations that want to work with TMM.", "Organization, contact person, and email."),
]

# ---------------- Partials ----------------
NAV = [("index.html", "Home"), ("resources.html", "Resources"), ("get-involved.html", "Get involved"), ("impact.html", "Impact"), ("index.html#about", "About")]
IG = "https://www.instagram.com/teenmindsmatter3/"

def head(title, desc, root=""):
    return f"""<!doctype html>
<html lang="en" data-root="{root}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#5a2e91">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{root}assets/icon-512.png">
<link rel="icon" href="{root}assets/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/styles.css">
<script src="{root}links.js" defer></script>
<script src="{root}assets/site.js" defer></script>
</head>
<body class="site">
<a class="skip" href="#main">Skip to content</a>
"""

def crisis_bar(root=""):
    return """<div class="crisis-bar" role="region" aria-label="Crisis support">
  <div class="wrap">
    <span class="lbl">Need help now?</span>
    <a href="tel:988">Call or text 988</a>
    <a href="sms:741741?&body=HOME">Text HOME to 741741</a>
    <a href="tel:911">Emergency 911</a>
    <a href="#" class="quick-exit" data-quick-exit aria-label="Quick exit: leave this site now">Quick exit</a>
  </div>
</div>
"""

def header(active, root=""):
    items = "".join(
        f'<li><a href="{root}{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a></li>' for href, label in NAV)
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{root}index.html"><img src="{root}assets/logo-128.png" alt="" width="42" height="42">Teen Minds Matter</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav id="site-nav" aria-label="Main">
      <ul>{items}<li><a class="nav-app" href="{root}app/">Open the app</a></li></ul>
    </nav>
  </div>
</header>
"""

def footer(root=""):
    return f"""<footer class="site-footer">
  <div class="wrap">
    <a class="brand" href="{root}index.html"><img src="{root}assets/logo-128.png" alt="" width="42" height="42">Teen Minds Matter</a>
    <p class="big-line">By teens, for teens, in Cabarrus County, North Carolina.</p>
    <div class="cols">
      <div>
        <h2>In crisis?</h2>
        <p>Call or text <a href="tel:988">988</a>. Text HOME to <a href="sms:741741?&body=HOME">741741</a>. If someone is in danger, call <a href="tel:911">911</a>.</p>
      </div>
      <div>
        <h2>Explore</h2>
        <ul>
          <li><a href="{root}resources.html">Resources</a></li>
          <li><a href="{root}get-involved.html">Get involved</a></li>
          <li><a href="{root}impact.html">Our impact</a></li>
          <li><a href="{root}toolkit.html">Team toolkit</a></li>
          <li><a href="{root}app/">TMM app</a></li>
        </ul>
      </div>
      <div>
        <h2>Connect</h2>
        <ul>
          <li><a data-link="instagram" href="{IG}">Instagram @teenmindsmatter3</a></li>
          <li><a data-link="contactForm" data-fallback="get-involved.html" href="{root}get-involved.html">Contact us</a></li>
          <li><a data-link="email" data-hide-if-empty>Email us</a></li>
        </ul>
      </div>
    </div>
    <p class="fine">Teen Minds Matter is a student-led awareness organization, not a medical or crisis service. Information here is general and isn't a substitute for professional care. This site uses no cookies, ads, or tracking. © <span id="year">2026</span> Teen Minds Matter.</p>
  </div>
</footer>
</body>
</html>
"""

def help_card(h):
    acts = "".join(f'<a href="{u}"{" rel=\"noopener noreferrer\"" if u.startswith("http") else ""}>{html.escape(t)}</a>' for t, u in h["actions"])
    note = f'<small>{html.escape(h["note"])}</small>' if h["note"] else ""
    return f'<div class="help"><h3>{html.escape(h["name"])}</h3><p>{html.escape(h["desc"])}</p><div class="actions">{acts}</div>{note}</div>'

def page(name, title, desc, active, body, root=""):
    out = head(title, desc, root) + crisis_bar(root) + header(active, root) + f'<main id="main">{body}</main>\n' + footer(root)
    (ROOT / name).write_text(out, encoding="utf-8")

def page_head(title, lead):
    return f'<section class="page-head"><div class="wrap"><h1>{title}</h1><p class="lead">{lead}</p></div></section>'

# ---------------- Home ----------------
FEELINGS = [
    ("good", "Pretty good", "", """<p>Love that. Keep doing whatever's working.</p>
      <p>Want to help other teens feel the same? <a class="go" href="get-involved.html">See how to get involved</a></p>"""),
    ("stressed", "Stressed", "", """<p>Stress usually means there's a lot on your plate, not that you're failing.</p>
      <p>Try a couple of minutes of slow breathing. <a class="go" href="app/#calm/breathe">Start guided breathing</a></p>"""),
    ("anxious", "Anxious", "", """<p>Let's bring you back to right now. Name 5 things you can see, 4 you can feel, 3 you can hear, 2 you can smell, and 1 you can taste.</p>
      <p><a class="go" href="app/#calm/ground">Do it step by step</a></p>"""),
    ("down", "Down", "", """<p>Low days are real, and you don't have to fake being fine.</p>
      <p>If it's been most days for two weeks or more, tell someone you trust. <a class="go" href="resources.html#low">Read: feeling down or numb</a></p>"""),
    ("lonely", "Lonely", "", """<p>Feeling left out is one of the most common, and hardest, parts of being a teen.</p>
      <p><a class="go" href="resources.html#friends">Ideas for reconnecting</a></p>"""),
    ("sos", "Not okay", "sos", """<p>You don't have to handle this alone. Call or text <a class="go" href="tel:988">988</a> right now. It's free, confidential, and open 24/7.</p>
      <p>Prefer texting? Text HOME to <a class="go" href="sms:741741?&body=HOME">741741</a>. If you're in danger, call <a class="go" href="tel:911">911</a>.</p>"""),
]
feel_btns = "".join(f'<button type="button" data-feel="{k}" aria-pressed="false"{" class=\"sos\"" if c else ""}>{l}</button>' for k, l, c, _ in FEELINGS)
feel_replies = "".join(f'<div class="reply{" sos" if c else ""}" id="reply-{k}" hidden>{r}</div>' for k, l, c, r in FEELINGS)

FAQ = [
    ("Do I have to be in crisis to contact 988?",
     "No. 988 is for any kind of emotional distress, big or small. You can also contact it if you're worried about someone else."),
    ("Is Teen Minds Matter a counseling service?",
     "No. We're students raising awareness and pointing people to trustworthy help. For support, talk to a trusted adult, your school counselor, or one of the lines on our <a href=\"resources.html\">resources page</a>."),
    ("Does this site or the app track me?",
     "No. There are no cookies, ads, or analytics. The check-in buttons above and everything you tap in the app stay on your screen and aren't saved or sent. Our sign-up forms run on Google Forms and only send what you type into them."),
    ("What does the quick exit button do?",
     "It instantly swaps this page for a weather search. You can also press Escape three times. It doesn't clear your browsing history, so use a private window if you need to."),
    ("Can my school or club work with TMM?",
     "Yes. Use the partner form on our <a href=\"get-involved.html\">get involved page</a> and we'll follow up."),
]
faq_html = "".join(f'<details class="topic"><summary>{q}</summary><div class="body"><p>{a}</p></div></details>' for q, a in FAQ)

home = f"""
<section class="hero" aria-labelledby="hero-h">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <h1 id="hero-h">How are you, really?</h1>
        <p class="sub">Teen Minds Matter is a student-led group in Cabarrus County, NC. Pick whatever's closest and we'll point you somewhere useful.</p>
        <fieldset class="feel">
          <legend>Right now I'm feeling…</legend>
          {feel_btns}
        </fieldset>
        <div aria-live="polite">{feel_replies}</div>
        <p class="private">Just for you. Nothing you tap here is saved or sent.</p>
        <noscript><p><a href="resources.html">Browse support and resources</a></p></noscript>
      </div>
      <div class="ribbon-art" aria-hidden="true">
        <svg viewBox="0 0 320 380" focusable="false">
          <path class="draw" stroke="#5a2e91" d="M70 350 C120 270 205 180 205 105 C205 58 186 34 160 34"/>
          <path class="draw b" stroke="#1e6aa8" d="M160 34 C134 34 115 58 115 105 C115 180 200 270 250 350"/>
        </svg>
      </div>
    </div>
    <div class="intro">
      <p>We run events, share honest posts, and bring trustworthy mental health info to students, so asking for help feels normal instead of awkward.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="app/">Open the TMM app</a>
        <a class="btn btn-ghost" href="resources.html">Find support</a>
      </div>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="now-h">
  <div class="wrap">
    <div class="sec-head">
      <h2 id="now-h">Talk to someone tonight</h2>
      <p>Free, confidential, and open 24/7. You don't need a reason beyond "I'm not okay."</p>
    </div>
    <div class="lines">
      <div class="line"><div class="num">988</div><div><h3>Suicide &amp; Crisis Lifeline</h3><p>Call, text, or chat about anything that feels like too much, or if you're worried about a friend.</p></div><div class="acts"><a href="tel:988">Call</a><a href="sms:988">Text</a></div></div>
      <div class="line"><div class="num">741741</div><div><h3>Crisis Text Line</h3><p>Text HOME and a trained volunteer will text you back.</p></div><div class="acts"><a href="sms:741741?&body=HOME">Text HOME</a></div></div>
      <div class="line"><div class="num sm">Local help</div><div><h3>Cabarrus County</h3><p>Mobile crisis, county services, and your school counselor.</p></div><div class="acts"><a href="resources.html#local">See local options</a></div></div>
    </div>
  </div>
</section>

<section id="about" aria-labelledby="about-h">
  <div class="wrap split">
    <div>
      <h2 id="about-h">Real talk about mental health, led by students</h2>
      <p class="lead">We're teens who think nobody should feel weird about asking for help.</p>
      <div class="card" style="margin-top:24px">
        <h3>Why we started</h3>
        <p>Three Cox Mill High School students began Teen Minds Matter after learning about mental-health concerns among young people in Cabarrus County. We wanted to make conversations easier, reduce stigma, and connect peers with reliable support.</p>
        <p>We organize community fundraisers and awareness events, share educational posts, and maintain a website and free app to make helpful resources easier to find.</p>
        <a href="impact.html">See what our team has done</a>
      </div>
    </div>
    <ul class="focus">
      <li><h3>Events</h3><p>Low-pressure events that get people talking and raise support for teen wellness programs.</p></li>
      <li><h3>Outreach</h3><p>Bringing trustworthy mental health info and resources to students, schools, and our community.</p></li>
      <li><h3>Social</h3><p>Posts that make mental health feel normal to talk about, on <a data-link="instagram" href="{IG}">Instagram</a>.</p></li>
      <li><h3>Research</h3><p>Student-written research on teen wellness, starting with screen time and sleep. <a href="impact.html#next">What's coming</a></p></li>
    </ul>
  </div>
</section>

<section class="band" aria-labelledby="steps-h">
  <div class="wrap">
    <div class="sec-head">
      <h2 id="steps-h">Reaching out when it's hard</h2>
      <p>Saying something is the hardest part. Here's one way to do it.</p>
    </div>
    <ol class="steps">
      <li><h3>Notice it</h3><p>Something's felt off for a while? That's reason enough. You don't have to be in crisis.</p></li>
      <li><h3>Pick one person</h3><p>A parent, coach, teacher, school counselor, or friend. If that feels like too much, text 988 or 741741.</p></li>
      <li><h3>Say one sentence</h3><p><q>I haven't been feeling like myself lately.</q> Sending it as a text counts.</p></li>
      <li><h3>Keep going</h3><p>If the first person doesn't get it, try someone else. You deserve to be heard.</p></li>
    </ol>
  </div>
</section>

<section aria-labelledby="app-h">
  <div class="wrap">
    <div class="app-panel">
      <div>
        <h2 id="app-h">A calm button for your phone</h2>
        <p>The TMM app has guided breathing, 5-4-3-2-1 grounding, quick guides, and one-tap help lines. No account, no sign-in, and once you've opened it, it works even without Wi-Fi or data.</p>
        <div class="btn-row"><a class="btn btn-light" href="app/">Open the app</a><a class="btn btn-light" href="app/#calm/breathe">Try breathing now</a></div>
      </div>
      <div class="phone" aria-hidden="true">
        <div class="p-top">Breathe</div>
        <div class="p-orb"></div>
        <div class="p-cap">Breathe in<small>Box breathing, 4-4-4-4</small></div>
      </div>
    </div>
  </div>
</section>

<section class="ig" aria-labelledby="ig-h">
  <div class="wrap">
    <div>
      <h2 id="ig-h" class="sr-only">Follow us on Instagram</h2>
      <a class="handle" data-link="instagram" href="{IG}">@teenmindsmatter3</a>
    </div>
    <p>Event news, honest posts, and reminders that you're not the only one. Follow along on Instagram.</p>
  </div>
</section>

<section aria-labelledby="faq-h">
  <div class="wrap narrow">
    <h2 id="faq-h">Questions people ask us</h2>
    {faq_html}
  </div>
</section>
"""
page("index.html", "Teen Minds Matter | By teens, for teens", "Student-led teen mental health awareness in Cabarrus County, NC. Resources, events, and a free calm-tools app.", "index.html", home)

# ---------------- Resources ----------------
topics_html = "".join(
    f'<details class="topic" id="{tid}"><summary>{t}</summary><div class="body">' + "".join(f"<p>{p}</p>" for p in paras) + "</div></details>"
    for t, tid, paras in TOPICS)
res = page_head("Support that's free and judgment-free",
                "Having a rough day or something feels like too much? Start wherever feels right.") + f"""
<section aria-labelledby="now-h">
  <div class="wrap">
    <h2 id="now-h">Talk to someone now</h2>
    <p class="emergency" role="note">If you or someone else is in immediate danger, call <a href="tel:911">911</a>.</p>
    <div class="help-list">{"".join(help_card(h) for h in HELP_NOW)}</div>
    <p class="fine-print">Every number and link on this page was checked against the organization's official website in November 2026. Spot something out of date? Tell us with the <a href="get-involved.html">contact form</a>.</p>
  </div>
</section>
<section id="local" class="band" aria-labelledby="local-h">
  <div class="wrap">
    <h2 id="local-h">Local support in Cabarrus County</h2>
    <div class="help-list">{"".join(help_card(h) for h in LOCAL)}</div>
    <div class="placeholder" style="margin-top:22px"><span class="tag-ph">Coming soon</span><p><strong>More local programs.</strong> We're checking teen support groups, clinics, and school programs near you. We only list places we've confirmed.</p></div>
  </div>
</section>
<section aria-labelledby="topics-h">
  <div class="wrap narrow">
    <h2 id="topics-h">Quick guides</h2>
    <p class="muted">Short, plain-language info. Tap a topic to open it.</p>
    {topics_html}
    <p class="fine-print">We're students, not clinicians. These guides are general information, not medical advice. If you're unsure, talk with a doctor, counselor, or one of the lines above.</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap"><div class="app-panel"><div><h2>Need to calm down right now?</h2><p>Try guided breathing or 5-4-3-2-1 grounding in the TMM app.</p><div class="btn-row"><a class="btn btn-light" href="app/#calm">Open calm tools</a></div></div></div></div>
</section>
"""
page("resources.html", "Resources | Teen Minds Matter", "Free, confidential help lines, Cabarrus County support, and plain-language guides for teens.", "resources.html", res)

# ---------------- Get involved ----------------
forms_html = "".join(f"""
<a class="form-row" data-link="{key}" href="#">
  <span class="t">{t}</span>
  <span><p>{d}</p><p class="meta">Opens a Google Form. Asks for: {ask}</p></span>
</a>""" for key, ico, t, d, ask in FORMS)
gi = page_head("Be part of the conversation",
               "Volunteer, come to an event, share an idea, or partner with us. Each form takes a couple of minutes.") + f"""
<section aria-labelledby="forms-h">
  <div class="wrap">
    <h2 id="forms-h" class="sr-only">Forms</h2>
    <div class="forms">{forms_html}</div>
    <div class="privacy-box">
      <h2>Your privacy</h2>
      <ul>
        <li>Our forms only ask for what we need to follow up.</li>
        <li>Please don't share private health details in a form. Forms aren't checked 24/7. If you need help now, <a href="tel:988">call or text 988</a>.</li>
        <li>If you're under 18, let a parent or guardian know when you sign up to volunteer or attend an event.</li>
      </ul>
    </div>
  </div>
</section>
<section class="band" aria-labelledby="events-h">
  <div class="wrap">
    <h2 id="events-h">Upcoming events</h2>
    <div class="placeholder"><span class="tag-ph">Coming soon</span><p><strong>Next events.</strong> Dates, places, and sign-ups will show up here.</p><p>Until then, event news is posted on <a data-link="instagram" href="{IG}">Instagram @teenmindsmatter3</a>.</p></div>
  </div>
</section>
"""
page("get-involved.html", "Get involved | Teen Minds Matter", "Volunteer, sign up for events, contact us, share feedback, or partner with Teen Minds Matter.", "get-involved.html", gi)

# ---------------- Impact ----------------
TIMELINE = [
    ("March 2026", "Cards and first presentations", "We donated cards to the Dilworth Center and Teen Health Connection, and presented at Harris Road Middle School."),
    ("April 2026", "State champions", "Our project placed first in SkillsUSA Community Service at the North Carolina state conference."),
    ("June 2026", "Nationals", "We took the project to the SkillsUSA National Conference in Atlanta."),
    ("July 2026", "Behavioral health center ribbon-cutting", "A Teen Minds Matter co-founder was featured in county coverage of the Stephen M. Morris Behavioral Health Center opening ceremony."),
    ("November 2026", "Growing the team", "We started recruiting students who want to open chapters at their own schools."),
]
timeline_html = "".join(f'<li><p class="when">{w}</p><div><h3>{t}</h3><p>{d}</p></div></li>' for w, t, d in TIMELINE)
imp = page_head("Small team, real impact",
                "We're students turning concern about teen mental health into community action, accessible information, and conversations that reduce stigma.") + """
<section aria-labelledby="hl-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="hl-h">From a local idea to community action</h2><p>We focus on making support easier to find and giving young people more opportunities to talk about mental health.</p></div>
    <div class="wins">
      <div class="win"><div class="big">1st of 10 teams</div><div><h3>NC State Champion, SkillsUSA Community Service Project</h3><p>Our teen mental health community service project placed first at the North Carolina state level.</p></div></div>
      <div class="win"><div class="big">Community tournaments</div><div><h3>Fundraising and awareness</h3><p>We organized tournaments to introduce Teen Minds Matter to the community, create opportunities for conversations about mental health, and raise funds for nonprofit organizations. One volleyball fundraiser supported the Dilworth Center.</p></div></div>
      <div class="win"><div class="big">National participation</div><div><h3>Sharing student perspectives</h3><p>Our team represented Teen Minds Matter through SkillsUSA's national competition. Conversations with students from other states gave us perspectives on challenges young people face and ideas to bring back to our community.</p></div></div>
      <div class="win"><div class="big">About $930</div><div><h3>Raised for the Dilworth Center</h3><p>Our fundraising total for the Dilworth Center as of June 2026.</p></div></div>
      <div class="win"><div class="big">75+ cards</div><div><h3>Encouraging cards for the Dilworth Center</h3><p>Students made cards for people getting support there. We also made 75 cards for Teen Health Connection.</p></div></div>
      <div class="win"><div class="big">2 schools</div><div><h3>Mental health presentations</h3><p>We spoke with students at Harris Road Middle School and Cox Mill High School.</p></div></div>
    </div>
  </div>
</section>
<section class="band" aria-labelledby="tl-h">
  <div class="wrap narrow">
    <h2 id="tl-h">How we got here</h2>
    <ol class="timeline">TIMELINE_HTML</ol>
  </div>
</section>
<section aria-labelledby="num-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="num-h">How we measure our impact</h2><p>Participation and fundraising help us understand our reach. They do not measure changes in mental health or prove that a particular intervention works.</p></div>
    <div class="grid grid-2">
      <article class="card stat"><div class="num">~1,200</div><h3>People reached at events</h3><p>Our team's estimate of unique people reached through community awareness and fundraising activities. This does not include social-media views.</p></article>
      <article class="card stat"><div class="num">~$2,300</div><h3>Raised for nonprofit causes</h3><p>Our team's approximate fundraising total across events. Funds raised and funds actually distributed to beneficiaries are separate measures.</p></article>
    </div>
    <p class="fine-print"><strong>Reporting note:</strong> Approximate, team-reported totals as of December 2026; not independently audited. We will update them as we reconcile our event and fundraising records. We do not publish attendees' names, personal health stories, or confidential information.</p>
  </div>
</section>
<section aria-labelledby="tools-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="tools-h">Making resources easier to reach</h2><p>Our digital work extends beyond events. It gives students a way to find information and support on their own time.</p></div>
    <div class="grid grid-2">
      <article class="card"><h3>Website and local resources</h3><p>Our site brings together general information, support listings in our resource directory, and ways to get involved.</p><a href="resources.html">Explore resources</a></article>
      <article class="card"><h3>Free support-tools app</h3><p>Short grounding and breathing tools, guides, and quick access to support. The app doesn't require an account, and it doesn't track users.</p><a href="app/">Open the TMM app</a></article>
      <article class="card"><h3>Social outreach</h3><p>We share awareness posts and event updates on Instagram to help people discover Teen Minds Matter and learn about upcoming opportunities.</p><a href="https://www.instagram.com/teenmindsmatter3/" data-link="instagram">Follow our updates</a></article>
      <article class="card"><h3>Ways to participate</h3><p>Students and community members can learn about volunteering, events, partnership opportunities, and feedback through our get-involved page and QR links.</p><a href="get-involved.html">Get involved</a></article>
    </div>
  </div>
</section>
<section class="band" aria-labelledby="community-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="community-h">In our community</h2><p>Learn more about the story through these public features from Cabarrus County.</p></div>
    <div class="grid grid-2">
      <article class="card"><h3>County interview · May 2026</h3><p>CabCoTV spoke with the three students about their fundraising, social campaigns, and award-winning community service project.</p><a href="https://www.youtube.com/watch?v=M7o66GA9fqg">Watch the Cabarrus County interview</a></article>
      <article class="card"><h3>Behavioral health center opening</h3><p>A Teen Minds Matter co-founder shared a youth perspective at the opening of the Stephen M. Morris Behavioral Health Center. The county's report explains the center's role in expanding access to care.</p><a href="https://www.cabarruscounty.us/News/Ribbon-cut-at-Stephen-M.-Morris-Behavioral-Health-Center">Read the county's coverage</a></article>
    </div>
    <p class="fine-print">These links document public coverage of our work. They do not imply endorsement or formal partnerships.</p>
  </div>
</section>
<section id="next" aria-labelledby="next-h">
  <div class="wrap narrow">
    <h2 id="next-h">What's next</h2>
    <ul class="next-list">
      <li><h3>Building continuity</h3><p>We are working toward a sustainable organizational structure, including nonprofit formation. This is in progress, not a claim of registered nonprofit or tax-exempt status.</p></li>
      <li><h3>Research brief on screen time</h3><p><cite>Adolescent Screen Time and Mental Health: Cabarrus County vs. National Evidence</cite> is a student research brief we plan to publish after review.</p></li>
      <li><h3>Screen-free sleep kits</h3><p>A planned micro-campaign to encourage healthier sleep habits. We have not yet reported results from it.</p></li>
    </ul>
    <div class="btn-row" style="margin-top:24px"><a class="btn btn-primary" href="get-involved.html">Get involved</a><a class="btn btn-ghost" href="resources.html">Find support</a></div>
  </div>
</section>
"""
page("impact.html", "Our impact | Teen Minds Matter", "What Teen Minds Matter has accomplished: community events, fundraising, digital resources, recognition, and future plans.", "impact.html", imp.replace("TIMELINE_HTML", timeline_html))


# ---------------- Team toolkit ----------------
def checklist(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
EVENT = [
    ("Four weeks before", ["Pick one goal: raise awareness, raise money, or recruit members", "Get an adult sponsor and written permission for the space", "Set a budget and choose who the money goes to", "Ask that nonprofit if you can use its name"]),
    ("Two weeks before", ["Post the event and share the sign-up form", "Give every volunteer one job", "Ask a school counselor what to do if someone needs help that day"]),
    ("The day of", ["Count people at the door and write the number down", "Put 988 and 741741 on a sign everyone can see", "Have two people count any money, with an adult there", "Ask before taking photos; under 18 needs a parent's okay"]),
    ("Within two days", ["Add the numbers to the impact tracker", "Save the donation receipt", "Thank volunteers and sponsors", "Write down one thing to change next time"]),
]
POSTS = [
    ("Event announcement", "[Event] is happening on [date] at [place]. Come for [activity], and help support [nonprofit]. Sign up at the link in our bio."),
    ("Check-in", "How are you, really? You don't need a perfect answer. If today is heavy, tell one person you trust, or call or text 988 any time."),
    ("Event recap", "Thank you to the [number] people who came to [event]. Together we raised $[amount] for [nonprofit]. Next up: [what's next]."),
    ("Join the team", "Want to make it easier to talk about mental health at your school? We're looking for students to help. No experience needed. Link in bio."),
]
tk = page_head("Team toolkit", "Plans and templates for Teen Minds Matter members and new chapters. Copy them, change them, make them yours.") + f"""
<section aria-labelledby="ev-h">
  <div class="wrap narrow">
    <h2 id="ev-h">Plan an event</h2>
    {"".join(f'<details class="topic"{" open" if n == 0 else ""}><summary>{t}</summary><div class="body">{checklist(i)}</div></details>' for n, (t, i) in enumerate(EVENT))}
  </div>
</section>
<section class="band" aria-labelledby="po-h">
  <div class="wrap narrow">
    <h2 id="po-h">Post templates</h2>
    <p class="muted">Swap out anything in [brackets].</p>
    {"".join(f'<div class="help"><h3>{t}</h3><p>{d}</p></div>' for t, d in POSTS)}
  </div>
</section>
<section aria-labelledby="tr-h">
  <div class="wrap narrow">
    <h2 id="tr-h">Track your impact</h2>
    <p>Fill in one row after every event. Write how you counted, so the numbers hold up later.</p>
    <div class="btn-row"><a class="btn btn-primary" href="assets/impact-tracker.csv" download>Download the tracker</a></div>
    <p class="fine-print">Opens in Google Sheets or Excel. Never put names, ages, or anything someone told you about their health in it. Totals only.</p>
    <div class="privacy-box">
      <h2>Stay safe, stay honest</h2>
      <ul>
        <li>We raise awareness. We don't counsel or diagnose, and we never promise to keep a safety worry secret.</li>
        <li>If someone might be in danger, tell a trusted adult right away and call or text <a href="tel:988">988</a>, or call <a href="tel:911">911</a>.</li>
        <li>Never post details about how someone was hurt or died.</li>
        <li>Only name partners, share quotes, or post faces with permission.</li>
      </ul>
    </div>
  </div>
</section>
"""
page("toolkit.html", "Team toolkit | Teen Minds Matter", "Event checklists, social media templates, and an impact tracker for Teen Minds Matter members and chapters.", "toolkit.html", tk)

# ---------------- 404 ----------------
nf = page_head("This page wandered off", "Let's get you back on track.") + """<section><div class="wrap"><div class="btn-row"><a class="btn btn-primary" href="index.html">Go home</a><a class="btn btn-ghost" href="resources.html">Find support</a></div></div></section>"""
page("404.html", "Page not found | Teen Minds Matter", "Page not found.", "", nf)

exec(open(ROOT / "build_go.py", encoding="utf-8").read())  # QR landing page + short QR routes

# ---------------- Shared data for the app ----------------
(ROOT / "app" / "data.js").write_text(
    "/* Generated by build.py — edit content there. */\nwindow.TMM_DATA = " +
    json.dumps({"helpNow": HELP_NOW, "local": LOCAL,
                "topics": [{"title": t, "id": i, "paras": p} for t, i, p in TOPICS],
                "forms": [{"key": k, "icon": ic, "title": t, "desc": d, "asks": a} for k, ic, t, d, a in FORMS]},
               ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print("built")
