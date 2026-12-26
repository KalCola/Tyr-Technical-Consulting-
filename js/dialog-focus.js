// Dialog focus management: trap Tab inside open modals, Esc closes,
// focus returns to the element that opened the dialog.
(function () {
  var lastFocused = null;
  function focusables(modal) {
    return Array.prototype.slice.call(modal.querySelectorAll(
      'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
    )).filter(function (el) { return !el.disabled && el.offsetParent !== null; });
  }
  function isOpen(modal) { return modal && modal.style.display && modal.style.display !== 'none'; }
  ['intake-modal', 'stripe-checkout-modal'].forEach(function (id) {
    var modal = document.getElementById(id);
    if (!modal) return;
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-modal', 'true');
    new MutationObserver(function () {
      if (isOpen(modal)) {
        lastFocused = document.activeElement;
        var f = focusables(modal);
        if (f.length) f[0].focus();
      } else if (lastFocused && lastFocused.focus) {
        lastFocused.focus();
        lastFocused = null;
      }
    }).observe(modal, { attributes: true, attributeFilter: ['style'] });
    modal.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        modal.style.display = 'none';
        return;
      }
      if (e.key !== 'Tab') return;
      var f = focusables(modal);
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  });
})();
