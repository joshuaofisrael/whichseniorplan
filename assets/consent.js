(function () {
  var KEY = "wsp-consent";

  function hideBanner() {
    var el = document.getElementById("consent-banner");
    if (el) el.remove();
  }

  function showBanner() {
    if (document.getElementById("consent-banner")) return;
    var bar = document.createElement("div");
    bar.id = "consent-banner";
    bar.className = "consent";
    bar.setAttribute("role", "dialog");
    bar.setAttribute("aria-label", "Cookie settings");
    bar.innerHTML = '<div class="wrap"><p>Cloudflare Web Analytics is on for page counts and does not use cookies. Google Analytics loads on every visit. In the EEA, UK and Switzerland, analytics cookies are set only after Accept. Elsewhere, analytics is on unless you choose Reject. Advertising storage stays off.</p><button type="button" class="btn" id="consent-accept">Accept</button><button type="button" class="btn alt" id="consent-decline">Reject</button></div>';
    document.body.appendChild(bar);
    document.getElementById("consent-accept").addEventListener("click", function () { choose("granted"); });
    document.getElementById("consent-decline").addEventListener("click", function () { choose("denied"); });
  }

  function choose(value) {
    try { localStorage.setItem(KEY, value); } catch (err) {}
    hideBanner();
    if (!window.gtag) return;
    if (value === "granted") {
      window.gtag("consent", "update", { analytics_storage: "granted" });
    } else {
      window.gtag("consent", "update", { analytics_storage: "denied" });
    }
  }

  var saved = "";
  try { saved = localStorage.getItem(KEY) || ""; } catch (err) {}
  if (saved !== "granted" && saved !== "denied") showBanner();

  var opener = document.getElementById("cookie-settings");
  if (opener) {
    opener.addEventListener("click", function (event) {
      event.preventDefault();
      showBanner();
    });
  }
})();
