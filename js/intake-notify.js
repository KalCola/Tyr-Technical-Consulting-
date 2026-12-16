// TYR intake notification backend (FormSubmit AJAX).
// Replaces the mailto-only dispatch: submissions POST directly and email
// tyr@tyrprotocol.pro with clover97@muse.ai cc'd, so Caleb and Clover
// are both notified without the visitor needing a mail app.
// Falls back to the original mailto link if the POST fails.
(function () {
  var ENDPOINT = 'https://formsubmit.co/ajax/tyr@tyrprotocol.pro';

  function val(id) {
    var el = document.getElementById(id);
    return el ? (el.value || '').trim() : '';
  }

  function gather(prefix) {
    return {
      name: val(prefix + '-name'),
      business: val(prefix + '-business'),
      email: val(prefix + '-email'),
      phone: val(prefix + '-phone'),
      service: val(prefix + '-service'),
      timeline: val(prefix + '-timeline'),
      description: val(prefix + '-desc')
    };
  }

  function saveLocal(order) {
    try {
      var orders = JSON.parse(localStorage.getItem('tyr_work_orders') || '[]');
      orders.unshift(order);
      localStorage.setItem('tyr_work_orders', JSON.stringify(orders.slice(0, 50)));
    } catch (e) { /* local save is best-effort */ }
  }

  function mailtoFallback(d, id) {
    var body = [
      'Work Order ID: ' + id,
      'Client Name: ' + d.name,
      'Business Name: ' + d.business,
      'Email: ' + d.email,
      'Phone: ' + d.phone,
      'Service SKU: ' + d.service,
      'Timeline: ' + d.timeline,
      'Description: ' + d.description
    ].join('\n');
    window.location.href = 'mailto:tyr@tyrprotocol.pro?cc=clover97@muse.ai'
      + '&subject=' + encodeURIComponent('Work Order ' + id + ' — ' + d.service + ' (' + d.name + ')')
      + '&body=' + encodeURIComponent(body);
  }

  function submit(prefix) {
    var d = gather(prefix);
    if (!d.service) { alert('Please choose a service — or pick "I\'m not sure what I need".'); return; }
    if (!d.name || !d.email) {
      alert('Please fill out Client Full Name and Email first.');
      return;
    }
    var id = 'WO-' + Date.now().toString(36).toUpperCase();
    saveLocal({
      id: id, clientName: d.name, businessName: d.business, email: d.email,
      phone: d.phone, serviceSku: d.service, timeline: d.timeline,
      description: d.description, status: 'Submitted', createdAt: new Date().toISOString()
    });
    if (window.closeClientIntakeModal) window.closeClientIntakeModal();
    window.trackIntakeEvent && window.trackIntakeEvent('intake_attempt', {
      work_order_id: id, service_sku: d.service, timeline: d.timeline,
      dispatch_channel: 'formsubmit_ajax'
    });

    fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify({
        _subject: 'TYR Work Order ' + id + ' — ' + d.service + ' (' + d.name + ')',
        _cc: 'clover97@muse.ai',
        _template: 'table',
        _captcha: 'false',
        'Work Order ID': id,
        'Client Name': d.name,
        'Business Name': d.business,
        'Email': d.email,
        'Phone': d.phone,
        'Service SKU': d.service,
        'Timeline': d.timeline,
        'Description': d.description,
        'Submitted From': window.location.href
      })
    }).then(function (res) {
      if (!res.ok) throw new Error('HTTP ' + res.status);
      return res.json();
    }).then(function (data) {
      if (data && data.success === 'false') throw new Error(data.message || 'not activated');
      window.trackIntakeEvent && window.trackIntakeEvent('generate_lead', {
        work_order_id: id, service_sku: d.service, timeline: d.timeline,
        dispatch_channel: 'formsubmit_ajax'
      });
      alert('Work Order ' + id + ' received! TYR has been notified by email and will reply to ' + d.email + ' within one business day.');
      if (window.navigateToPage) window.navigateToPage(14);
    }).catch(function () {
      alert('Direct submission failed — opening your email app as a backup so your request still reaches TYR.');
      mailtoFallback(d, id);
    });
  }

  window.handleModalIntakeSubmit = function (e) { e.preventDefault(); submit('modal-intake'); };
  window.handleIntakeFormSubmit = function (e) { e.preventDefault(); submit('intake'); };
})();
