#!/usr/bin/env python3
"""Site QA. Usage: python3 _build/check.py [--launch]

Preview (default): every page has noindex, no beacon, no GA4 tag.
Launch: beacon, consent.js, and the gtag.js head tag on every page.
Launch fails if GA4_ID is empty, or if any page lacks the Cloudflare beacon,
the GA4 head snippet, or assets/consent.js.
Also checks canonicals, one h1, JSON-LD, legal line, dashes, descriptions,
titles under 60 characters, root-relative links, sitemap, robots, ads.txt,
CNAME, IndexNow key, and unsourced section numbers.
"""
import glob, os, re, sys, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config
import build as sitebuild

# Paths in _build/thin-noindex.txt are intentionally noindex (AdSense low-value-content fix, 20 Nov 2026).
import os as _os
_THIN = set()
try:
    with open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "thin-noindex.txt"), encoding="utf-8") as _fh:
        _THIN = {l.strip().strip("/") for l in _fh if l.strip() and not l.startswith("#")}
except FileNotFoundError:
    pass


def _thin_rel(rel):
    r = str(rel).replace("\\", "/")
    if r.endswith("index.html"):
        r = r[: -len("index.html")]
    return r.strip("/") in _THIN


files = [f for f in glob.glob(ROOT + "/**/*.html", recursive=True) if "/_build/" not in f]
home = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
LAUNCH = "noindex" not in home
if "--launch" in sys.argv and not LAUNCH:
    print("flag says launch but homepage is noindex"); sys.exit(1)
LEGAL = {"terms", "privacy", "disclaimer", "copyright", "ad-disclosure", "editorial-policy", "contact"}
FOOT_HREFS = ["/about/", "/contact/", "/privacy/", "/terms/", "/disclaimer/", "/copyright/", "/ad-disclosure/", "/image-policy/"]
GA4_ID = (getattr(config, "GA4_ID", "") or "").strip()
bad = 0
titles = {}
def fail(msg):
    global bad
    print(msg); bad += 1
if LAUNCH:
    if GA4_ID == "":
        fail("empty GA4_ID")
    elif not re.fullmatch(r"G-[A-Z0-9]+", GA4_ID):
        fail("bad GA4_ID")
linked = {}
for f in files:
    h = open(f, encoding="utf-8").read()
    rel = os.path.relpath(f, ROOT)
    top = rel.split("/")[0]
    vis = re.sub(r"<script.*?</script>", "", h, flags=re.S)
    vis = re.sub(r"<style.*?</style>", "", vis, flags=re.S)
    if "\u2013" in h or "\u2014" in h: fail("dash " + rel)
    if "github.io" in h: fail("github.io " + rel)
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try: json.loads(m)
        except Exception as e: fail("JSONLD %s %s" % (rel, e))
    if top not in LEGAL and rel != "404.html" and re.search(r"Joshua|Israel Ventures|©", vis):
        fail("LLC " + rel)
    if top in LEGAL and "is a trade name of Joshua Israel Ventures LLC" not in h:
        fail("nolegalline " + rel)
    if not re.search(r'<link rel="canonical" href="https://whichseating.com/', h):
        fail("canonical " + rel)
    if h.count("<h1") != 1: fail("h1 %s %d" % (rel, h.count("<h1")))
    dm = re.search(r'<meta name="description" content="(.*?)"', h)
    if not dm: fail("nodesc " + rel)
    elif len(html.unescape(dm.group(1))) > 155: fail("desc %d %s" % (len(html.unescape(dm.group(1))), rel))
    if LAUNCH:
        if rel != "404.html" and "noindex" in h and not _thin_rel(rel): fail("noindex " + rel)
        if "static.cloudflareinsights.com/beacon.min.js" not in h: fail("nobeacon " + rel)
        if 'src="/assets/consent.js' not in h: fail("noga4 " + rel)
        if 'id="cookie-settings"' not in h: fail("nocookie " + rel)
        if GA4_ID and GA4_ID not in h: fail("noga4id " + rel)
        if GA4_ID:
            head = h.split("</head>", 1)[0]
            if sitebuild.ga4_head(GA4_ID) not in head: fail("ga4-head " + rel)
    else:
        if "noindex" not in h: fail("preview-missing-noindex " + rel)
        if "beacon.min.js" in h: fail("preview-beacon " + rel)
        if "consent.js" in h or "WHICH_GA4_ID" in h or "googletagmanager.com" in h:
            fail("preview-ga4 " + rel)
    if rel.startswith("venues/") and rel.count("/") >= 2:
        if 'class="sources"' not in h or not re.search(r'href="https?://', h[h.find('class="sources"'):]):
            fail("nosource " + rel)
        # Section numbers are allowed only on a venue page that quotes a venue's
        # own seating page and is marked data-sourced-sections. Every other
        # venue page still fails, so a template cannot invent a section list.
        if re.search(r"\bsections?\s+\d+", vis, re.I) and 'data-sourced-sections="yes"' not in h:
            fail("section-number " + rel)
        if '"datePublished": "2026-11-16"' not in h: fail("datePublished " + rel)
        if 'href="/image-policy/"' not in h: fail("image-policy " + rel)
        if "/leagues/" not in h or "/guides/how-to-choose-a-seat/" not in h: fail("related " + rel)
    if rel != "404.html":
        if '"@type": "Article"' not in h: fail("noarticle " + rel)
        for href in FOOT_HREFS:
            if 'href="%s"' % href not in h: fail("footer %s %s" % (href, rel))
        if 'property="og:title"' not in h or 'property="og:description"' not in h or 'property="og:url"' not in h or 'property="og:image"' not in h:
            fail("og " + rel)
    if rel == "index.html" and '"@type": "WebSite"' not in h: fail("nowebsite")
    if rel != "404.html" and rel != "index.html" and "BreadcrumbList" not in h: fail("nobread " + rel)
    key = rel == "index.html" or rel.startswith(("venues/", "leagues/", "states/", "cities/", "guides/"))
    if key and "FAQPage" not in h: fail("nofaq " + rel)
    if rel == "privacy/index.html":
        if "Google Analytics 4" not in h: fail("privacy-ga4")
        if "Cloudflare Web Analytics" not in h: fail("privacy-cf")
        if "loads on every visit" not in h: fail("privacy-always")
        if "cookieless pings" not in h: fail("privacy-cookieless")
        if "loads only after" in h or "is not loaded unless" in h or "tag is not requested" in h or "stays unloaded" in h or "stays off until" in h:
            fail("privacy-old-gate")
    for img in re.finditer(r"<img\b[^>]*>", h, re.I):
        # Next-read card thumbs are decorative links to our own pages; the
        # article hero still needs the image-policy caption nearby.
        window = h[max(0, img.start() - 2500):img.start()]
        last_aside = window.rfind('<aside class="next-reads"')
        last_aside_end = window.rfind("</aside>")
        if last_aside != -1 and last_aside > last_aside_end:
            continue
        start = max(0, img.start() - 300)
        chunk = h[start:img.end() + 120]
        if 'href="/image-policy/"' not in chunk:
            fail("photo " + rel)
    if "FAQPage" in h:
        data = [json.loads(m) for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]
        nq = 0
        for d in data:
            if d.get("@type") == "FAQPage": nq = len(d.get("mainEntity") or [])
        nd = len(re.findall(r"<details>", h[h.find('class="faq"'):])) if 'class="faq"' in h else 0
        if nq != nd or nq == 0: fail("faq %s schema %d details %d" % (rel, nq, nd))
    t = re.search(r"<title>(.*?)</title>", h).group(1)
    t = html.unescape(t)
    titles.setdefault(t, []).append(rel)
    if len(t) >= 60: fail("longtitle %d %s" % (len(t), t))
    for l in re.findall(r'(?:href|src)="(/[^"#?]*)', h):
        p = os.path.join(ROOT, l.lstrip("/"))
        if not (os.path.isfile(p) or os.path.isfile(os.path.join(p, "index.html"))):
            fail("broken %s %s" % (rel, l))
        linked.setdefault(l, []).append(rel)
venue_hrefs = []
for f in files:
    rel = os.path.relpath(f, ROOT)
    if rel.startswith("venues/") and rel.endswith("index.html") and rel.count("/") == 2:
        venue_hrefs.append("/" + rel[: -len("index.html")])
if len(venue_hrefs) < 60: fail("venue count %d" % len(venue_hrefs))
for href in venue_hrefs:
    users = [r for r in linked.get(href, []) if not r.endswith(href.strip("/") + "/index.html") and r != href]
    # a venue is linked from other pages if the href appears outside its own file
    outsiders = [r for r in linked.get(href, []) if os.path.normpath(r) != os.path.normpath(href.strip("/") + "/index.html")]
    if not outsiders: fail("unlinked " + href)
for t, fs in titles.items():
    if len(fs) > 1: fail("duptitle %s %s" % (t, fs))
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc>", sm)
if any("github.io" in x for x in locs): fail("sitemap github.io")
if any("404" in x for x in locs): fail("404 in sitemap")
expected = []
for f in files:
    rel = os.path.relpath(f, ROOT)
    if rel == "404.html": continue
    if _thin_rel(rel): continue
    if rel == "index.html": expected.append("https://whichseating.com/")
    else: expected.append("https://whichseating.com/" + rel[: -len("index.html")])
if sorted(locs) != sorted(expected):
    fail("sitemap mismatch %d locs %d pages" % (len(locs), len(expected)))
if sm.count("<lastmod>") != len(locs): fail("sitemap lastmod")
robots = open(os.path.join(ROOT, "robots.txt"), encoding="utf-8").read()
for bot in ["Googlebot", "Bingbot", "GPTBot", "ClaudeBot", "PerplexityBot", "OAI-SearchBot", "CCBot", "Google-Extended", "Applebot-Extended", "Bytespider"]:
    if bot not in robots: fail("robots missing " + bot)
if "Sitemap: https://whichseating.com/sitemap.xml" not in robots: fail("robots sitemap")
llms = open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
for href in venue_hrefs:
    if "https://whichseating.com" + href not in llms: fail("llms missing " + href)
ads = open(os.path.join(ROOT, "ads.txt"), encoding="utf-8").read()
ads_pub = (getattr(config, "ADSENSE_PUB_TXT", "") or "").strip()
if ads_pub and ads_pub in ads:  # AdSense detached 21 Nov 2026 until the account is approved (see seo-central/site-seo-rules.md). Do not re-add.
    fail("ads.txt still has the AdSense line")
if False:
    adsense_pub = (getattr(config, "ADSENSE_PUB", "") or "").strip()
    if not adsense_pub:
        fail("empty ADSENSE_PUB")
    # Spot check homepage for AdSense readiness (meta + script, no ad units required).
    if 'name="google-adsense-account"' not in home: fail("adsense-meta")
    if adsense_pub not in home: fail("adsense-pub")
    if "pagead2.googlesyndication.com/pagead/js/adsbygoogle.js" not in home: fail("adsense-script")
if 'google-adsense-account' in home or "adsbygoogle.js" in home: fail("adsense tag must stay off until approval")
cname = open(os.path.join(ROOT, "CNAME"), encoding="utf-8").read().strip()
if cname != "whichseating.com": fail("CNAME " + cname)
key = config.INDEXNOW_KEY
key_path = os.path.join(ROOT, key + ".txt")
if not os.path.isfile(key_path) or open(key_path, encoding="utf-8").read().strip() != key:
    fail("indexnow-key")
cj_path = os.path.join(ROOT, "assets/consent.js")
if not os.path.isfile(cj_path):
    fail("consent.js missing")
else:
    cj = open(cj_path, encoding="utf-8").read()
    if "googletagmanager.com" in cj: fail("consent-injects-gtag")
    if "createElement(\"script\")" in cj or "createElement('script')" in cj: fail("consent-injects-script")
    if "ga-disable" in cj: fail("consent-ga-disable")
    if "text/plain" in cj: fail("consent-text-plain")
    if "whichseating_ga_consent" not in cj: fail("consent-key")
    if 'analytics_storage: "denied"' not in cj: fail("consent-update-denied")
    if 'analytics_storage: "granted"' not in cj: fail("consent-update-granted")
    if 'data-consent="yes"' not in cj or 'data-consent="no"' not in cj: fail("consent-buttons")
    if ">Accept</button>" not in cj or ">Decline</button>" not in cj: fail("consent-labels")
    if "ad_storage" in cj or "ad_user_data" in cj or "ad_personalization" in cj:
        fail("consent-ads-must-stay-on-the-default")
if GA4_ID:
    sample = sitebuild.ga4_head(GA4_ID)
    i_region = sample.find("analytics_storage:'denied',region:[")
    i_grant = sample.find("analytics_storage:'granted'")
    i_reject = sample.find("if(c==='no'){gtag('consent','update',{analytics_storage:'denied'})")
    i_accept = sample.find("else if(c==='yes'){gtag('consent','update',{analytics_storage:'granted'})")
    i_config = sample.find("gtag('config','%s')" % GA4_ID)
    i_src = sample.find("https://www.googletagmanager.com/gtag/js?id=" + GA4_ID)
    if not (0 <= i_region < i_grant < i_reject < i_accept < i_config < i_src):
        fail("ga4-snippet-order")
    region_blob = sample[i_region:i_grant]
    for code in sitebuild.GA4_CONSENT_REGION:
        if "'" + code + "'" not in region_blob: fail("ga4-region-missing " + code)
    if len(sitebuild.GA4_CONSENT_REGION) != len(set(sitebuild.GA4_CONSENT_REGION)):
        fail("ga4-region-dup")
    if len(sitebuild.GA4_CONSENT_REGION) != 32:
        fail("ga4-region-count %d" % len(sitebuild.GA4_CONSENT_REGION))
    for signal in ("ad_storage:'denied'", "ad_user_data:'denied'", "ad_personalization:'denied'", "wait_for_update:500"):
        if signal not in sample: fail("ga4-snippet " + signal)
print("files", len(files), "venues", len(venue_hrefs), "launch" if LAUNCH else "noindex", "issues", bad)
sys.exit(1 if bad else 0)
