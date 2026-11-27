// File: js/app.js
/**
 * TYR Protocol — Application Bootstrap, Debug Gate & Accessible Modal Listeners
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

  // Touch support is common on laptops and monitors, so it must not by itself
  // force a desktop browser into the mobile, single-card layout.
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
      navigator.serviceWorker.register('./sw.js').catch((err) => {
        console.log('SW registration skipped:', err);
      });
    });
  }

  window.toggleLegalModal = function (show) {
    const modal = document.getElementById('legal-modal');
    if (!modal) return;
    modal.style.display = show ? 'flex' : 'none';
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

    const sourceBadge = document.getElementById('catalog-source-badge');
    if (sourceBadge) {
      sourceBadge.addEventListener('click', () => {
        if (!isDebugMode()) return;
        window.openCatalogSyncModal?.();
      });
    }

    const personalBtn = document.getElementById('mode-btn-personal');
    if (personalBtn) {
      personalBtn.addEventListener('click', () => {
        window.setStorefrontMode?.('personal');
      });
    }

    const businessBtn = document.getElementById('mode-btn-business');
    if (businessBtn) {
      businessBtn.addEventListener('click', () => {
        window.setStorefrontMode?.('business');
      });
    }

    const compactBtn = document.getElementById('compact-mode-toggle');
    if (compactBtn) {
      compactBtn.addEventListener('click', () => {
        window.toggleCompactMode?.();
      });
    }

    const drawerVcardBtn = document.getElementById('drawer-vcard-btn');
    if (drawerVcardBtn) {
      drawerVcardBtn.addEventListener('click', () => {
        window.TyrGrowth?.downloadVCard?.();
      });
    }

    const drawerOpsecBtn = document.getElementById('drawer-opsec-btn');
    if (drawerOpsecBtn) {
      drawerOpsecBtn.addEventListener('click', () => {
        window.closeCategoryDrawer?.();
        window.toggleLegalModal?.(true);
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
      'catalog-sync-modal',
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
      window.closeCatalogSyncModal?.();
      window.closeCategoryDrawer?.();
      window.closeStripeCheckoutModal?.();
    }
  });
})();
