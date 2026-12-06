# Sourced seating notes read on 6 Dec 2026.
# Each fact below was on the linked official page that day.
# This module does not invent section lists, prices, or rankings.
# New prose has no hyphens and no dashes. Official names that need a hyphen
# are avoided in these sentences. The page title still uses the venue name.

import re
import config

V = config.VERIFIED_06
D = config.RUN_06
LIST = config.VERIFIED
HERO = "/assets/images/empty-stadium-dusk.png"
ALT = "Empty stadium seating bowl at dusk with lights on along the aisles"

CRYPTO_AZ = "https://www.cryptoarena.com/a-z-guide"
CRYPTO_VITAL = "https://www.cryptoarena.com/arena-info/vital-stats"
MICH_MAP = "https://mgoblue.com/sports/2026/4/14/michigan-stadium-2026-football-preferred-seat-contribution-map"
DODGER = "https://www.mlb.com/dodgers/news/featured/dodger-stadium-guide-capacity-seating-chart-parking-and-more"
CHASE = "https://www.mlb.com/news/featured/chase-field-guide-capacity-seating-chart-parking-and-more"
DAIKIN = "https://www.mlb.com/news/featured/daikin-park-guide-capacity-seating-chart-parking-and-more"
GLOBE = "https://www.mlb.com/news/featured/globe-life-field-guide-capacity-seating-chart-parking-and-more"
GLOBE_NET = "https://www.mlb.com/rangers/ballpark/seat-map"
LOAN = "https://www.mlb.com/news/featured/loandepot-park-guide-capacity-seating-chart-parking-and-more"
AMFAM = "https://www.mlb.com/news/featured/american-family-field-guide-capacity-seating-chart-parking-and-more"
MARINERS = "https://www.mlb.com/news/featured/t-mobile-park-guide-capacity-seating-chart-parking-and-more"
TROP = "https://www.mlb.com/news/featured/tropicana-field-guide-capacity-seating-chart-parking-and-more"
LAMBEAU = "https://www.packers.com/lambeau-field/seating-chart"
FENWAY = "/venues/fenway-park/"

CHECKED = {
    "crypto-com-arena": D,
    "michigan-stadium": D,
    "dodger-stadium": D,
    "chase-field": D,
    "daikin-park": D,
    "globe-life-field": D,
    "loandepot-park": D,
    "american-family-field": D,
    "t-mobile-park": D,
    "tropicana-field": D,
    "lambeau-field": D,
}


def a(href, label):
    return '<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (href, label)


def i(href, label):
    return '<a href="%s">%s</a>' % (href, label)


def _prose(name, text):
    if "\u2013" in text or "\u2014" in text or "%" in text:
        raise SystemExit("bad character in " + name)
    plain = re.sub(r"<[^>]+>", " ", text)
    plain = plain.replace("AI-generated", "")
    if "-" in plain or "\u2013" in plain or "\u2014" in plain:
        idx = plain.find("-")
        if idx < 0:
            idx = 0
        raise SystemExit("hyphen in %s: [%s]" % (name, plain[max(0, idx - 70):idx + 70]))


def _photo(hero_photo):
    return hero_photo(ALT) + '<p class="note">This photo is not the seating chart.</p>'


def _left(extra):
    items = extra + [
        "A numbered ranking of every section, unless a sentence above gives one.",
        "A shade map by section, unless a sentence above states one.",
        "Accessible section numbers. Use the venue accessibility office.",
        "Prices and fees. They change by event.",
    ]
    return (
        "<h2>What we left out</h2>\n<div class=\"leftout\"><ul>\n"
        + "".join("<li>%s</li>\n" % item for item in items)
        + "</ul></div>"
    )


def _pack(html, end, quick, pairs, sources, leftout, desc, photo):
    if len(desc) > 155:
        raise SystemExit("desc %d %s" % (len(desc), desc))
    return {
        "html": html, "end": end, "quick": quick, "pairs": pairs, "sources": sources,
        "leftout": leftout, "desc": desc, "photo": photo, "image": HERO,
        "verified": V, "mod": D, "checked_in_html": True,
    }


def _src(title, url, publisher):
    return {"title": title, "url": url, "publisher": publisher, "role": "official"}


def venues(next_reads, compare_box, hero_photo):
    out = {
        "crypto-com-arena": _crypto(next_reads, compare_box, hero_photo),
        "michigan-stadium": _michigan(next_reads, compare_box, hero_photo),
        "dodger-stadium": _dodger(next_reads, compare_box, hero_photo),
        "chase-field": _chase(next_reads, compare_box, hero_photo),
        "daikin-park": _daikin(next_reads, compare_box, hero_photo),
        "globe-life-field": _globe(next_reads, compare_box, hero_photo),
        "loandepot-park": _loan(next_reads, compare_box, hero_photo),
        "american-family-field": _amfam(next_reads, compare_box, hero_photo),
        "t-mobile-park": _mariners(next_reads, compare_box, hero_photo),
        "tropicana-field": _trop(next_reads, compare_box, hero_photo),
        "lambeau-field": _lambeau(next_reads, compare_box, hero_photo),
    }
    for slug, block in out.items():
        for key in ("html", "end", "quick", "leftout", "desc", "photo"):
            _prose(slug + " " + key, block[key])
        for q, ans in block["pairs"]:
            _prose(slug + " faq", q + " " + ans)
        if block["mod"] != CHECKED[slug]:
            raise SystemExit("mod drift " + slug)
    if set(out) != set(CHECKED):
        raise SystemExit("slug drift 20261206")
    return out


def _crypto(nr, cb, hero):
    end = nr([
        ("/venues/lambeau-field/", "Lambeau Field", "A baby needs a separate ticket. This arena does not, for most events."),
        ("/guides/sections-to-skip/", "Sections to skip", "Netting behind the goals is a screen, not an obstructed label."),
        ("/guides/club-seats/", "What club seats include", "The Yaamava Club is for suite and premier tickets only."),
        ("/guides/arena-concert-seating/", "Arena concerts", "A floor ticket here can mean standing room."),
    ], heading="More to read")
    compare = cb(
        "Check another building",
        "Same city, different stack. " + i("/venues/lambeau-field/", "Lambeau Field") + " sells a ticket to every person because the bleachers are tight. This arena lets a small child sit on a lap.",
        [("/venues/lambeau-field/", "Lambeau Field"),
         ("/guides/arena-concert-seating/", "Arena concerts"),
         ("/guides/sections-to-skip/", "Sections to skip")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read the arena " + a(CRYPTO_AZ, "A to Z guide")
        + " and the " + a(CRYPTO_VITAL, "vital stats page")
        + " on " + V + ". Both are Crypto.com Arena pages. The table below still uses the public list retrieved " + LIST
        + ". The two arena pages do not agree with each other, or with the hockey figure on that list.</p>"
        "<h2>Three capacities, not one</h2>"
        "<p>Vital stats prints 18,997 for the Lakers, 18,145 for the Kings, 12,862 for the Sparks, and 19,395 for concerts. The A to Z guide prints basketball at 19,079, hockey at 18,118, and concerts near 20,000 depending on the setup. The list figure in the table is 18,997 for basketball, which matches vital stats and not the A to Z guide. The list figure for hockey is 18,230, which matches neither arena page. Keep the table as the list. Do not treat a concert number and a game number as the same fact.</p>"
        "<p>Vital stats also counts 162 private suites, including 4 terrace suites on the main concourse and 4 tunnel suites on the event level, plus 2,515 premier seats. It says two thirds of the seating is in the lower level, and that the building has five concourses, two public and three private. The Yaamava Club sits on premium level A and is limited to suite tickets and premier seat holders.</p>"
        "<h2>Six levels, and a floor with no chairs</h2>"
        "<p>The A to Z guide lists six levels. The event level is for floor and general admission tickets. The main concourse, at street level, is for 100 and 200 level tickets. Suite levels A, B, and C sit above that. The upper concourse is for 300 level tickets. Suite guests can use any entrance, and the guide points them to the VIP entrances because those are the way to the suite seats.</p>"
        "<p>The general admission area on the floor is standing room only. The guide says there are no seats. The ticket reads GA FLR. Those guests enter at the Kobe Bryant entrance. Some shows use a different setup, so the event page wins over this paragraph.</p>"
        "<h2>What the net and the lap rule actually say</h2>"
        "<p>During hockey, protective netting hangs above the glass behind both goals. The guide says it limits pucks leaving the ice, and it also says pucks can still reach the seats. It does not call those seats obstructed. See " + i("/guides/sections-to-skip/", "sections to skip") + ".</p>"
        "<p>For sporting events and most concerts, a child age 2 or younger does not need a ticket, must sit on an adult lap, and may not take a seat. Age 3 and older needs a ticket and must use that seat. Some shows, especially shows for children, use a different age rule. " + i("/venues/lambeau-field/", "Lambeau Field") + " is the opposite case: the Packers page requires a ticket for every person, including a baby, because the bleacher rows are tight.</p>"
        "<p>The same A to Z guide asks guests to wait until the ball or puck is no longer in play before they walk down to their seats, so other people keep a clear view. That is a house rule, not a ranking of sections.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Do not trust one capacity.</strong> Vital stats says 18,997 for the Lakers and 18,145 for the Kings. The A to Z guide says 19,079 and 18,118. The list in the table matches only the Lakers figure.</li>"
        "<li><strong>Floor.</strong> GA FLR is standing room. The guide says there are no seats. Some shows change that.</li>"
        "<li><strong>Stack.</strong> Event level, main concourse for the 100 and 200 levels, three suite levels, then the 300 level on the upper concourse.</li>"
        "<li><strong>Lap children.</strong> Age 2 and under can sit on a lap for most sports and concerts. Age 3 needs a seat. Lambeau does not work that way.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats here?",
         "The arena does not name one winning section. Vital stats says two thirds of the seats are in the lower level. The A to Z guide puts 100 and 200 level tickets on the main concourse and 300 level tickets on the upper concourse. A floor ticket marked GA FLR is standing room with no seats."),
        ("Why are there three capacity numbers?",
         "Vital stats, read 6 Dec 2026, says 18,997 for the Lakers, 18,145 for the Kings, and 19,395 for concerts. The A to Z guide says 19,079 for basketball, 18,118 for hockey, and near 20,000 for concerts. The list in the table says 18,997 and 18,230. The table keeps the list."),
        ("Does the hockey net block the view?",
         "The A to Z guide says netting hangs above the glass behind both goals and that pucks can still reach the seats. It does not call those seats obstructed."),
        ("Can a small child sit on a lap?",
         "For sporting events and most concerts, age 2 and younger does not need a ticket and must sit on a lap. Age 3 and older needs a ticket. Some shows differ. Lambeau Field requires a ticket for a baby."),
        ("Who plays here?",
         "Home teams on the source list: Los Angeles Lakers and Los Angeles Kings. League: NBA, NHL."),
    ]
    sources = [
        _src("A to Z guide", CRYPTO_AZ, "Crypto.com Arena"),
        _src("Vital stats", CRYPTO_VITAL, "Crypto.com Arena"),
    ]
    desc = "Arena seating from the A to Z guide and vital stats: floor tickets, six levels, and three capacities."
    return _pack(html, end, quick, pairs, sources, _left([
        "A single capacity. The arena prints different figures for basketball, hockey, and concerts.",
    ]), desc, _photo(hero))


def _michigan(nr, cb, hero):
    end = nr([
        ("/venues/ohio-stadium/", "Ohio Stadium", "Still a list record. No official row map on this site yet."),
        ("/venues/beaver-stadium/", "Beaver Stadium", "Same template family until a school page is quoted."),
        ("/leagues/college-football/", "College football", "The hub for the other stadiums in this set."),
        ("/guides/how-to-choose-a-seat/", "How to choose a seat", "Read the row band before you read a price."),
    ], heading="More to read")
    compare = cb(
        "Check another stadium",
        i("/venues/ohio-stadium/", "Ohio Stadium") + " and " + i("/venues/beaver-stadium/", "Beaver Stadium")
        + " still share the generic football paragraph. This page is the one with a 2026 row map.",
        [("/venues/ohio-stadium/", "Ohio Stadium"),
         ("/venues/beaver-stadium/", "Beaver Stadium"),
         ("/leagues/college-football/", "College football venues")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read the " + a(MICH_MAP, "Michigan Stadium 2026 preferred seat map")
        + " (University of Michigan Athletics) on " + V
        + ". The table below still uses the public list retrieved " + LIST
        + ". That list does not state a roof, so this page still makes no sun claim.</p>"
        "<h2>Three row bands, not a best section</h2>"
        "<p>The map organizes the bowl into three bands. Lower is rows A through 30. Middle is rows 31 through 60. Upper is row 61 and above. The map puts the opponent sideline at the top of the field and the Michigan sideline at the bottom. That is how the school draws the picture. It is not a ranking.</p>"
        "<p>The same map names the horizontal zones Victors, Valiant, Maize, Blue, and End Zone, and it shows suites on the east and west sides. It also prices club zones and Westside chair zones. This page does not copy the amounts. A price is not a view. Contribution figures change, and the map is the place that prints them.</p>"
        "<p>The map says student seating is in a designated section. The text read on " + V
        + " does not print those section numbers, so none are repeated here. " + i("/venues/ohio-stadium/", "Ohio Stadium")
        + " and " + i("/venues/beaver-stadium/", "Beaver Stadium")
        + " do not have a row map on this site yet. Do not copy these bands onto those buildings.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Rows.</strong> Lower is A through 30. Middle is 31 through 60. Upper starts at row 61. That is the 2026 athletics map.</li>"
        "<li><strong>Zones.</strong> Victors, Valiant, Maize, Blue, and End Zone. Suites sit on the east and west sides.</li>"
        "<li><strong>Prices.</strong> The map prints contribution amounts, including club and Westside chair zones. This page does not copy them.</li>"
        "<li><strong>Students.</strong> The map says they have a designated section. It does not print the section numbers in the text we read.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at Michigan Stadium?",
         "The 2026 preferred seat map does not name one winning section. It splits rows into lower (A through 30), middle (31 through 60), and upper (61 and above), and it names Victors, Valiant, Maize, Blue, and End Zone."),
        ("Does the map say which side is Michigan?",
         "Yes. The opponent sideline is at the top of the map and the Michigan sideline is at the bottom."),
        ("Are the prices on this page?",
         "No. The map prints contribution amounts for club zones and chair zones. This page does not copy them."),
        ("Where do students sit?",
         "The map says student seating is in a designated section. The text checked on 6 Dec 2026 does not print the section numbers."),
        ("Who plays at Michigan Stadium?",
         "Home team on the source list: Michigan. League: College football."),
    ]
    sources = [_src("Michigan Stadium 2026 preferred seat map", MICH_MAP, "University of Michigan Athletics")]
    desc = "Michigan Stadium rows on the 2026 athletics map: lower through row 30, middle through 60, upper from row 61."
    return _pack(html, end, quick, pairs, sources, _left([
        "Student section numbers. The map text we read does not print them.",
        "A roof type. The college list has no roof column.",
    ]), desc, _photo(hero))


def _dodger(nr, cb, hero):
    end = nr([
        (FENWAY, "Fenway Park", "The guide calls this the third oldest park, behind Fenway and Wrigley."),
        ("/venues/wrigley-field/", "Wrigley Field", "The other park older than this one, with its own section key."),
        ("/guides/best-view-of-the-field/", "See the whole field", "Home plate versus the upper deck, in the club's own words."),
        ("/guides/shade-and-sun/", "Shade and sun", "This park is open air. The guide does not name a shaded section."),
    ], heading="More to read")
    compare = cb(
        "Check an older park",
        "The Dodgers guide calls this the third oldest active ballpark, behind " + i(FENWAY, "Fenway Park")
        + " and " + i("/venues/wrigley-field/", "Wrigley Field") + ". Those two pages quote section facts. This guide does not rank a section.",
        [(FENWAY, "Fenway Park"),
         ("/venues/wrigley-field/", "Wrigley Field"),
         ("/guides/best-view-of-the-field/", "Where to sit to see the whole field")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read Sonja Chen's " + a(DODGER, "Dodger Stadium guide")
        + " (MLB.com), dated 4 March 2026, on " + V
        + ". The table below still uses the public list retrieved " + LIST
        + ". Capacity 56,000 and the 395 feet to center field match that list. The guide does not name a best section.</p>"
        "<h2>What the guide is willing to measure</h2>"
        "<p>The guide prints the distances in feet: 330 down the left field line, 385 in left center, 395 in center, 385 in right center, and 330 down the right field line. It calls Dodger Stadium the third oldest active ballpark in Major League Baseball, behind Fenway Park, opened in 1912, and Wrigley Field, opened in 1914. It also says the park looks out over the Los Angeles skyline. None of that is a seat rank.</p>"
        "<p>The only section numbers on the guide are for exhibits on the field level, not for a recommended view. Section 50 holds game used bats. Section 51 holds bobbleheads. If you came for a sightline, the guide does not pick one. Use the chart method above, then the current Dodgers page, and do not treat Section 50 as a best seat.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>No ranked section.</strong> The 4 March 2026 Dodgers guide measures the field and names two exhibit sections. It does not pick a best seat.</li>"
        "<li><strong>Distances.</strong> 330 to the lines, 385 in the alleys, 395 to center. Center matches the table.</li>"
        "<li><strong>Age.</strong> The guide calls it the third oldest active ballpark, behind Fenway and Wrigley.</li>"
        "<li><strong>Sections 50 and 51.</strong> Bats and bobbleheads on the field level. Not a view ranking.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at Dodger Stadium?",
         "Sonja Chen's Dodgers guide, dated 4 March 2026, does not name a best section. It prints field distances and says the park is the third oldest active ballpark, behind Fenway Park and Wrigley Field."),
        ("What are sections 50 and 51?",
         "The guide puts game used bats in Section 50 and bobbleheads in Section 51, both on the field level. Those are exhibits, not a ranked view."),
        ("Do the distances match the table?",
         "Center field is 395 feet in the guide and in the list retrieved 16 Nov 2026. The guide also prints 330 down each line and 385 in each alley. Capacity 56,000 matches the list."),
        ("Does the guide name a shaded section?",
         "No. The park is open on the list. The guide does not publish a shade map."),
        ("Who plays at Dodger Stadium?",
         "Home team on the source list: Los Angeles Dodgers. League: MLB."),
    ]
    sources = [_src("Dodger Stadium guide", DODGER, "MLB.com")]
    desc = "Dodger Stadium from the Dodgers guide of 4 March 2026: dimensions, two field level exhibits, and no ranked section."
    return _pack(html, end, quick, pairs, sources, _left([
        "A best section. The Dodgers guide does not print one.",
    ]), desc, _photo(hero))


def _chase(nr, cb, hero):
    end = nr([
        ("/venues/globe-life-field/", "Globe Life Field", "That roof is usually closed and held in the low 70s."),
        ("/venues/t-mobile-park/", "Mariners ballpark", "That retractable roof is only a rain cover."),
        ("/guides/shade-and-sun/", "Shade and sun", "A roof that can open is not the same as a shaded section."),
        ("/guides/mlb-ballparks-with-a-retractable-roof/", "MLB roofs", "Which parks can close, and which cannot."),
    ], heading="More to read")
    compare = cb(
        "Check another roof",
        i("/venues/globe-life-field/", "Globe Life Field") + " usually plays with the roof closed. "
        + i("/venues/t-mobile-park/", "The Mariners ballpark") + " uses its roof as a rain cover and says it still feels outside.",
        [("/venues/globe-life-field/", "Globe Life Field"),
         ("/venues/t-mobile-park/", "Mariners ballpark"),
         ("/guides/shade-and-sun/", "Shade and sun")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read Steve Gilbert's " + a(CHASE, "Chase Field guide")
        + " (MLB.com), dated 15 March 2026, on " + V
        + ". The table below still uses the public list retrieved " + LIST
        + ". Center field is 407 feet in both. Capacity is not the same number.</p>"
        "<h2>The roof, then the pool</h2>"
        "<p>The guide says the roof was built so the park would not be only a dome. It reaches 255 feet at the highest point and 185 feet at the lowest. It opens from the middle, and the two pieces can move together or on their own. The guide says the original grass needed less sunlight, and that the club later switched to B1K turf made by Shaw Sports Turf. The list already classes the surface as artificial turf. The guide capacity is 48,263. The list capacity in the table is 48,330. This page does not average them.</p>"
        "<p>The pool is sold as a suite, one game at a time, and the guide says it includes a hot tub and sits 415 feet from home plate. The first home run to land in it on a fly was hit by Mark Grace on 12 May 1998. The guide places the pool in two phrases. The opening line says beyond the wall in left center field. A later line says just beyond the right center field fence. This page does not resolve that. Read the guide before you treat either phrase as the only location.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Roof.</strong> Opens from the middle. 255 feet at the top, 185 at the low point. The pieces can move separately.</li>"
        "<li><strong>Pool.</strong> A suite sold by the game, with a hot tub, 415 feet from home plate. The guide names two locations. Both are quoted below.</li>"
        "<li><strong>Capacity.</strong> The guide says 48,263. The list in the table says 48,330. Center field is 407 feet in both.</li>"
        "<li><strong>Surface.</strong> The guide says the club switched to Shaw Sports Turf B1K. The list says artificial turf.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at Chase Field?",
         "Steve Gilbert's guide, dated 15 March 2026, does not rank a section. It describes a roof that opens from the middle and a pool sold as a suite for one game at a time."),
        ("Where is the pool?",
         "The guide says the pool is 415 feet from home plate and includes a hot tub. The opening line places it beyond the wall in left center field. A later line places it just beyond the right center field fence. This page does not pick one."),
        ("Why are there two capacities?",
         "The guide prints 48,263. The list retrieved 16 Nov 2026 prints 48,330. The table keeps the list. Center field is 407 feet on both."),
        ("Does a closed roof mean a dome seat?",
         "The guide says the roof was built so the park would not be only a dome. It can open from the middle. The page does not name a shaded section."),
        ("Who plays at Chase Field?",
         "Home team on the source list: Arizona Diamondbacks. League: MLB."),
    ]
    sources = [_src("Chase Field guide", CHASE, "MLB.com")]
    desc = "Chase Field from the Diamondbacks guide: a roof that splits, a pool sold by the game, and two written pool locations."
    return _pack(html, end, quick, pairs, sources, _left([
        "One pool location. The guide uses two phrases, and this page quotes both.",
    ]), desc, _photo(hero))


def _daikin(nr, cb, hero):
    end = nr([
        (FENWAY, "Fenway Park", "The Red Sox guide prints 310 feet down the left field line."),
        ("/guides/best-view-of-the-field/", "See the whole field", "A short porch is not the same as a home plate seat."),
        ("/venues/chase-field/", "Chase Field", "Another retractable roof, with a pool instead of a left field porch."),
        ("/guides/shade-and-sun/", "Shade and sun", "The glass roof still shows the skyline when it is closed."),
    ], heading="More to read")
    compare = cb(
        "Check the left field line",
        "The Astros guide calls 315 feet the shortest line in baseball. The Red Sox page cited on " + i(FENWAY, "Fenway Park")
        + " prints 310 feet. This page does not pick a winner.",
        [(FENWAY, "Fenway Park"),
         ("/venues/chase-field/", "Chase Field"),
         ("/guides/best-view-of-the-field/", "Where to sit to see the whole field")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read Brian McTaggart's " + a(DAIKIN, "Daikin Park guide")
        + " (MLB.com), dated 17 March 2026, on " + V
        + ". The table below still uses the public list retrieved " + LIST
        + ". The guide and the list do not print the same capacity or the same center field distance.</p>"
        "<h2>Crawford Boxes, and a roof you can see through</h2>"
        "<p>The guide says the park opened as Enron Field in 2000 and was Minute Maid Park from 2002 through 2024. It says the field is grass, which matches the table, and that the retractable roof is a wall of 50,000 square feet of glass that still shows the Houston skyline when the roof is closed. Closed does not mean a dark dome.</p>"
        "<p>The seating note is the Crawford Boxes, named for the street behind them. The guide says those seats are 19 feet above the playing surface, on a left field line it measures at 315 feet. It calls that the shortest line in baseball. The Red Sox A to Z guide, cited on the " + i(FENWAY, "Fenway page")
        + ", prints 310 feet down the left field line. This page does not decide which measurement wins. The height, 19 feet, is the seating fact the Astros guide adds.</p>"
        "<p>The guide prints capacity 41,592, left field 315, center 399, and right field 326. The list in the table says capacity 41,168 and center field 409 feet. Keep the table. The guide is the source for the Boxes and the glass.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Crawford Boxes.</strong> The Astros guide says the seats are 19 feet above the field, on a 315 foot left field line.</li>"
        "<li><strong>Do not treat 315 as settled.</strong> The guide calls it the shortest line in baseball. The Fenway page cites 310 feet from the Red Sox.</li>"
        "<li><strong>Roof.</strong> A glass wall. The skyline stays visible when the roof is closed.</li>"
        "<li><strong>Numbers.</strong> Guide capacity 41,592 and center field 399. The table keeps the list, 41,168 and 409 feet.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at Daikin Park?",
         "Brian McTaggart's guide, dated 17 March 2026, does not rank the whole bowl. It points to the Crawford Boxes, 19 feet above the field on the left field line."),
        ("Is 315 feet the shortest line in baseball?",
         "The Astros guide says yes. The Red Sox A to Z guide, cited on the Fenway page, prints 310 feet down the left field line. This page does not pick a winner."),
        ("What is the roof like when it is closed?",
         "The guide calls it a wall of 50,000 square feet of glass that still shows the Houston skyline when closed."),
        ("Which capacity should I use?",
         "The guide prints 41,592 and 399 feet to center. The list retrieved 16 Nov 2026 prints 41,168 and 409 feet. The table keeps the list."),
        ("Who plays at Daikin Park?",
         "Home team on the source list: Houston Astros. League: MLB."),
    ]
    sources = [_src("Daikin Park guide", DAIKIN, "MLB.com")]
    desc = "Daikin Park from the Astros guide: Crawford Boxes 19 feet up, a glass roof, and figures that differ from the list."
    return _pack(html, end, quick, pairs, sources, _left([
        "A verdict on the shortest line in baseball. Two official pages disagree, and both are linked.",
    ]), desc, _photo(hero))


def _globe(nr, cb, hero):
    end = nr([
        ("/venues/chase-field/", "Chase Field", "A roof that opens from the middle, plus a pool sold as a suite."),
        ("/guides/sections-to-skip/", "Sections to skip", "Netting here is a screen. The Rangers do not call it obstructed."),
        ("/guides/shade-and-sun/", "Shade and sun", "A closed roof held in the low 70s is a different question from a sunny seat."),
        ("/guides/mlb-ballparks-with-a-retractable-roof/", "MLB roofs", "Parks that can close, and parks that cannot."),
    ], heading="More to read")
    compare = cb(
        "Check another closed roof",
        i("/venues/chase-field/", "Chase Field") + " describes how the roof opens. This park's guide says the club usually plays with the roof closed.",
        [("/venues/chase-field/", "Chase Field"),
         ("/venues/tropicana-field/", "Tropicana Field"),
         ("/guides/shade-and-sun/", "Shade and sun")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read Kennedi Landry's " + a(GLOBE, "Globe Life Field guide")
        + " (MLB.com), dated 20 May 2025, and the Rangers " + a(GLOBE_NET, "seat map page")
        + ", on " + V + ". The seat map page does not show its own article date. The table below still uses the public list retrieved " + LIST
        + ". The guide capacity is 40,300 approximate, which matches the list figure.</p>"
        "<h2>A roof that is usually shut</h2>"
        "<p>The guide says the Rangers typically play with the roof closed, that the building stays between 72 and 74 degrees all season, and that the roof can still open for heat or rain. Opening or closing takes about 12 to 15 minutes. A closed roof is the normal game, not a rare exception. The guide does not name a sunny section for the days the roof is open.</p>"
        "<h2>Netting in sections 1 through 26</h2>"
        "<p>The seat map page says there is some amount of netting or screening in front of sections 1 through 26. Height and coverage vary by section. Fans in those sections are still exposed to bats, bat fragments, and batted or thrown balls. The page does not call the seats obstructed, limited, or partial view. Treat the net as a safety screen. If the ticket adds an obstructed label, that is a separate fact. See " + i("/guides/sections-to-skip/", "sections to skip") + ".</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Roof.</strong> Usually closed, held between 72 and 74 degrees. It can open. The move takes about 12 to 15 minutes.</li>"
        "<li><strong>Net.</strong> Sections 1 through 26 have some netting or screening. Coverage varies. Fans there are still exposed to bats and balls.</li>"
        "<li><strong>Not an obstructed label.</strong> The seat map page does not use that word.</li>"
        "<li><strong>Capacity.</strong> The guide says about 40,300, which matches the list in the table.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at Globe Life Field?",
         "Kennedi Landry's guide, dated 20 May 2025, does not rank a section. It says the Rangers usually play with the roof closed, between 72 and 74 degrees."),
        ("Which sections have netting?",
         "The Rangers seat map page says sections 1 through 26 have some netting or screening, that the height varies, and that fans there are still exposed to bats and balls. It does not call the seats obstructed."),
        ("How long does the roof take?",
         "The guide says about 12 to 15 minutes to open or close, and that the roof can open for heat or rain even though games are usually played closed."),
        ("Does the capacity match the list?",
         "The guide says about 40,300. The list retrieved 16 Nov 2026 says 40,300. The table keeps the list."),
        ("Who plays at Globe Life Field?",
         "Home team on the source list: Texas Rangers. League: MLB."),
    ]
    sources = [
        _src("Globe Life Field guide", GLOBE, "MLB.com"),
        _src("Globe Life Field seat map", GLOBE_NET, "Texas Rangers"),
    ]
    desc = "Globe Life Field usually plays under a closed roof, and sections 1 through 26 have netting that still leaves fans exposed."
    return _pack(html, end, quick, pairs, sources, _left([
        "A sunny section for days when the roof is open. The guide does not name one.",
    ]), desc, _photo(hero))


def _loan(nr, cb, hero):
    end = nr([
        ("/venues/sutter-health-park/", "Sutter Health Park", "The list capacity there is far smaller than this park."),
        ("/venues/chase-field/", "Chase Field", "Another retractable roof, with a pool instead of a glass wall."),
        ("/guides/shade-and-sun/", "Shade and sun", "An open roof here shades the West Plaza, not a named seat."),
        ("/guides/mlb-ballparks-with-a-retractable-roof/", "MLB roofs", "The guide calls this one of seven retractable roofs."),
    ], heading="More to read")
    compare = cb(
        "Check the smallest label",
        "The Marlins guide calls this capacity the smallest in MLB. The list retrieved " + LIST + " prints 13,416 at "
        + i("/venues/sutter-health-park/", "Sutter Health Park") + ". This page does not treat the label as settled.",
        [("/venues/sutter-health-park/", "Sutter Health Park"),
         ("/venues/globe-life-field/", "Globe Life Field"),
         ("/guides/shade-and-sun/", "Shade and sun")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read Christina De Nicola's " + a(LOAN, "Marlins ballpark guide")
        + " (MLB.com), dated 31 March 2026, on " + V
        + ". The table below still uses the public list retrieved " + LIST
        + ". The guide and the list do not print the same capacity or the same center field distance.</p>"
        "<h2>Glass in left field, shade on the plaza</h2>"
        "<p>The guide says the retractable roof takes 13 to 15 minutes to go from fully closed to open, and that an open roof shades the West Plaza. That is a plaza, not a named seating section. It also describes an Open East End Zone tribute that looks through sliding glass panels in left field at the downtown Miami skyline, and it calls that view unobstructed. That word is about the skyline view, not an obstructed seat label.</p>"
        "<p>The guide says that since 2020 the surface has been Shaw Sports B1K artificial turf rather than natural grass, which matches the artificial turf class in the table. It says the Marlins Legends Hall of Fame opened in 2025 in the museum on the Legends Level, the fifth floor, behind home plate. It calls the park one of seven MLB stadiums with a retractable roof. Those are the guide's words.</p>"
        "<p>The guide prints capacity 37,442 approximate and calls it the smallest in MLB. It also prints 345 feet to left, 400 to center, and 335 to right. The list in the table says 36,742, and center field 407 feet. The same list prints 13,416 at Sutter Health Park, so this page does not repeat the smallest label as a settled fact. The table keeps the list.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Roof.</strong> 13 to 15 minutes from closed to open. An open roof shades the West Plaza, not a named seat.</li>"
        "<li><strong>Left field.</strong> Sliding glass, and a skyline view the guide calls unobstructed. That is not an obstructed seat list.</li>"
        "<li><strong>Behind home plate.</strong> The Legends Level is the fifth floor, with a hall of fame that opened in 2025.</li>"
        "<li><strong>Capacity.</strong> The guide says about 37,442 and calls it the smallest in MLB. The table keeps 36,742. Sutter Health Park is listed at 13,416.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at LoanDepot Park?",
         "Christina De Nicola's guide, dated 31 March 2026, does not rank sections. It describes a retractable roof, glass panels in left field, and a Legends Level behind home plate."),
        ("Does an open roof shade the seats?",
         "The guide says an open roof provides shade over the West Plaza. It does not name a shaded seating section."),
        ("Is this the smallest MLB park?",
         "The guide calls its approximate capacity of 37,442 the smallest in MLB. The list retrieved 16 Nov 2026 prints 36,742 here and 13,416 at Sutter Health Park. The table keeps the list."),
        ("What is the surface?",
         "The guide says Shaw Sports B1K artificial turf since 2020. The list says artificial turf."),
        ("Who plays at LoanDepot Park?",
         "Home team on the source list: Miami Marlins. League: MLB."),
    ]
    sources = [_src("Marlins ballpark guide", LOAN, "MLB.com")]
    desc = "LoanDepot Park from the Marlins guide: roof time, a left field glass view, and a capacity that differs from the list."
    return _pack(html, end, quick, pairs, sources, _left([
        "The smallest park label. A smaller listed capacity exists at Sutter Health Park.",
    ]), desc, _photo(hero))


def _amfam(nr, cb, hero):
    end = nr([
        ("/guides/club-seats/", "What club seats include", "Club level here is one of four tiers, not a promise of service."),
        ("/venues/chase-field/", "Chase Field", "Another retractable roof, described as a split roof rather than a fan."),
        ("/guides/shade-and-sun/", "Shade and sun", "A fan shaped roof is not a shade map."),
        ("/guides/mlb-ballparks-with-a-retractable-roof/", "MLB roofs", "This park is in the retractable group."),
    ], heading="More to read")
    compare = cb(
        "Check another tier name",
        "Four named levels is the whole seating map the Brewers guide prints. " + i("/venues/chase-field/", "Chase Field")
        + " spends its words on the roof and the pool instead.",
        [("/venues/chase-field/", "Chase Field"),
         ("/guides/club-seats/", "What club seats include"),
         ("/guides/shade-and-sun/", "Shade and sun")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read Adam McCalvy's " + a(AMFAM, "Brewers ballpark guide")
        + " (MLB.com), dated 20 May 2025, on " + V
        + ". The table below still uses the public list retrieved " + LIST
        + ". Capacity 41,900 matches the list. The guide's center field figure is 400 feet, which also matches the table.</p>"
        "<h2>Four tiers, and a statue in the last row</h2>"
        "<p>The guide says the bowl has four seating levels: field level, loge level, club level, and terrace level. It does not rank a section inside any tier, and it does not say what the club level includes beyond the name. Do not assume in seat service from the word club. See " + i("/guides/club-seats/", "what club seats include") + ".</p>"
        "<p>The roof is described as a fan shaped convertible roof, which matches the retractable class on the list and adds the shape. The guide also says Bob Uecker is the only person with two statues on the site, and that the second statue sits in the last row of the upper deck. That marks a real row. It is not a recommendation to sit there.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Four tiers.</strong> Field, loge, club, and terrace. The guide does not rank a section inside them.</li>"
        "<li><strong>Club.</strong> A level name only. The guide does not list in seat service.</li>"
        "<li><strong>Roof.</strong> The guide calls it a fan shaped convertible roof. The list says retractable.</li>"
        "<li><strong>Last row.</strong> A Uecker statue sits in the last row of the upper deck. That is a landmark, not a best seat.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at American Family Field?",
         "Adam McCalvy's guide, dated 20 May 2025, does not rank a section. It names four levels: field, loge, club, and terrace."),
        ("What does club level include?",
         "The guide uses club level as one of the four tiers. It does not say that those seats include in seat service or a lounge."),
        ("Where is the upper deck landmark?",
         "The guide says a statue of Bob Uecker sits in the last row of the upper deck. It does not call that row the best view."),
        ("Do the figures match the list?",
         "Capacity 41,900 and center field 400 feet match the list retrieved 16 Nov 2026."),
        ("Who plays at American Family Field?",
         "Home team on the source list: Milwaukee Brewers. League: MLB."),
    ]
    sources = [_src("Brewers ballpark guide", AMFAM, "MLB.com")]
    desc = "American Family Field has four seating tiers and a fan shaped roof. The Brewers guide does not rank a section."
    return _pack(html, end, quick, pairs, sources, _left([
        "In seat service at the club level. The guide does not promise it.",
    ]), desc, _photo(hero))


def _mariners(nr, cb, hero):
    end = nr([
        ("/venues/globe-life-field/", "Globe Life Field", "Usually closed, and held between 72 and 74 degrees."),
        ("/venues/chase-field/", "Chase Field", "A roof that opens from the middle."),
        ("/guides/shade-and-sun/", "Shade and sun", "A rain cover is not a shaded section list."),
        ("/guides/mlb-ballparks-with-a-retractable-roof/", "MLB roofs", "This roof is in the retractable group for a different reason."),
    ], heading="More to read")
    compare = cb(
        "Check a roof that changes the room",
        i("/venues/globe-life-field/", "Globe Life Field") + " is held in the low 70s with the roof closed. This guide says a closed roof still feels like outside.",
        [("/venues/globe-life-field/", "Globe Life Field"),
         ("/venues/chase-field/", "Chase Field"),
         ("/guides/shade-and-sun/", "Shade and sun")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read Daniel Kramer's " + a(MARINERS, "Mariners ballpark guide")
        + " (MLB.com), dated 4 March 2026, on " + V
        + ". The table below still uses the public list retrieved " + LIST
        + ". The guide and the list do not print the same capacity or the same center field distance. The guide does not name a best section.</p>"
        "<h2>A roof that only keeps the rain off</h2>"
        "<p>The guide says that unlike other retractable roofs, the only purpose here is to protect against precipitation. Even on cold nights, it says, the roof changes the temperature by only a few degrees, and it still feels outside. That is a sun and weather fact. It is not a list of shaded sections. " + i("/venues/globe-life-field/", "Globe Life Field")
        + " is the contrast: that guide says the roof is usually closed and the room stays between 72 and 74 degrees.</p>"
        "<p>The guide prints capacity 47,943, left field 331, center field 409, and right field 327. The list in the table says capacity 47,929 and center field 401 feet. Keep the table. Use the guide for the roof, not as a replacement capacity.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Roof.</strong> The guide says it only keeps precipitation off, and that a closed roof still feels outside.</li>"
        "<li><strong>Not a shade map.</strong> No section is named as sunny or shaded.</li>"
        "<li><strong>Contrast.</strong> Globe Life Field is usually closed and held in the low 70s. This roof is not that.</li>"
        "<li><strong>Numbers.</strong> Guide capacity 47,943 and center field 409. The table keeps 47,929 and 401 feet.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at the Mariners ballpark?",
         "Daniel Kramer's guide, dated 4 March 2026, does not rank a section. It says the retractable roof only protects against precipitation and that the building still feels outside when the roof is closed."),
        ("Does a closed roof make this an indoor seat?",
         "No. The guide says the roof changes the temperature by only a few degrees and that it still feels outside."),
        ("Which capacity is in the table?",
         "The list retrieved 16 Nov 2026, which says 47,929 and 401 feet to center. The guide says 47,943 and 409 feet to center. The table keeps the list."),
        ("Is there a shaded section?",
         "The guide does not name one. The roof note is about rain and temperature, not a section map."),
        ("Who plays at the Mariners ballpark?",
         "Home team on the source list: Seattle Mariners. League: MLB."),
    ]
    sources = [_src("Mariners ballpark guide", MARINERS, "MLB.com")]
    desc = "The Mariners roof is only a rain cover. A closed roof still feels outside, and the guide capacity differs from the list."
    return _pack(html, end, quick, pairs, sources, _left([
        "A shaded section. The guide does not name one.",
    ]), desc, _photo(hero))


def _trop(nr, cb, hero):
    end = nr([
        ("/guides/sections-to-skip/", "Sections to skip", "The upper deck note is a closure, not an obstructed row."),
        ("/venues/globe-life-field/", "Globe Life Field", "A roof that can open. This one does not."),
        ("/guides/shade-and-sun/", "Shade and sun", "A fixed roof means sun is not the way to pick a seat."),
        ("/guides/mlb-ballparks-with-a-retractable-roof/", "MLB roofs", "This park is the fixed roof, not the retractable group."),
    ], heading="More to read")
    compare = cb(
        "Check a roof that moves",
        i("/venues/globe-life-field/", "Globe Life Field") + " can open. This guide describes a fixed roof and an upper deck that is still closed.",
        [("/venues/globe-life-field/", "Globe Life Field"),
         ("/guides/sections-to-skip/", "Sections to skip"),
         ("/guides/shade-and-sun/", "Shade and sun")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read Adam Berry's " + a(TROP, "Tropicana Field guide")
        + " (MLB.com), dated 9 April 2026, on " + V
        + ". The table below still uses the public list retrieved " + LIST
        + ". Center field is 404 feet in both. Capacity is 25,000 on the list and 25,025 on the guide.</p>"
        "<h2>The upper deck is still closed</h2>"
        "<p>The guide prints capacity 25,025 since 2019, with the upper deck closed. That agrees with the older list note on this page: treat the upper deck as closed. The guide also says most of the roof panels were ripped off in Hurricanes Helene and Milton, that the Rays played the 2025 season at George M. Steinbrenner Field in Tampa, and that repairs were completed ahead of the 2026 season. The capacity line on that same page still includes the closed upper deck. Repairs to the roof are not the same fact as reopening the upper deck.</p>"
        "<h2>Catwalks and four marked seats</h2>"
        "<p>The guide calls the fixed white roof the largest cable supported domed roof in the world. It is tilted at a 6.5 degree angle, from 225 feet above second base down to 85 feet at the center field wall. Four catwalk rings sit above the field. A fair ball that hits the lower two, C and D, is a home run. A fair ball that hits one of the top two, A and B, is in play. A fair ball that stays on A or B is a ground rule double. A foul ball that hits a catwalk is a dead ball.</p>"
        "<p>The guide describes two golden seats, one white seat, and one seat with a plaque. The golden seat in Section 148 marks the first Devil Rays home run, hit by Wade Boggs. The golden seat in Section 144 marks his 3,000th hit, also a home run. The white seat marks Dan Johnson's two out home run in Game 162 of the 2011 season. The plaque seat, just above the right field walkway, stays empty in remembrance of prisoners of war and those missing in action. These are markers, not a best seat list.</p>"
        "<p>The guide says that after the 2013 season the club added a 360 degree walk around the lower bowl. It also says that before the 2026 season the DEX Imaging Home Plate Club added a lounge and a candy room. That is a premium change, not a ranking of the lower bowl.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Upper deck.</strong> The 9 April 2026 guide still says the capacity is 25,025 with the upper deck closed, even after the roof repairs.</li>"
        "<li><strong>Catwalks.</strong> C and D turn a fair ball into a home run. A and B leave it in play, or a ground rule double if it stays there.</li>"
        "<li><strong>Marked seats.</strong> Section 148 and Section 144 are golden seats for Boggs home runs. They are markers, not a ranking.</li>"
        "<li><strong>Roof.</strong> Fixed, tilted, and called the largest cable supported dome in the guide. Sun is not the seating question.</li>"
        "</ul>"
    )
    pairs = [
        ("Is the Tropicana Field upper deck open?",
         "Adam Berry's guide, dated 9 April 2026, still prints capacity 25,025 since 2019 with the upper deck closed. Roof repairs before the 2026 season are a separate sentence on that page."),
        ("What do the catwalks do to a batted ball?",
         "A fair ball off catwalk C or D is a home run. A fair ball off A or B is in play, and a ground rule double if it stays there. A foul ball off a catwalk is a dead ball."),
        ("What are sections 144 and 148?",
         "The guide says Section 148 marks the first Devil Rays home run, by Wade Boggs, and Section 144 marks his 3,000th hit. They are marked seats, not a recommended section."),
        ("Which capacity is in the table?",
         "The list retrieved 16 Nov 2026 says 25,000. The guide says 25,025. Center field is 404 feet in both. The table keeps the list."),
        ("Who plays at Tropicana Field?",
         "Home team on the source list: Tampa Bay Rays. League: MLB."),
    ]
    sources = [_src("Tropicana Field guide", TROP, "MLB.com")]
    desc = "Tropicana Field: the upper deck stays closed, catwalks change fair balls, and the roof was repaired before 2026."
    return _pack(html, end, quick, pairs, sources, _left([
        "A reopened upper deck. The 2026 guide still says it is closed.",
    ]), desc, _photo(hero))


def _lambeau(nr, cb, hero):
    end = nr([
        ("/venues/crypto-com-arena/", "Crypto.com Arena", "Age 2 and under can sit on a lap for most events. Not here."),
        ("/guides/how-to-choose-a-seat/", "How to choose a seat", "A tight bleacher row changes who can share a seat."),
        ("/guides/sections-to-skip/", "Sections to skip", "This page has no obstructed list. The chart page did not print one."),
        ("/leagues/nfl/", "NFL venues", "The other stadium pages, including the list records."),
    ], heading="More to read")
    compare = cb(
        "Check a lap rule that is the opposite",
        i("/venues/crypto-com-arena/", "Crypto.com Arena") + " lets a child age 2 or younger sit on a lap for most sports and concerts. The Packers page does not.",
        [("/venues/crypto-com-arena/", "Crypto.com Arena"),
         ("/guides/how-to-choose-a-seat/", "How to choose a seat"),
         ("/leagues/nfl/", "NFL venues")],
    )
    html = (
        "<h2>How this venue was checked</h2>"
        "<p>The Which Seating editorial team read the Packers " + a(LAMBEAU, "Lambeau Field seating chart page")
        + " on " + V + ". The page links a chart file and an interactive map. This check used the written policy on that page, not a guess at which painted section is best. The table below still uses the public list retrieved " + LIST + ".</p>"
        "<h2>Why a baby needs a ticket</h2>"
        "<p>The page says every person needs a ticket to enter on a game day, and it names babies in that rule. The reason is the seating itself. The page says the bowl uses bleachers and tighter rows of the kind common in 1957, when the stadium was built, and that a small child on a lap would make the row impassable. That is a seating fact. It is not a ranked section.</p>"
        "<p>" + i("/venues/crypto-com-arena/", "Crypto.com Arena")
        + " prints the other rule: for sporting events and most concerts, age 2 and younger does not need a ticket and must sit on a lap. Do not carry the Lambeau rule into an arena, or the arena rule into this bowl.</p>"
        "<p>The Packers page does not publish a numbered list of obstructed sections or a best seat. If the ticket says limited view, obstructed view, or partial view, skip it. The chart file is there for the current layout. This page will not invent section ranks from a picture.</p>"
        + compare
    )
    quick = (
        "<ul>"
        "<li><strong>Every person needs a ticket.</strong> The Packers page includes babies, because a lap child would block a tight bleacher row.</li>"
        "<li><strong>Why.</strong> Bleachers and tighter rows of the 1957 kind, in the page's own words.</li>"
        "<li><strong>Not an arena rule.</strong> Crypto.com Arena lets age 2 and under sit on a lap for most events.</li>"
        "<li><strong>No best section.</strong> The written page does not rank one. This check did not invent ranks from the chart image.</li>"
        "</ul>"
    )
    pairs = [
        ("What are the best seats at Lambeau Field?",
         "The Packers seating chart page, read 6 Dec 2026, does not name a best section. It does say the bleachers are tight, which is why every person needs a ticket."),
        ("Does a baby need a ticket?",
         "Yes. The page says every person needs a ticket, including babies, because a child on a lap would make the row impassable."),
        ("Why is the row tight?",
         "The page says the seating uses bleachers and tighter configurations common in 1957, when the stadium was built."),
        ("Is that the same as an arena lap rule?",
         "No. Crypto.com Arena says age 2 and younger can sit on a lap for sporting events and most concerts. Lambeau does not."),
        ("Who plays at Lambeau Field?",
         "Home team on the source list: Green Bay Packers. League: NFL."),
    ]
    sources = [_src("Lambeau Field seating chart", LAMBEAU, "Green Bay Packers")]
    desc = "Lambeau Field uses 1957 bleacher spacing, so every person, including a baby, needs a ticket of their own."
    return _pack(html, end, quick, pairs, sources, _left([
        "A best section. The written Packers page does not print one, and this check did not read ranks off the chart image.",
    ]), desc, _photo(hero))
