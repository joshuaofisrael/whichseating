(function () {
  var form = document.getElementById("shade-form");
  var parkEl = document.getElementById("shade-park");
  var startEl = document.getElementById("shade-start");
  var dateEl = document.getElementById("shade-date");
  var card = document.getElementById("shade-card");
  var statusEl = document.getElementById("shade-status");
  if (!form || !parkEl || !startEl || !card) return;

  var PARKS = {
    "great-american-ball-park": {
      name: "Great American Ball Park",
      city: "Cincinnati",
      guide: "/venues/great-american-ball-park/",
      shade: [
        "The Reds sell Humana Shade Seats in sections 127 to 136, rows HH and higher, on the right-field side. The same note includes ADA seating in that band."
      ],
      other: [
        "MLB.com's 12 March 2026 ballpark guide places the Sun/Moon Deck in right field. That name is about the old Crosley Field feature, not a shade chart."
      ],
      caveats: [
        "The Humana page checked on 23 Dec 2026 does not split those seats by first-pitch time or by month.",
        "No other section or row at this park is named as shaded in the Reds pages used here. A club overhang or a sunny afternoon is not treated as a seat list."
      ],
      evidence: [
        { href: "https://www.mlb.com/reds/tickets/specials/humana-shade-seats", label: "Humana Shade Seats (Cincinnati Reds)" },
        { href: "https://www.mlb.com/news/featured/great-american-ball-park-guide-capacity-seating-chart-parking-and-more", label: "Great American Ball Park guide (MLB.com, 12 March 2026)" }
      ]
    },
    "petco-park": {
      name: "Petco Park",
      city: "San Diego",
      guide: "/venues/petco-park/",
      shade: [
        "The Padres Ballpark Shade Map linked from the A-Z guide colors the Lexus Home Plate Club dark gray, the map key for full shade.",
        "On the same map, the back of Field Level sections 101 to 110, 112, 114, 116, 118, 120, 122, and 124 is dark gray. The front of those sections is yellow, the key for full sun. The map does not print row numbers for that split.",
        "Toyota Terrace sections 206, 208, 210, 212, 214, 216, 218, 220, and 222 show a light-blue front (partial sun and partial shade) and a dark-gray back (full shade).",
        "The Cutwater Agave Club page says that club sits on the Terrace Level under the overhang, with shade from the Western Metal Supply Co. Building for most of the seats. The same page places the club seats in sections 222 and 224."
      ],
      other: [
        "Upper Level sections 300, 302, 304, 306, 308, 310, and 312 are light blue on the back of the section, which the map calls partial sun and partial shade. The front of 300 through 306 is yellow.",
        "Upper Level sections 316, 318, 320, 322, 324, 326, and 328 are light blue across the section.",
        "Field Level sections 111, 113, 115, 117, 119, 121, 123, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, and 137 are mixed on the map. Check the official chart for the band, not a guessed row.",
        "Toyota Terrace sections 202 and 204 are light blue. Sections 205, 207, 209, 211, 213, 215, 217, 219, 221, and 223 are mixed yellow, blue, and dark gray."
      ],
      caveats: [
        "The Padres map says it is a general guideline only. Sun and shade at each seat vary with the month and the time of day.",
        "The A-Z guide and the accessibility guide both say Petco Park has seats in full sun, full shade, and partial sun or partial shade, and they send readers to that map.",
        "The map checked on 23 Dec 2026 is one chart. It is not a separate drawing for a 1:10 p.m. start and a 6:40 p.m. start."
      ],
      evidence: [
        { href: "https://img.mlbstatic.com/mlb-images/image/upload/mlb/oxkw59qsks9fkrwud7b9.pdf", label: "Petco Park Ballpark Shade Map (Padres)" },
        { href: "https://www.mlb.com/padres/ballpark/information/guide", label: "Petco Park A-Z guide (San Diego Padres)" },
        { href: "https://www.mlb.com/padres/ballpark/accessibility-guide", label: "Petco Park accessibility guide (San Diego Padres)" },
        { href: "https://www.mlb.com/padres/tickets/premium/agave-club", label: "Cutwater Agave Club (San Diego Padres)" }
      ]
    },
    "truist-park": {
      name: "Truist Park",
      city: "Atlanta",
      guide: "/venues/truist-park/",
      shade: [],
      other: [
        "A 5 May 2016 MLB.com report on the park, then called SunTrust Park, said an awning would shade 60 percent of the seats. That sentence does not name sections or rows.",
        "The Braves sell the Lexus Level Sun Deck in sections 242 and 243 on the third-base side as a place to sit in the sun. That is a sun product, not a shade list.",
        "The Rooftop Patios page says every patio has access to shaded areas. Those patios sit on the Upper Level near section 312 and are group hospitality, not a public section chart."
      ],
      caveats: [
        "No Braves page checked on 23 Dec 2026 published a section-and-row shade chart, or a chart that changes with first pitch.",
        "This finder does not fill that gap with a guessed shade side, a canopy diagram, or third-party sun models."
      ],
      evidence: [
        { href: "https://www.mlb.com/news/braves-reveal-features-of-suntrust-park-c176418140", label: "SunTrust Park features (MLB.com, 5 May 2016)" },
        { href: "https://www.mlb.com/braves/tickets/season-tickets/sun-deck", label: "Lexus Level Sun Deck (Atlanta Braves)" },
        { href: "https://www.mlb.com/braves/tickets/hospitality/rooftop-patios", label: "Rooftop Patios (Atlanta Braves)" },
        { href: "https://www.mlb.com/braves/ballpark/information/guide", label: "Truist Park A-Z guide (Atlanta Braves)" }
      ]
    }
  };

  function startBucket(value) {
    if (!value) return "";
    var parts = value.split(":");
    var hour = parseInt(parts[0], 10);
    if (isNaN(hour)) return "";
    if (hour < 17) return "day";
    return "evening";
  }

  function formatStart(value) {
    if (!value) return "";
    var parts = value.split(":");
    var hour = parseInt(parts[0], 10);
    var minute = parts[1] || "00";
    if (isNaN(hour)) return value;
    var suffix = hour >= 12 ? "p.m." : "a.m.";
    var h12 = hour % 12;
    if (h12 === 0) h12 = 12;
    return h12 + ":" + minute + " " + suffix;
  }

  function monthNote(park, dateValue) {
    var monthBit = "The sources used here do not publish a month-by-month seat list for this park.";
    if (park === "petco-park") {
      monthBit = "The Padres shade map says sun and shade vary with the month and the time of day, and the map itself is one chart.";
    }
    if (!dateValue) return "No game date was entered. " + monthBit;
    var month = parseInt(dateValue.slice(5, 7), 10);
    var names = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    var label = names[month] || dateValue;
    return "Game date entered: " + dateValue + " (" + label + "). " + monthBit;
  }

  function listHtml(items) {
    if (!items || !items.length) return "<p>No shaded section or row is named in the sources checked for this park.</p>";
    return "<ul class=\"shade-list\">" + items.map(function (item) {
      return "<li>" + item + "</li>";
    }).join("") + "</ul>";
  }

  function evidenceHtml(items) {
    return "<ul class=\"shade-list\">" + items.map(function (item) {
      return "<li><a href=\"" + item.href + "\" rel=\"nofollow noopener\" target=\"_blank\">" + item.label + "</a></li>";
    }).join("") + "</ul>";
  }

  function shareUrl(park, start, dateValue) {
    var url = new URL(window.location.href);
    url.search = "";
    url.searchParams.set("park", park);
    url.searchParams.set("start", start);
    if (dateValue) url.searchParams.set("date", dateValue);
    return url.toString();
  }

  function render() {
    var park = parkEl.value;
    var start = startEl.value;
    var dateValue = dateEl ? dateEl.value : "";
    var data = PARKS[park];
    if (!data || !start) {
      card.hidden = true;
      if (statusEl) statusEl.textContent = "Pick a ballpark and a start time.";
      return;
    }
    var bucket = startBucket(start);
    var timeLine = bucket === "evening"
      ? "Start time " + formatStart(start) + " is treated as an evening game. These sources still do not publish a separate night shade chart, so the same documented notes are shown."
      : "Start time " + formatStart(start) + " is treated as a day game. These sources still do not publish a separate day shade chart, so the same documented notes are shown.";
    var html = "<h2>Game-day seating card</h2>";
    html += "<p class=\"shade-meta\"><span class=\"chip\">" + data.name + "</span><span class=\"chip\">" + data.city + "</span><span class=\"chip\">" + formatStart(start) + "</span></p>";
    html += "<p>" + timeLine + "</p>";
    html += "<p>" + monthNote(park, dateValue) + "</p>";
    html += "<h3>Documented shade</h3>" + listHtml(data.shade);
    html += "<h3>Other sourced notes</h3>" + listHtml(data.other);
    html += "<h3>Time and season caveats</h3>" + listHtml(data.caveats);
    html += "<h3>Evidence</h3>" + evidenceHtml(data.evidence);
    html += "<p>Seat guide: <a href=\"" + data.guide + "\">" + data.name + "</a>. Roof classes: <a href=\"/guides/shade-and-sun/\">Shade and sun</a>.</p>";
    html += "<p class=\"shade-actions\"><button class=\"btn\" type=\"button\" id=\"shade-copy\">Copy share link</button> <button class=\"btn alt\" type=\"button\" id=\"shade-print\">Print this card</button></p>";
    html += "<p class=\"note\">Share link: <a id=\"shade-share\" href=\"" + shareUrl(park, start, dateValue) + "\">" + shareUrl(park, start, dateValue) + "</a></p>";
    card.innerHTML = html;
    card.hidden = false;
    if (statusEl) statusEl.textContent = "Showing documented notes for " + data.name + ".";
    var next = shareUrl(park, start, dateValue);
    if (window.history && window.history.replaceState) {
      window.history.replaceState({}, "", next);
    }
    var copyBtn = document.getElementById("shade-copy");
    var printBtn = document.getElementById("shade-print");
    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        var link = shareUrl(park, start, dateValue);
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(link).then(function () {
            if (statusEl) statusEl.textContent = "Share link copied.";
          }).catch(function () {
            if (statusEl) statusEl.textContent = "Copy failed. Use the share link under the card.";
          });
        } else if (statusEl) {
          statusEl.textContent = "Copy is not available in this browser. Use the share link under the card.";
        }
      });
    }
    if (printBtn) {
      printBtn.addEventListener("click", function () { window.print(); });
    }
  }

  function applyQuery() {
    var params = new URLSearchParams(window.location.search);
    var park = params.get("park");
    var start = params.get("start");
    var dateValue = params.get("date");
    if (park && PARKS[park]) parkEl.value = park;
    if (start) startEl.value = start;
    if (dateEl && dateValue) dateEl.value = dateValue;
    if (parkEl.value && startEl.value) render();
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    render();
  });
  parkEl.addEventListener("change", function () {
    if (startEl.value) render();
  });
  startEl.addEventListener("change", function () {
    if (parkEl.value) render();
  });
  if (dateEl) {
    dateEl.addEventListener("change", function () {
      if (parkEl.value && startEl.value) render();
    });
  }
  applyQuery();
})();
