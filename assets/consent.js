/* Nonessential analytics and ads load only after Accept.
   Consent Mode v2 defaults stay denied. GPC is treated as Reject.
   Cloudflare Web Analytics and AdSense also wait for Accept. */
(function () {
  var KEY = "whichseating_ga_consent";
  var ID = window.WHICH_GA4_ID || "";
  var BEACON = window.WHICH_CF_BEACON || "";
  var ADSENSE = window.WHICH_ADSENSE_PUB || "";

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;

  gtag("consent", "default", {
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
    analytics_storage: "denied",
    functionality_storage: "denied",
    personalization_storage: "denied",
    security_storage: "granted",
    wait_for_update: 500
  });

  function cleanPageLocation() {
    try {
      return window.location.origin + window.location.pathname;
    } catch (err) {
      return undefined;
    }
  }

  function loadGtag() {
    if (!ID || window.__whichGaLoaded) return;
    window.__whichGaLoaded = true;
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(ID);
    document.head.appendChild(s);
    gtag("js", new Date());
    gtag("consent", "update", {
      ad_storage: ADSENSE ? "granted" : "denied",
      ad_user_data: ADSENSE ? "granted" : "denied",
      ad_personalization: "denied",
      analytics_storage: "granted"
    });
    gtag("config", ID, {
      anonymize_ip: true,
      send_page_view: true,
      page_location: cleanPageLocation()
    });
  }

  function loadBeacon() {
    if (!BEACON || window.__whichBeaconLoaded) return;
    window.__whichBeaconLoaded = true;
    var s = document.createElement("script");
    s.defer = true;
    s.src = "https://static.cloudflareinsights.com/beacon.min.js";
    s.setAttribute("data-cf-beacon", JSON.stringify({ token: BEACON }));
    document.head.appendChild(s);
  }

  function loadAdsense() {
    if (!ADSENSE || window.__whichAdsenseLoaded) return;
    window.__whichAdsenseLoaded = true;
    if (!document.querySelector('meta[name="google-adsense-account"]')) {
      var m = document.createElement("meta");
      m.name = "google-adsense-account";
      m.content = ADSENSE;
      document.head.appendChild(m);
    }
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + encodeURIComponent(ADSENSE);
    s.crossOrigin = "anonymous";
    document.head.appendChild(s);
  }

  function denyAll() {
    if (window.__whichGaLoaded) {
      gtag("consent", "update", {
        ad_storage: "denied",
        ad_user_data: "denied",
        ad_personalization: "denied",
        analytics_storage: "denied"
      });
    }
  }

  function accept() {
    loadGtag();
    loadBeacon();
    loadAdsense();
  }

  function reject() {
    denyAll();
  }

  function showBanner() {
    if (document.getElementById("cookie-banner")) return;
    var b = document.createElement("div");
    b.id = "cookie-banner";
    b.setAttribute("role", "dialog");
    b.setAttribute("aria-modal", "true");
    b.setAttribute("aria-label", "Cookie settings");
    b.innerHTML =
      '<p>Nonessential analytics and ads stay off until you choose. ' +
      '<a href="/privacy/#analytics">Privacy</a></p>' +
      '<p class="btnrow">' +
      '<button type="button" class="btn" data-consent="yes">Accept</button>' +
      '<button type="button" class="btn alt" data-consent="no">Reject</button>' +
      "</p>";
    b.addEventListener("click", function (e) {
      var v = e.target.getAttribute && e.target.getAttribute("data-consent");
      if (v !== "yes" && v !== "no") return;
      try { localStorage.setItem(KEY, v); } catch (err) {}
      if (b.parentNode) b.parentNode.removeChild(b);
      if (v === "yes") {
        accept();
        return;
      }
      reject();
      // Reload so previously accepted nonessential scripts are not left running.
      if (window.__whichGaLoaded || window.__whichBeaconLoaded || window.__whichAdsenseLoaded) {
        window.location.reload();
      }
    });
    document.body.appendChild(b);
  }

  function openSettings(e) {
    if (e) e.preventDefault();
    showBanner();
  }

  function gpcRejected() {
    try {
      return !!(navigator.globalPrivacyControl || navigator.globalPrivacyControl === true);
    } catch (err) {
      return false;
    }
  }

  var link = document.getElementById("cookie-settings");
  if (link) link.addEventListener("click", openSettings);

  var choice = null;
  try { choice = localStorage.getItem(KEY); } catch (err) {}

  if (gpcRejected()) {
    try { localStorage.setItem(KEY, "no"); } catch (err) {}
    choice = "no";
    reject();
  } else if (choice === "yes") {
    accept();
  } else if (choice === "no") {
    reject();
  } else {
    showBanner();
  }
})();
