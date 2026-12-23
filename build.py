#!/usr/bin/env python3
"""Writes the site's HTML from one place, so the nav, footer and questions are never out of step.

    SUPPORT_EMAIL=... python3 build.py            (publish.sh runs this)

parts/privacy.md is a copy of the app's own policy (Waitly/Resources/privacy.md in the app repo): change
that one first, then copy it here. The address is only ever a
link behind "Email support", never text on a page, and it isn't kept in this file.
"""
import html, json, os, pathlib, re, sys

if "@" not in os.environ.get("SUPPORT_EMAIL", ""): sys.exit(__doc__)
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "parts")); sys.dont_write_bytecode = True
from street import night, street
POLICY = (HERE / "parts/privacy.md").read_text()
MAIL = "mailto:" + html.escape(os.environ["SUPPORT_EMAIL"].strip())
URL = "https://codyni123.github.io/waitly-site/"
TERMS = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
# None until release, when the page says "Coming soon". On release day set it to
# "https://apps.apple.com/app/id6796882485" and rebuild: the App Store badge takes over.
APP_STORE = None

# The website's own section of the privacy page. It lives here, not in parts/privacy.md, because that file
# must match the app's policy and the app has no Google Analytics.
WEBSITE = """<h2>This website</h2>
    <p>These web pages are separate from the app. They use Google Analytics to count visits and see which pages get read. It sets cookies in your browser and sends Google details such as the page address, your browser and device type, and an approximate location. Nothing from the waitly app is connected to either. To opt out, block cookies for this site or use a content blocker.</p>
    <p>The site is hosted by GitHub Pages, which may keep standard server logs, such as IP addresses, under <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>.</p>"""

FAQ = [
    ("Which spots are on waitly?", "A short list to start: 18 cafés, dessert shops, bakeries, taquerias and restaurants around Los Angeles, most of them known for a line. If yours is missing, write to us from the support page."),
    ("Where do the numbers come from?", "Live waits come from people at the spot, who report how long the line looks or time their own wait. When nobody has reported lately, waitly shows the usual wait for that day and hour in gray. Usual waits start as our own estimates and sharpen as reports come in."),
    ("Is waitly free?", "Yes. Every wait, today’s best time, chat and reporting are free, along with alerts for 5 spots. Regular is an optional upgrade, and you can earn it by reporting."),
    ("Do I need an account?", "Yes, through Sign in with Apple. It keeps your alerts and reports together, and you can delete the account and its data in Settings."),
    ("Can people see that I’m at a spot?", "Only if you say so. A report reads “someone here” unless you post it with your handle. A chat message shows your handle, with a “Here” mark if you sent it from the spot. Your location itself is never shown."),
    ("What does it run on?", "iPhone with iOS 18 or later. There’s no Android version."),
]

SUPPORT = [
    ("Waits and reports", [
        ("Why is a number gray?", "Nobody has reported that line lately, so you’re seeing the usual wait for this day and hour. Green, orange and red numbers are live, and the time beside them says how old they are."),
        ("How do I report a line?", "Open the spot, tap Report the line, choose short, medium or long, and post. You can add how many people are in line, a photo or a note."),
        ("Why can’t I report from home?", "Reports count only from the spot, so the board stays true. If you’re there and still can’t report, check that location is on for waitly in iPhone Settings."),
        ("A wait or the hours are wrong. What can I do?", "If you’re at the spot, report the line and it updates for everyone. For wrong hours or details, email us the name of the spot and what should change."),
        ("What is a line check?", "It asks how the line is right now. The next report at that spot answers everyone who asked."),
    ]),
    ("Alerts", [
        ("I didn’t get an alert.", "Check that notifications are allowed for waitly in iPhone Settings, and that the kind you want is on in Profile → Settings. Alerts depend on reports, so a spot with no new reports won’t send one."),
        ("Why does waitly ask for location all the time?", "Only so it can ask how the line is when you arrive at a listed spot with the app closed. It’s optional. You can choose While Using the App, or turn off Arrival prompts in Settings."),
    ]),
    ("Regular", [
        ("What do I get?", "Alerts for as many spots as you like (free covers 5), smart alerts when a spot is unusually quiet, the week planner, and unlimited line history (free includes 15 looks a day)."),
        ("How do I earn it for free?", "Get 5 verified reports in a month. A report is verified when someone else confirms it, or when you time your wait with I’m in line. You stay a regular through the end of the next month."),
        ("How do I cancel?", "On your iPhone, open Settings, tap your name, then Subscriptions, and choose waitly. Cancel at least a day before it renews. The weekend pass ends by itself after 3 days."),
        ("I paid and it isn’t showing.", "Open Profile, tap Become a regular, then Restore purchases. Use the same Apple Account you paid with. For a refund, ask Apple at reportaproblem.apple.com."),
    ]),
    ("Chat and your account", [
        ("How do I report a message or block someone?", "Press and hold the message, then choose Report or Block. We review every report within 24 hours."),
        ("How do I delete my account?", "In waitly, go to Profile → Settings → Delete account. Your profile, reports, chats, photos and visits are deleted right away."),
    ]),
]


# The usual wait at each hour from 9 AM to 8 PM in the hero. parts/motion.html has the same numbers.
USUAL = [5, 8, 13, 18, 21, 20, 19, 16, 14, 9, 10, 7]


def head(title, about, path, up):
    store = '<meta name="apple-itunes-app" content="app-id=6796882485">\n' if APP_STORE else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<!-- Google tag (gtag.js), GA4 property "Waitly site" -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-53017XLJZ5"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-53017XLJZ5');
</script>
<title>{title}</title>
<meta name="description" content="{about}">
<link rel="canonical" href="{URL}{path}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#ffffff">
{store}<link rel="icon" href="{up}img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{up}img/touch-icon.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{about}">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{up}style.css">
"""


def brand(up):
    return f'<a class="brand" href="{up or "./"}" aria-label="waitly home"><img src="{up}img/favicon.png" alt="" width="30" height="30"><b>waitly</b></a>'


def nav(up, support=False):
    how = f'href="{up}#how-it-works">How it works</a>'
    get = f'<a class="wide" {how}' if APP_STORE else f'<a class="wide" href="{up}#questions">Questions</a>'
    last = f'<a class="get" href="{APP_STORE}">Get the app</a>' if APP_STORE else f'<a class="get" {how}'
    here = ' aria-current="page"' if support else ""
    return f"""<nav class="nav" aria-label="Main">
  <div class="shell">
    {brand(up)}
    <div class="links">{get}<a href="{up}support/"{here}>Support</a>{last}</div>
  </div>
</nav>
"""


def footer(up, script=""):
    store = f'<a href="{APP_STORE}">App Store</a>' if APP_STORE else ""
    return f"""<footer>
  <div class="shell">
    {brand(up)}
    <nav aria-label="Footer"><a href="{up}support/">Support</a><a href="{up}privacy/">Privacy</a><a href="{TERMS}">Terms of use</a>{store}</nav>
    <p class="copy">© 2026 waitly</p>
  </div>
</footer>
{script}</body>
</html>
"""


def faq(items, cls="faq"):
    rows = "\n".join(f"      <details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    return f'<div class="{cls}">\n{rows}\n    </div>'


def policy():
    parts, in_list, effective = [], False, ""
    for line in filter(None, POLICY.splitlines()):
        if line.startswith("# "): continue
        if line.startswith("Effective"): effective = line; continue
        bullet = line.startswith("- ")
        if bullet != in_list: parts.append("<ul>" if bullet else "</ul>"); in_list = bullet
        text = html.escape(line.removeprefix("## ").removeprefix("- "), quote=False)
        text = re.sub(r'"([^"]+)"', r"“\1”", text).replace("'", "’").replace("{{contact}}", f'<a href="{MAIL}?subject=waitly%20privacy">our support email</a>')
        if bullet and ": " in text:
            label, rest = text.split(": ", 1); text = f"<strong>{label}:</strong> {rest}"
        parts.append(f"<li>{text}</li>" if bullet else f"<h2>{text}</h2>" if line.startswith("## ") else f"<p>{text}</p>")
    if in_list: parts.append("</ul>")
    return effective, "\n    ".join(parts)


def write(path, text):
    file = HERE / path; file.parent.mkdir(exist_ok=True); file.write_text(text)


badge = f'<a class="appstore" href="{APP_STORE}" aria-label="Download waitly on the App Store"><img src="img/appstore-badge.svg" alt="Download on the App Store" width="168" height="56"></a>'
soon = '<p class="soon">Coming soon to the App Store</p>'
data = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "@id": URL + "#website", "url": URL, "name": "waitly", "inLanguage": "en"},
    {"@type": "MobileApplication", "@id": URL + "#app", "name": "Waitly: Wait Times", "alternateName": "waitly",
     "operatingSystem": "iOS 18 or later", "applicationCategory": "FoodApplication", "url": URL,
     "description": "Wait times at Los Angeles cafés, dessert shops and restaurants, reported by people who are there.",
     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "image": URL + "img/app-icon-512.png"},
    {"@type": "FAQPage", "@id": URL + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}

home = ((HERE / "parts/home.html").read_text().replace("{{faq}}", faq(FAQ, "faq rv"))
        .replace("{{hero_cta}}", badge if APP_STORE else soon)
        .replace("{{close_cta}}", badge if APP_STORE else soon)
        .replace("{{street}}", street()).replace("{{night}}", night())
        .replace("{{bars}}", "".join(f'<i style="--v:{round(m / 21 * 100)}"></i>' for m in USUAL)))
write("index.html", head("waitly: see the line before you go", "Wait times at Los Angeles cafés, dessert shops and "
      "restaurants, reported by people who are there. Free for iPhone.", "", "")
      + "<script>document.documentElement.classList.add('js')</script>\n"
      + f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n</head>\n<body>\n'
      + nav("") + home + footer("", (HERE / "parts/motion.html").read_text()))

sections = "\n".join(f"    <h2>{h}</h2>\n    {faq(items)}" for h, items in SUPPORT)
write("support/index.html", head("Support · waitly", "Help with waitly: waits, reports, alerts, regular, chat and your "
      "account, and how to reach us.", "support/", "../") + "</head>\n<body>\n" + nav("../", True)
      + f"""<main class="shell narrow prose">
    <div class="page-head"><h1>Questions, bugs, ideas</h1><p class="intro">Most answers are below. If yours isn’t, write to us.</p></div>
    <div class="panel">
      <p><b>Get in touch</b>Tell us the spot’s name and what you saw. For a bug, add your iPhone model and iOS version. A screenshot helps.</p>
      <a class="button" href="{MAIL}?subject=waitly%20support">Email support</a>
    </div>
{sections}
</main>
""" + footer("../"))

effective, text = policy()
assert text.count("<h2>Children</h2>") == 1
text = text.replace("<h2>Children</h2>", WEBSITE + "\n    <h2>Children</h2>")
write("privacy/index.html", head("Privacy policy · waitly", "What waitly collects, why, who can see it, and how to "
      "delete it.", "privacy/", "../") + "</head>\n<body>\n" + nav("../") + f"""<main class="shell narrow prose">
    <div class="page-head"><h1>Privacy policy</h1><p class="updated">{effective}</p></div>
    {text}
</main>
""" + footer("../"))

root = "/waitly-site/"
write("404.html", head("Page not found · waitly", "That page doesn’t exist.", "404.html", root)
      .replace("index, follow, max-image-preview:large", "noindex") + "</head>\n<body>\n" + nav(root)
      + f"""<main class="shell narrow nf"><div class="page-head"><h1>No line here.</h1>
<p class="intro">That page doesn’t exist, so there’s nothing to wait for.</p></div><p><a class="button" href="{root}">Go to the home page</a></p></main>
""" + footer(root))
urls = "".join(f"  <url><loc>{URL}{p}</loc></url>\n" for p in ("", "support/", "privacy/"))
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n")
