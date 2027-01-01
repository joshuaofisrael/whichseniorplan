(function () {
  var KEY = "wsp-consent";
  var loader = document.getElementById("ga4-loader");
  var id = loader ? (loader.getAttribute("data-ga4-id") || "") : "";
  var src = loader ? (loader.getAttribute("data-gtag-src") || "") : "";

  function validId(value) {
    return /^G-[A-Za-z0-9]+$/.test(value);
  }

  function gpcDenied() {
    try {
      if (navigator.globalPrivacyControl === true) return true;
    } catch (err) {}
    return false;
  }

  function cleanLocation() {
    return window.location.origin + window.location.pathname;
  }

  function scrubUrlForAnalytics() {
    // Prevent GA4 from reading personal fields or query strings from the address bar.
    if (window.location.search || window.location.hash) {
      try {
        window.history.replaceState(window.history.state, "", window.location.pathname);
      } catch (err) {}
    }
  }

  function loadGa() {
    if (!validId(id) || !src || window.__wspGaLoaded) return;
    window.__wspGaLoaded = true;
    scrubUrlForAnalytics();
    var loc = cleanLocation();
    window.gtag("consent", "update", {
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied",
      analytics_storage: "granted"
    });
    var tag = document.createElement("script");
    tag.async = true;
    tag.src = src + "?id=" + encodeURIComponent(id);
    tag.onload = function () {
      window.gtag("js", new Date());
      window.gtag("config", id, {
        anonymize_ip: true,
        send_page_view: false,
        page_location: loc,
        page_path: window.location.pathname,
        page_title: document.title
      });
      window.gtag("event", "page_view", {
        page_location: loc,
        page_path: window.location.pathname,
        page_title: document.title
      });
    };
    document.head.appendChild(tag);
  }

  function denyAll() {
    if (window.gtag) {
      window.gtag("consent", "update", {
        ad_storage: "denied",
        ad_user_data: "denied",
        ad_personalization: "denied",
        analytics_storage: "denied"
      });
    }
  }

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
    bar.innerHTML = '<div class="wrap"><p>Cloudflare Web Analytics counts page views without cookies. Google Analytics 4 loads only if you Accept. Advertising storage stays off. Global Privacy Control is treated as Reject.</p><div class="btnrow consent-actions"><button type="button" class="btn" id="consent-accept">Accept</button><button type="button" class="btn" id="consent-reject">Reject</button></div></div>';
    document.body.appendChild(bar);
    document.getElementById("consent-accept").addEventListener("click", function () { choose("granted"); });
    document.getElementById("consent-reject").addEventListener("click", function () { choose("denied"); });
  }

  function choose(value) {
    try { localStorage.setItem(KEY, value); } catch (err) {}
    hideBanner();
    if (value === "granted") loadGa();
    else denyAll();
  }

  if (gpcDenied()) {
    try { localStorage.setItem(KEY, "denied"); } catch (err) {}
    denyAll();
  } else {
    var saved = "";
    try { saved = localStorage.getItem(KEY) || ""; } catch (err) {}
    if (saved === "granted") loadGa();
    else if (saved === "denied") denyAll();
    else showBanner();
  }

  var opener = document.getElementById("cookie-settings");
  if (opener) {
    opener.addEventListener("click", function (event) {
      event.preventDefault();
      showBanner();
    });
  }
})();
