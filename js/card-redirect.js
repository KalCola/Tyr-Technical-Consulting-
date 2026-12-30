// The 3D business card lives on its own standalone page at /card.
// Homepage page-0 (the old embedded card render) now routes there instead.
(function () {
  try {
    var params = new URLSearchParams(window.location.search);
    if (params.get('page') === '0') {
      window.location.replace('/card');
      return;
    }
  } catch (_) {}

  function wrapNavigate() {
    if (typeof window.navigateToPage !== 'function' || window.navigateToPage.__cardRedirectWrapped) {
      return false;
    }
    var original = window.navigateToPage;
    var wrapped = function (pageNum) {
      if (pageNum === 0) {
        window.location.href = '/card';
        return;
      }
      return original.apply(this, arguments);
    };
    wrapped.__cardRedirectWrapped = true;
    window.navigateToPage = wrapped;
    return true;
  }

  if (!wrapNavigate()) {
    var tries = 0;
    var timer = window.setInterval(function () {
      tries += 1;
      if (wrapNavigate() || tries >= 50) {
        window.clearInterval(timer);
      }
    }, 100);
  }
})();
