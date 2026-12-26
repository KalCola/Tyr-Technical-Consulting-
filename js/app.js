// File: js/app.js
/**
 * TYR Protocol — Application Bootstrap, Dual-Filter Bindings & OPSEC Vault
 */
(function () {
  'use strict';

  function isDebugMode() {
    try {
      return new URLSearchParams(window.location.search).get('debug') === '1';
    } catch (_) {
      return false;
    }
  }

  function syncDebugMode() {
    const debugEnabled = isDebugMode();
    document.documentElement.setAttribute('data-debug', debugEnabled ? '1' : '0');
    document.querySelectorAll('[data-debug-only="true"]').forEach((el) => {
      if (!el) return;
      el.hidden = !debugEnabled;
    });
  }

  function syncDeviceMode() {
    const userAgent = navigator.userAgent || '';
    const isMobileUserAgent = /Android|iPhone|iPad|iPod|Mobile|TyrProtocolAndroidAPK/i.test(userAgent);
    const isMobileViewport = window.matchMedia('(max-width: 859px)').matches;
    const device = isMobileUserAgent || isMobileViewport ? 'mobile' : 'desktop';

    document.documentElement.setAttribute('data-device', device);
    if (document.body) document.body.setAttribute('data-device', device);
  }

  syncDebugMode();
  syncDeviceMode();
  window.addEventListener('resize', syncDeviceMode, { passive: true });
  window.addEventListener('orientationchange', syncDeviceMode, { passive: true });

  if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
      navigator.serviceWorker.register("./sw.js",{updateViaCache:"none"}).catch((err) => {
        console.log('SW registration skipped:', err);
      });
    });
  }

  window.switchVaultTab = function (tabName) {
    const target = tabName === 'internal' ? 'internal' : 'buyer';
    document.querySelectorAll('.vault-tab-btn').forEach((btn) => {
      const isMatch = btn.getAttribute('data-vault-tab') === target;
      btn.classList.toggle('active', isMatch);
      btn.setAttribute('aria-selected', isMatch ? 'true' : 'false');
    });
    const buyerPanel = document.getElementById('vault-panel-buyer');
    const internalPanel = document.getElementById('vault-panel-internal');
    if (buyerPanel) {
      buyerPanel.hidden = target !== 'buyer';
      buyerPanel.classList.toggle('active', target === 'buyer');
    }
    if (internalPanel) {
      internalPanel.hidden = target !== 'internal';
      internalPanel.classList.toggle('active', target === 'internal');
    }
  };

  window.toggleLegalModal = function (show) {
    const modal = document.getElementById('legal-modal');
    if (!modal) return;
    if (show) {
      window.switchVaultTab('buyer');
      modal.style.display = 'flex';
    } else {
      modal.style.display = 'none';
    }
  };

  function bindHeaderAndToolbarActions() {
    syncDebugMode();

    const drawerToggle = document.getElementById('header-drawer-toggle');
    if (drawerToggle) {
      drawerToggle.addEventListener('click', () => {
        window.openCategoryDrawer?.(drawerToggle);
      });
    }

    const drawerClose = document.getElementById('drawer-close-btn');
    if (drawerClose) {
      drawerClose.addEventListener('click', () => {
        window.closeCategoryDrawer?.();
      });
    }

    const intakeBtn = document.getElementById('header-intake-btn');
    if (intakeBtn) {
      intakeBtn.addEventListener('click', () => {
        window.openClientIntakeModal?.();
      });
    }

    document.querySelectorAll('[data-tier]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const tier = btn.getAttribute('data-tier');
        window.toggleTierFilter?.(tier);
      });
    });

    document.querySelectorAll('[data-service-type]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const svcType = btn.getAttribute('data-service-type');
        window.setServiceTypeFilter?.(svcType);
      });
    });

    const drawerVcardBtn = document.getElementById('drawer-vcard-btn');
    if (drawerVcardBtn) {
      drawerVcardBtn.addEventListener('click', () => {
        window.TyrGrowth?.downloadVCard?.();
      });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', bindHeaderAndToolbarActions);
  } else {
    bindHeaderAndToolbarActions();
  }

  window.addEventListener('click', (e) => {
    const drawerModal = document.getElementById('category-drawer-modal');
    if (drawerModal && e.target === drawerModal) {
      window.closeCategoryDrawer?.();
      return;
    }

    const modalIds = [
      'order-modal',
      'legal-modal',
      'intake-modal',
      'stripe-checkout-modal'
    ];
    modalIds.forEach((id) => {
      const el = document.getElementById(id);
      if (el && e.target === el) {
        el.style.display = 'none';
      }
    });
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      window.closeOrderModal?.();
      window.toggleLegalModal?.(false);
      window.closeClientIntakeModal?.();
      window.closeCategoryDrawer?.();
      window.closeStripeCheckoutModal?.();
    }
  });
})();
