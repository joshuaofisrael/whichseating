/* Cookie banner for Google Analytics 4 (Consent Mode v2, advanced).
   gtag.js loads from the <head> on every page. This file does not inject it.
   Accept and Decline store whichseating_ga_consent and update consent.
   A stored reject is applied in the head, before config. Ads storage stays denied. */
(function () {
  var KEY = "whichseating_ga_consent";

  window.dataLayer = window.dataLayer || [];
  if (typeof window.gtag !== "function") {
    window.gtag = function () { window.dataLayer.push(arguments); };
  }

  function update(choice) {
    if (choice === "no") {
      window.gtag("consent", "update", { analytics_storage: "denied", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" });
    } else if (choice === "yes") {
      window.gtag("consent", "update", { analytics_storage: "granted", ad_storage: "granted", ad_user_data: "granted", ad_personalization: "granted" });
    }
  }

  function showBanner() {
    if (document.getElementById("cookie-banner")) return;
    var b = document.createElement("div");
    b.id = "cookie-banner";
    b.setAttribute("role", "dialog");
    b.setAttribute("aria-label", "Cookie settings");
    b.innerHTML = '<p>Google Analytics loads on every visit. In the EEA, the UK, and Switzerland, analytics cookies are set only after Accept. Elsewhere, analytics is on unless you click Decline. The same choice also covers advertising cookies for Google AdSense. <a href="/privacy/#analytics">Privacy</a></p><p><button type="button" class="btn" data-consent="yes">Accept</button><button type="button" class="btn alt" data-consent="no">Decline</button></p>';
    b.addEventListener("click", function (e) {
      var v = e.target.getAttribute && e.target.getAttribute("data-consent");
      if (v !== "yes" && v !== "no") return;
      try { localStorage.setItem(KEY, v); } catch (err) {}
      if (b.parentNode) b.parentNode.removeChild(b);
      update(v);
    });
    document.body.appendChild(b);
  }

  function openSettings(e) {
    if (e) e.preventDefault();
    showBanner();
  }

  var link = document.getElementById("cookie-settings");
  if (link) link.addEventListener("click", openSettings);

  var choice = null;
  try { choice = localStorage.getItem(KEY); } catch (err) {}
  if (choice !== "yes" && choice !== "no") showBanner();
})();
