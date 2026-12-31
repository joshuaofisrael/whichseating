# Sourced Broadway and theatre seat guides for Which Seating.
# Capacities and access lines are copied from the linked official theatre pages
# retrieved 31 Dec 2026. This module does not invent rankings, prices, or
# section numbers beyond what those pages print.

import json
import os
import re
import html as html_lib
import config

V = config.VERIFIED_31
D = config.RUN_31
HERE = os.path.dirname(os.path.abspath(__file__))
THEATERS = json.load(open(os.path.join(HERE, "theaters.json"), encoding="utf-8"))

ACCESS_HUB = "https://www.shubert.nyc/accessibility/"


def E(s):
    return html_lib.escape(s)


def a(href, label):
    return '<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (href, label)


def _clean(name, text):
    if "\u2013" in text or "\u2014" in text or "%" in text:
        raise SystemExit("bad character in " + name)
    if "\u2018" in text or "\u2019" in text or "\u201c" in text or "\u201d" in text:
        raise SystemExit("smart quote in " + name)


def _plain(s):
    if not s:
        return ""
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")
    s = re.sub(r"\s+", " ", s).strip()
    # Drop leading label noise when we already have a heading.
    s = re.sub(r"^(Orchestra Location:|Orchestra:|Mezzanine Location:|Mezzanine:|Mezzanine\(second level\):|Mezzanine \(second level\):|Balcony Location:|Balcony:)\s*", "", s, flags=re.I)
    return s


def _fmt_num(n):
    return "{:,}".format(int(str(n).replace(",", "")))


def theater_records():
    """Venue-shaped records merged into the site venue list."""
    out = []
    for t in THEATERS:
        sources = [{
            "title": t["official_title"],
            "url": t["official_url"],
            "publisher": t["publisher"],
            "role": "official",
        }]
        if t["publisher"] == "The Shubert Organization":
            sources.append({
                "title": "Shubert Audience Services",
                "url": ACCESS_HUB,
                "publisher": "The Shubert Organization",
                "role": "extra",
            })
        opened = t.get("opened") or ""
        out.append({
            "name": t["name"],
            "slug": t["slug"],
            "city": t["city"],
            "state": t["state"],
            "opened": opened,
            "roof_label": t["roof_label"],
            "teams": [{"league": "broadway", "name": t["operator"]}],
            "capacities": list(t["capacities"]),
            "surface": "",
            "ballpark_type": "",
            "center_field": "",
            "notes": [],
            "sources": sources,
            "_theater": t,
        })
    return out


def _level_sentence(t):
    bits = []
    for lv in t["levels"]:
        bits.append("%s %s" % (lv["label"], _fmt_num(lv["value"])))
    return ", ".join(bits)


def _quick(t):
    items = []
    items.append("<li><strong>House total.</strong> %s seats on the official theatre page.</li>" % _fmt_num(t["capacities"][0]["value"]))
    items.append("<li><strong>Levels printed.</strong> %s.</li>" % _level_sentence(t))
    wc = next((x for x in t.get("included", []) if x["label"] == "Wheelchair"), None)
    ata = next((x for x in t.get("included", []) if x["label"] == "Aisle Transfer Arm"), None)
    if wc:
        items.append("<li><strong>Wheelchair seats in the printed total.</strong> %s.</li>" % wc["value"])
    elif t.get("wheelchair_locations"):
        items.append("<li><strong>Wheelchair seating.</strong> The official page prints named wheelchair locations.</li>")
    if ata:
        items.append("<li><strong>Aisle transfer arms in the printed total.</strong> %s.</li>" % ata["value"])
    elev = _plain(t.get("elevators") or "")
    if elev:
        items.append("<li><strong>Elevators.</strong> %s</li>" % E(elev))
    else:
        items.append("<li><strong>Best seat ranking.</strong> The official page does not rank sections for view or value.</li>")
    return "<ul>" + "".join(items) + "</ul>"


def _pairs(t):
    name = t["name"]
    total = _fmt_num(t["capacities"][0]["value"])
    levels = _level_sentence(t)
    elev = _plain(t.get("elevators") or "") or "The official page does not describe an elevator for the seating levels."
    access = _plain(t.get("access_info") or "") or "Open the official theatre page linked in the sources for the current access line."
    return [
        ("What are the best seats at %s?" % name,
         "The official page does not rank seats for view or value. It prints the house levels and the total. On that chart the Orchestra is the lowest level, closest to the stage."),
        ("How many seats does %s have?" % name,
         "The official page lists %s seats. The printed levels are %s." % (total, levels)),
        ("Is %s wheelchair accessible?" % name,
         access),
        ("Does %s have an elevator to the upper levels?" % name,
         elev),
        ("Who operates %s?" % name,
         "%s. This guide is not affiliated with the operator or with any production." % t["operator"]),
    ]


def _leftout(t):
    bits = [
        "<h2>What we left out</h2>",
        '<div class="leftout"><ul>',
        "<li>A ranked list of best seats for view or value. The official page does not print one.</li>",
        "<li>Prices and fees. They change by production and by performance.</li>",
        "<li>A shade map. The building is indoor on the official page.</li>",
    ]
    if not t.get("sum_matches_total", True):
        bits.append(
            "<li>A reconciliation of the %s section counts (sum %s) with the printed total %s beyond copying both figures. The page lists an Orchestra Pit of %s as included in numbers above.</li>"
            % (
                t["name"],
                _fmt_num(t["section_sum"]),
                _fmt_num(t["capacities"][0]["value"]),
                next((x["value"] for x in t.get("included", []) if x["label"] == "Orchestra Pit"), "not stated"),
            )
        )
    if not _plain(t.get("mezzanine_location") or ""):
        bits.append("<li>A step count to the mezzanine. The page did not print one in the access block we opened.</li>")
    bits.append("</ul></div>")
    return "\n".join(bits)


def _related(heading, items):
    """Text related links without AI thumbnail captions."""
    bits = ['<aside class="compare" aria-label="%s"><h2>%s</h2><ul>' % (E(heading), E(heading))]
    for href, title, blurb in items:
        bits.append('<li><a href="%s">%s</a>. %s</li>' % (href, E(title), E(blurb)))
    bits.append("</ul></aside>")
    return "".join(bits)


def _body(t, nr, cb):
    name = t["name"]
    official = a(t["official_url"], "official %s page" % name)
    total = _fmt_num(t["capacities"][0]["value"])
    levels = _level_sentence(t)
    mid = _related("Related guides", [
        ("/leagues/broadway/", "Broadway theatres", "Every Broadway house page in this guide."),
        ("/guides/how-to-choose-a-seat/", "How to choose a seat", "Read the chart levels before you buy."),
        ("/guides/accessible-seating/", "Accessible seating", "Wheelchair inventory is sold per performance."),
        ("/guides/sections-to-skip/", "Sections to skip", "A limited view note on the ticket still governs."),
    ])

    peers = [x for x in THEATERS if x["slug"] != t["slug"]]
    # Prefer same operator peers
    same = [x for x in peers if x["operator"] == t["operator"]]
    pick = (same or peers)[:3]
    end = _related("Check another theatre", [
        ("/venues/%s/" % p["slug"], p["name"], "Official total %s." % _fmt_num(p["capacities"][0]["value"]))
        for p in pick
    ] + [("/leagues/broadway/", "Broadway hub", "All theatre pages in this guide.")])

    compare = cb(
        "Check another Broadway house",
        "Each page copies the levels and access lines from that theatre's own site. Start with the %s, then compare a second house."
        % ('Shubert specs pages' if t["publisher"] == "The Shubert Organization" else "Roundabout theatre page"),
        [("/venues/%s/" % p["slug"], p["name"]) for p in pick] + [("/leagues/broadway/", "Broadway theatres")],
    )

    # Levels table
    rows = []
    for lv in t["levels"]:
        rows.append("<tr><th scope=\"row\">%s</th><td>%s</td></tr>" % (E(lv["label"]), E(_fmt_num(lv["value"]))))
    for inc in t.get("included") or []:
        rows.append("<tr><th scope=\"row\">%s (included in numbers above)</th><td>%s</td></tr>" % (E(inc["label"]), E(inc["value"])))
    rows.append("<tr><th scope=\"row\">Total on the official page</th><td>%s</td></tr>" % E(total))
    level_table = '<div class="tablewrap"><table class="stats"><tbody>%s</tbody></table></div>' % "".join(rows)

    orch = _plain(t.get("orchestra_location") or "")
    mezz = _plain(t.get("mezzanine_location") or "")
    balc = _plain(t.get("balcony_location") or "")
    access = _plain(t.get("access_info") or "")
    elev = _plain(t.get("elevators") or "")
    rest = _plain(t.get("restroom") or "")
    wc = _plain(t.get("wheelchair_locations") or "")
    aisle = _plain(t.get("aisle_transfer_locations") or "")
    street = _plain(t.get("street") or "")

    html = []
    html.append("<h2>The levels the house prints</h2>")
    html.append(
        "<p>On %s the %s lists a total of %s seats. The printed levels are %s. Stage type on that page: %s.</p>"
        % (V, official, total, levels, E(t.get("stage_type") or "not stated"))
    )
    if street:
        html.append("<p>Address on the specs block: %s, New York, NY.</p>" % E(street))
    html.append(level_table)
    html.append(
        '<p class="note">Section counts and the total are copied from the official page. Wheelchair and aisle transfer figures marked included are subsets of that total, not extra seats.</p>'
    )
    if not t.get("sum_matches_total", True):
        html.append(
            "<p>The Orchestra, Front Mezzanine, Rear Mezzanine, and Boxes figures on that page sum to %s. The same page lists total %s. This guide prints both and does not invent a missing band to close the gap.</p>"
            % (_fmt_num(t["section_sum"]), total)
        )
    if t.get("amenities_note"):
        html.append("<p>%s</p>" % E(_plain(t["amenities_note"])))

    html.append(mid)
    html.append("<h2>How to read this house</h2>")
    html.append(
        "<div class=\"method\"><p>On a Broadway seating chart the Orchestra is the lowest level and the closest straight on view of the stage. A Front Mezzanine sits above the Orchestra. A Rear Mezzanine or a Balcony sits higher and farther from the stage. Boxes sit at the sides. Standing room, when the page lists it, is standing, not a chair. This is our method for reading the printed levels. It is not a ranking from the theatre.</p></div>"
    )
    html.append(
        "<p>The official page does not publish a best seat for value or a best seat for view. If a ticket says limited view, obstructed view, or partial view, that label is the fact. See <a href=\"/guides/sections-to-skip/\">sections to skip</a>.</p>"
    )

    html.append("<h2>Access lines on the official page</h2>")
    if access:
        html.append("<p>%s</p>" % E(access))
    else:
        html.append("<p>The page we opened did not print a short access summary line beyond the seating counts. Use the linked official page for the current access block.</p>")
    if orch:
        html.append("<p><strong>Orchestra.</strong> %s</p>" % E(orch))
    if mezz:
        html.append("<p><strong>Mezzanine.</strong> %s</p>" % E(mezz))
    if balc:
        html.append("<p><strong>Balcony.</strong> %s</p>" % E(balc))
    if elev:
        html.append("<p><strong>Elevators.</strong> %s</p>" % E(elev))
    if rest:
        html.append("<p><strong>Restrooms.</strong> %s</p>" % E(rest))
    if wc:
        html.append("<p><strong>Wheelchair locations printed.</strong> %s</p>" % E(wc))
    if aisle:
        html.append("<p><strong>Aisle transfer or folding armrest seats printed.</strong> %s</p>" % E(aisle))
    if t["publisher"] == "The Shubert Organization":
        html.append(
            "<p>Shubert Audience Services describes closed captioning, audio description, and assistive listening across Shubert theatres on the %s page. Devices and timing rules are on that page, not invented here.</p>"
            % a(ACCESS_HUB, "Shubert Audience Services")
        )
    html.append(
        "<p>Accessible inventory is still sold per performance. Confirm the path from your entrance on the ticket. <a href=\"/guides/accessible-seating/\">Accessible seating</a>.</p>"
    )
    html.append(compare)
    html.append(
        "<p>Operator on this page: %s. City on the source list: New York City. The <a href=\"/leagues/broadway/\">Broadway hub</a> collects every theatre guide in this set.</p>"
        % E(t["operator"])
    )
    return "".join(html), end


def venues(next_reads, compare_box, hero_photo=None):
    out = {}
    for t in THEATERS:
        html, end = _body(t, next_reads, compare_box)
        pairs = _pairs(t)
        pack = {
            "html": html,
            "end": end,
            "quick": _quick(t),
            "pairs": pairs,
            # Official links already sit on the venue record; keep upgrades empty
            # so sources_html does not print them twice.
            "sources": [],
            "leftout": _leftout(t),
            "desc": "Seat guide for %s: official capacity %s, printed levels, and access lines. No invented rankings."
                    % (t["name"], _fmt_num(t["capacities"][0]["value"])),
            "title": "Best Seats at %s" % t["name"],
            "photo": "",  # no AI hero; bowl diagram only
            "image": "/og.png",
            "verified": V,
            "mod": D,
        }
        if len(pack["title"]) >= 60:
            pack["title"] = "Best Seats: %s" % t["name"]
        if len(pack["title"]) >= 60:
            pack["title"] = t["name"] + " Seats"
        if len(pack["desc"]) > 155:
            pack["desc"] = "Official capacity, levels, and access lines at %s. No invented seat rankings." % t["name"]
        for key in ("html", "end", "quick", "leftout", "desc", "title", "photo"):
            _clean(t["slug"] + " " + key, pack[key])
        for q, ans in pack["pairs"]:
            _clean(t["slug"] + " faq", q + ans)
        if len(pack["title"]) >= 60:
            raise SystemExit("title %d %s" % (len(pack["title"]), t["slug"]))
        if len(pack["desc"]) > 155:
            raise SystemExit("desc %d %s" % (len(pack["desc"]), t["slug"]))
        out[t["slug"]] = pack
    return out


def hub(next_reads, compare_box):
    n = len(THEATERS)
    shubert = sum(1 for t in THEATERS if t["publisher"] == "The Shubert Organization")
    roundabout = n - shubert
    cards = []
    for t in sorted(THEATERS, key=lambda x: x["name"].casefold()):
        cards.append(
            '<li class="card"><h3><a href="/venues/%s/">%s</a></h3><p>%s. Capacity %s. %s.</p></li>'
            % (
                t["slug"],
                E(t["name"]),
                E(t["operator"]),
                E(_fmt_num(t["capacities"][0]["value"])),
                E(", ".join(lv["label"] for lv in t["levels"])),
            )
        )
    intro = (
        "There are %d Broadway theatre guides in this set. %d use The Shubert Organization theatre specs pages. "
        "%d use Roundabout Theatre Company venue pages. Capacities and level names are copied from those pages on %s. "
        "If a Nederlander or ATG house is missing, it is because this run could not open an official capacity table for it."
    ) % (n, shubert, roundabout, V)
    extra = (
        "<p>%s</p>"
        "<p>Each theatre page covers the printed seating levels, the house total, sightline and step notes when the official access block prints them, wheelchair and aisle transfer figures when printed, and what we left out. "
        "No page invents a best seat for value or a best seat for view.</p>"
        "%s%s"
    ) % (
        intro,
        _related("Related guides", [
            ("/guides/how-to-choose-a-seat/", "How to choose a seat", "Chart levels first, then the words on the ticket."),
            ("/guides/accessible-seating/", "Accessible seating", "Buy the accessible inventory for that performance."),
            ("/guides/sections-to-skip/", "Sections to skip", "Limited view on the ticket is the fact."),
            ("/venues/", "All venues", "Stadiums, arenas, and these theatres."),
        ]),
        compare_box(
            "Open a house",
            "Start with a Shubert specs page or a Roundabout venue page, then compare a second theatre.",
            [
                ("/venues/majestic-theatre/", "Majestic Theatre"),
                ("/venues/shubert-theatre/", "Shubert Theatre"),
                ("/venues/stephen-sondheim-theatre/", "Stephen Sondheim Theatre"),
                ("/venues/winter-garden-theatre/", "Winter Garden Theatre"),
            ],
        ),
    )
    pairs = [
        ("Which Broadway theatres does Which Seating cover?",
         "This hub lists %d Broadway houses with official capacity tables we could open: %d Shubert specs pages and %d Roundabout pages. Open a theatre for the printed levels and access lines."
         % (n, shubert, roundabout)),
        ("How do I choose seats for Broadway?",
         "On a Broadway chart the Orchestra is closest to the stage. Mezzanine and Balcony sit higher. The official page does not rank seats for value. Read the access block for steps and elevators before you buy."),
        ("Why are some Broadway theatres missing?",
         "This guide only prints capacities from official theatre pages we could retrieve. Houses without an open capacity table are left out until a sourced page is available."),
    ]
    for q, a in pairs:
        _clean("broadway hub faq", q + a)
    _clean("broadway hub extra", extra)
    return {
        "h1": "Best seats at Broadway theatres",
        "intro": "Official capacity, seating levels, and access lines for %d Broadway theatres." % n,
        "extra": extra + "<ul class=\"cards\">" + "".join(cards) + "</ul>",
        "pairs": pairs,
        "verified": V,
        "mod": D,
        "title": "Broadway Theatre Seat Guides | Which Seating",
        "desc": "Which seats to pick at Broadway theatres. Capacities and levels come from official Shubert and Roundabout pages.",
        "skip_default_cards": True,
    }
