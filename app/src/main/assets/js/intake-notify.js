// TYR intake notification backend (FormSubmit AJAX).
// Replaces the mailto-only dispatch: submissions POST directly and email
// tyr@tyrprotocol.pro with colacal43@gmail.com and clover97@muse.ai cc'd,
// so Caleb and Clover are both notified without the visitor needing a mail app.
// Falls back to the original mailto link if the POST fails.
(function () {
  var ENDPOINT = 'https://formsubmit.co/ajax/tyr@tyrprotocol.pro';

  function trackSafe(name, params) { try { if (window.trackIntakeEvent) window.trackIntakeEvent(name, params); } catch (e) {} } function val(id) {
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

  function setStatus(prefix, msg, color) {
    try {
      var el = document.getElementById(prefix + '-status');
      if (!el) return;
      el.textContent = msg;
      el.style.display = 'block';
      el.style.color = color || '';
    } catch (e) { /* status display is best-effort */ }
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
    window.location.href = 'mailto:tyr@tyrprotocol.pro?cc=colacal43@gmail.com,clover97@muse.ai'
      + '&subject=' + encodeURIComponent('Work Order ' + id + ' — ' + d.service + ' (' + d.name + ')')
      + '&body=' + encodeURIComponent(body);
  }

  var intakeInFlight=false;
function submit(prefix) {
 if(intakeInFlight)return;
 intakeInFlight=true;
 var btns=document.querySelectorAll('button[type="submit"]');
 btns.forEach(function(b){b.dataset.tyrText=b.textContent;b.disabled=true;b.textContent='Sending...';});
 function done(){intakeInFlight=false;btns.forEach(function(b){b.disabled=false;if(b.dataset.tyrText)b.textContent=b.dataset.tyrText;});}
    var d = gather(prefix);
    if (!d.service) { setStatus(prefix, 'Please choose a service — or pick "I\'m not sure what I need".', '#f87171'); alert('Please choose a service — or pick "I\'m not sure what I need".'); done(); return; }
    if (!d.name || !d.email) {
      setStatus(prefix, 'Please fill out Client Full Name and Email first.', '#f87171');
      alert('Please fill out Client Full Name and Email first.'); done();
      return;
    }
    var id = 'WO-' + Date.now().toString(36).toUpperCase();
    saveLocal({
      id: id, clientName: d.name, businessName: d.business, email: d.email,
      phone: d.phone, serviceSku: d.service, timeline: d.timeline,
      description: d.description, status: 'Pending', createdAt: new Date().toISOString()
    });
    try { if (window.closeClientIntakeModal) window.closeClientIntakeModal(); } catch (e) {} trackSafe('intake_attempt', {
    
      work_order_id: id, service_sku: d.service, timeline: d.timeline,
      dispatch_channel: 'formsubmit_ajax'
    });

    setStatus(prefix, 'Sending your request to TYR...', 'var(--text-secondary)');
    var ctrl=new AbortController();
 var timer=setTimeout(function(){ctrl.abort();},15000);
 fetch(ENDPOINT, {signal:ctrl.signal,
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify({
        _subject: 'TYR Work Order ' + id + ' — ' + d.service + ' (' + d.name + ')',
        _cc: 'colacal43@gmail.com,clover97@muse.ai', _replyto: d.email,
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
      clearTimeout(timer);done();if(!(data&&(data.success===true||data.success==='true'))) throw new Error(data.message || 'not activated'); trackSafe('generate_lead', {
      
        work_order_id: id, service_sku: d.service, timeline: d.timeline,
        dispatch_channel: 'formsubmit_ajax'
      });
      setStatus(prefix, 'Work Order ' + id + ' received! TYR has been notified by email and will reply to ' + d.email + ' within one business day.', '#34d399');
      alert('Work Order ' + id + ' received! TYR has been notified by email and will reply to ' + d.email + ' within one business day.');
      try { if (window.navigateToPage) window.navigateToPage(14); } catch (e) {}
    }).catch(function (err) {clearTimeout(timer);done();
      var failMsg = 'Direct submission failed' + (err && err.message ? ': ' + err.message : '') + ' — opening your email app as a backup so your request still reaches TYR.';
      setStatus(prefix, failMsg, '#f87171');
      alert(failMsg);
      mailtoFallback(d, id);
    });
  }

  window.handleModalIntakeSubmit = function (e) { e.preventDefault(); submit('modal-intake'); };
  window.handleIntakeFormSubmit = function (e) { e.preventDefault(); submit('intake'); };
})();
