/* analytics.js
   Consent Mode v2 wiring, GA4 (G-15V05RL7XF), Google Ads (AW-18518856067),
   UTM attribution, outbound conversion tracking, and navigation performance logging. */

(function () {
  var KEY = "tyr_gtag_consent";
  var banner = document.getElementById("cookie-consent-banner");
  var SEND_TO = "AW-18518856067/dUg4CNiWnKAdEIOjvf5E";
  var UTM_KEY = "tyr_utm_attribution";
  var UTM_PARAMS = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term", "gclid"];

  function safeGtag() {
    if (typeof window.gtag === "function") {
      window.gtag.apply(window, arguments);
    }
  }

  function captureUtm() {
    try {
      var params = new URLSearchParams(window.location.search || "");
      var data = {};
      var found = false;
      for (var i = 0; i < UTM_PARAMS.length; i++) {
        var k = UTM_PARAMS[i];
        var val = params.get(k);
        if (val) { data[k] = val; found = true; }
      }
      if (found) window.sessionStorage.setItem(UTM_KEY, JSON.stringify(data));
    } catch (e) {}
  }

  function getUtm() {
    try {
      var raw = window.sessionStorage.getItem(UTM_KEY);
      return raw ? JSON.parse(raw) : {};
    } catch (e) { return {}; }
  }
  captureUtm();

  function read() {
    try {
      return window.localStorage.getItem(KEY);
    } catch (e) {
      return null;
    }
  }

  function save(v) {
    try {
      window.localStorage.setItem(KEY, v);
    } catch (e) {}
  }

  function choose(v) {
    var choice = v === "granted" ? "granted" : "denied";
    window._tyr_gtag_consent = choice === "granted";
    save(choice);
    safeGtag("consent", "update", {
      ad_storage: choice,
      analytics_storage: "granted",
      ad_user_data: choice,
      ad_personalization: choice
    });
    var isGranted = choice === "granted";
    safeGtag("set", { allow_google_signals: isGranted, allow_ad_personalization_signals: isGranted, restricted_data_processing: !isGranted });
     safeGtag("event", "consent_choice", { consent_state: choice });
    if (banner) banner.hidden = true;
  }

  function openBanner() {
    if (!banner) return;
    banner.hidden = false;
    var b = document.getElementById("cookie-consent-decline");
    if (b) b.focus();
  }

  window._tyr_grantConsent = function () { choose("granted"); };
  window._tyr_denyConsent = function () { choose("denied"); };
  window._tyr_openConsentBanner = openBanner;
  window.setCookieConsent = choose;
  window.openCookieConsentBanner = openBanner;
window.trackIntakeEvent = function (eventName, params) {
     try {
var utm = getUtm();
var payload = Object.assign({
campaign_source: utm.utm_source || "(direct)",
campaign_medium: utm.utm_medium || "(none)",
campaign_name: utm.utm_campaign || "(none)"
}, params || {});
safeGtag("event", eventName, payload);
} catch (e) {}
};
   
  window.gtag_report_conversion = function (url) {
    var done = false;
    function go() {
      if (!done) {
        done = true;
        if (url) window.location.href = url;
      }
    }
    try {
      var utm = getUtm();
      var convParams = {
        send_to: SEND_TO,
        value: 1.0,
        currency: "USD",
        event_callback: go
      };
      if (utm.utm_source) convParams.campaign_source = utm.utm_source;
      if (utm.utm_medium) convParams.campaign_medium = utm.utm_medium;
      if (utm.utm_campaign) convParams.campaign_name = utm.utm_campaign;
      safeGtag("event", "conversion", convParams);
    } catch (err) {
      go();
    }
    setTimeout(go, 350);
    return false;
  };

  if (read() === null && banner) banner.hidden = false;

  document.addEventListener("click", function (e) {
    var open = e.target.closest('[data-action="consent-open"]');
    if (open) {
      openBanner();
      return;
    }

    var convLink = e.target.closest("[data-conversion]");
    if (convLink) {
      var href = convLink.getAttribute("href");
      if (href) {
        e.preventDefault();
        window.gtag_report_conversion(href);
        return;
      }
    }

    var anchor = e.target.closest("a[href]");
    if (!anchor) return;
    var targetHref = anchor.getAttribute("href") || "";
    var utm = getUtm();
    var isStripeCheckout = false;
    try {
      var parsedHref = new URL(targetHref, window.location.href);
      isStripeCheckout = parsedHref.hostname === "buy.stripe.com" || parsedHref.hostname === "donate.stripe.com";
    } catch (urlErr) {
      isStripeCheckout = false;
    }
    if (isStripeCheckout) {
      safeGtag("event", "begin_checkout", {
        checkout_url: targetHref.split("?")[0],
        campaign_source: utm.utm_source || "(direct)",
        campaign_medium: utm.utm_medium || "(none)",
        campaign_name: utm.utm_campaign || "(none)"
      });
    } else if (targetHref.indexOf("tel:") === 0 || targetHref.indexOf("mailto:") === 0 || targetHref.indexOf("sms:") === 0) {
      safeGtag("event", "contact_click", {
        contact_method: targetHref.indexOf("tel:") === 0 ? "phone" : targetHref.indexOf("sms:") === 0 ? "sms" : "email",
        campaign_source: utm.utm_source || "(direct)"
      });
    }
  });

  window.addEventListener("load", function () {
    setTimeout(function () {
      try {
        if (!window.performance || !performance.getEntriesByType) return;
        var nav = performance.getEntriesByType("navigation")[0];
        if (!nav) return;
        safeGtag("event", "site_performance", {
          ttfb_ms: Math.round(nav.responseStart - nav.requestStart),
          dom_interactive_ms: Math.round(nav.domInteractive),
          dom_complete_ms: Math.round(nav.domComplete),
          load_ms: Math.round(nav.loadEventEnd || nav.domComplete),
          transfer_bytes: Math.round(nav.transferSize || 0)
        });
      } catch (e) {}
    }, 0);
  });
})();

/* Microsoft Clarity zvty86o3l2: ConsentV2 denied
   (no consent cookies, anonymized) until the same
   Accept choice that grants GA personal-data
   analytics; granted only after Accept. */
(function(){
 function granted(){try{return localStorage.
  getItem('tyr_gtag_consent')==='granted';}
  catch(e){return false;}}
 window.clarity=window.clarity||function(){
  (window.clarity.q=window.clarity.q||[]).
  push(arguments);};
 function consent(){var g=granted();
  window.clarity('consentv2',{
   ad_Storage:g?'granted':'denied',
   analytics_Storage:g?'granted':'denied'});}
 consent();
 var s=document.createElement('script');
 s.async=1;
 s.src='https://www.clarity.ms/tag/zvty86o3l2';
 document.head.appendChild(s);
 document.addEventListener('click',function(e){
  if(e.target.closest&&e.target.closest(
   '#cookie-consent-accept,#cookie-consent-decline'))
   setTimeout(consent,0);});
})();
