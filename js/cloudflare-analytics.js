/* cloudflare-analytics.js
   Cloudflare Web Analytics (cookieless). Loaded only after the same
   Accept choice that grants GA personal-data analytics / Clarity;
   declining or not choosing keeps the beacon off entirely. */
(function () {
  var loaded = false;
  function granted() {
    try { return window.localStorage.getItem("tyr_gtag_consent") === "granted"; }
    catch (e) { return false; }
  }
  function load() {
    if (loaded || !granted()) return;
    loaded = true;
    var s = document.createElement("script");
    s.type = "module";
    s.src = "https://static.cloudflareinsights.com/beacon.min.js";
    s.setAttribute("data-cf-beacon", '{"token": "2bcf1ec8dfcf40819e33a0a57264d012"}'); // ggignore
    document.head.appendChild(s);
  }
  load();
  document.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest("#cookie-consent-accept")) {
      setTimeout(load, 0);
    }
  });
})();
