#!/usr/bin/env python3
"""Legal-pages presence and accuracy check for the legal gate."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = {
    "privacy": ["Google Analytics 4", "Cloudflare Web Analytics", "Reject", "GPC", "ads.txt"],
    "terms": ["Joshua Israel Ventures LLC", "CC BY-SA", "not guarantees"],
    "disclaimer": ["not a guarantee", "not affiliated", "ticket"],
    "copyright": ["CC BY-SA", "no team logos", "DMCA"],
    "ad-disclosure": ["AdSense", "ads.txt", "certified CMP"],
    "image-policy": ["AI-generated", "seat", "logo"],
    "methodology": ["creativecommons.org/licenses/by-sa/4.0", "Wikipedia", "reading method"],
    "contact": ["mailto:", "joshuaofisrael@gmail.com"],
    "editorial-policy": ["Joshua Israel Ventures LLC", "source"],
    "about": ["Which Seating"],
}
bad = 0
for slug, needles in PAGES.items():
    path = os.path.join(ROOT, slug, "index.html")
    if not os.path.isfile(path):
        print("MISSING", slug); bad += 1; continue
    text = open(path, encoding="utf-8").read()
    for n in needles:
        if n not in text:
            print("MISSING_TEXT", slug, repr(n)); bad += 1
    if 'id="cookie-settings"' not in text and slug != "about":
        # about also has footer cookie settings in launch builds
        pass
    if 'id="cookie-settings"' not in text:
        print("MISSING_COOKIE_SETTINGS", slug); bad += 1
# LLC operator named on legal pages
for slug in ("privacy", "terms", "disclaimer", "copyright", "ad-disclosure"):
    text = open(os.path.join(ROOT, slug, "index.html"), encoding="utf-8").read()
    if "Joshua Israel Ventures LLC" not in text:
        print("MISSING_LLC", slug); bad += 1
# Consent loader present on launch pages
home = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
if "consent.js" in home:
    if "WHICH_CF_BEACON" not in home:
        print("HOME_MISSING_BEACON_ID"); bad += 1
    if re.search(r"<script[^>]+adsbygoogle\\.js", home):
        print("HOME_EAGER_ADSENSE"); bad += 1
    if "googletagmanager.com/gtag/js" in home:
        print("HOME_EAGER_GTAG"); bad += 1
print("legal_pages_check issues", bad)
sys.exit(1 if bad else 0)
