/* Pagamenti tramite il widget SumUp. Il server licenze crea i checkout e verifica lo stato. */
(function () {
  'use strict';
  var box = document.getElementById('ds-pay');
  var config = window.DS_MODULO || {};
  if (!box || !config.enabled || !config.apiBase) return;

  var lang = box.dataset.lang;
  var locales = { it: 'it-IT', en: 'en-GB', fr: 'fr-FR', de: 'de-DE', es: 'es-ES' };
  var locale = locales[lang] || locales.en;
  var currency = new Intl.NumberFormat(locale, { style: 'currency', currency: 'EUR' });
  var base = config.apiBase;
  var amountInput = document.getElementById('pay-other');
  var amountError = document.getElementById('pay-other-err');
  var customButton = document.querySelector('[data-pay-other]');
  var presetButtons = Array.from(document.querySelectorAll('[data-pay]'));
  var buttons = presetButtons.concat(customButton);
  var enabled = true;
  var phase = 'idle';
  var sdkLoading;
  var previousButton;
  var mountedWidget;

  function allowSelection() {
    buttons.forEach(function (button) { button.disabled = !enabled || phase !== 'idle'; });
    amountInput.disabled = !enabled || phase !== 'idle';
  }

  function display(node, moveFocus) {
    box.replaceChildren(node);
    box.hidden = false;
    if (moveFocus) {
      node.tabIndex = -1;
      node.focus({ preventScroll: true });
      box.scrollIntoView({ block: 'center' });
    }
  }

  function message(className, text) {
    var el = document.createElement('p');
    el.className = 'v-out ' + className;
    el.setAttribute('role', className === 'v-bad' ? 'alert' : 'status');
    el.textContent = text;
    return el;
  }

  function clearWidget() {
    if (mountedWidget && typeof mountedWidget.unmount === 'function') mountedWidget.unmount();
    mountedWidget = null;
  }

  function fail() {
    clearWidget();
    phase = 'idle';
    allowSelection();
    display(message('v-bad', box.dataset.err), true);
  }

  function loadSDK() {
    if (window.SumUpCard) return Promise.resolve();
    if (!sdkLoading) {
      sdkLoading = new Promise(function (resolve, reject) {
        var script = document.createElement('script');
        script.src = 'https://gateway.sumup.com/gateway/ecom/card/v2/sdk.js';
        script.onload = resolve;
        script.onerror = function () { script.remove(); reject(new Error('SumUp')); };
        document.head.appendChild(script);
      }).catch(function (error) { sdkLoading = null; throw error; });
    }
    return sdkLoading;
  }

  function poll(ref, attempt) {
    var endpoint = '/api/v1/public/donations/' + encodeURIComponent(ref) + '/status?lang=' + encodeURIComponent(lang);
    fetch(base + endpoint, { cache: 'no-store' }).then(function (response) {
      if (!response.ok) throw new Error('Status');
      return response.json();
    }).then(function (data) {
      if (data.status === 'paid' && data.thanks) {
        var thanks = document.createElement('div');
        thanks.className = 'v-out v-ok';
        thanks.setAttribute('role', 'status');
        var title = document.createElement('h3');
        title.textContent = data.thanks.title;
        var text = document.createElement('p');
        text.textContent = data.thanks.text;
        thanks.append(title, text);
        phase = 'idle';
        allowSelection();
        display(thanks, true);
      } else if (data.status === 'pending' || data.status === 'paid') {
        if (attempt < 15) setTimeout(function () { poll(ref, attempt + 1); }, 2000);
      } else {
        fail();
      }
    }).catch(function () {
      if (attempt < 15) setTimeout(function () { poll(ref, attempt + 1); }, 2000);
    });
  }

  function mountWidget(checkout, amount) {
    var panel = document.createElement('section');
    panel.className = 'sumup-checkout';
    panel.setAttribute('aria-labelledby', 'sumup-title');
    var heading = document.createElement('div');
    heading.className = 'sumup-heading';
    var logo = document.createElement('img');
    logo.src = '/logo-il-futuro.jpg';
    logo.alt = '';
    var labels = document.createElement('div');
    var title = document.createElement('h3');
    title.id = 'sumup-title';
    title.textContent = box.dataset.title;
    var subtitle = document.createElement('p');
    subtitle.textContent = 'Il Futuro è di Tutti APS-ETS · SumUp · ' + currency.format(amount);
    labels.append(title, subtitle);
    heading.append(logo, labels);

    var holder = document.createElement('div');
    holder.id = 'sumup-card';
    var edit = document.createElement('button');
    edit.type = 'button';
    edit.className = 'checkout-change';
    edit.textContent = box.dataset.edit;
    edit.addEventListener('click', function () {
      if (phase !== 'checkout') return;
      phase = 'idle';
      clearWidget();
      box.replaceChildren();
      box.hidden = true;
      allowSelection();
      previousButton.focus();
    });

    panel.append(heading, holder, edit);
    phase = 'checkout';
    display(panel, true);
    mountedWidget = window.SumUpCard.mount({
      id: holder.id,
      checkoutId: checkout.checkout_id,
      locale: locale,
      onResponse: function (type) {
        if (phase !== 'checkout') return;
        if (type === 'sent' || type === 'auth-screen') edit.disabled = true;
        if (type === 'success') {
          phase = 'confirming';
          clearWidget();
          display(message('v-warn', box.dataset.pending), false);
          poll(checkout.reference, 0);
        } else if (type === 'error' || type === 'fail' || type === 'invalid') {
          if (type === 'invalid') {
            edit.disabled = false;
          } else {
            fail();
          }
        }
      }
    });
  }

  function start(amount, origin) {
    if (!enabled || phase !== 'idle') return;
    phase = 'loading';
    previousButton = origin;
    allowSelection();
    fetch(base + '/api/v1/public/donations', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ amount: String(amount), lang: lang })
    }).then(function (response) {
      if (!response.ok) throw new Error('Checkout');
      return response.json();
    }).then(function (checkout) {
      if (!checkout.checkout_id || !checkout.reference) throw new Error('Incomplete checkout');
      return loadSDK().then(function () { mountWidget(checkout, amount); });
    }).catch(fail);
  }

  function startCustom() {
    var amount = amountInput.value.trim();
    var number = Number(amount);
    if (!/^\d{1,5}$/.test(amount) || number < 5 || number > 10000) {
      amountError.textContent = amountInput.dataset.err;
      amountError.hidden = false;
      amountInput.setAttribute('aria-invalid', 'true');
      amountInput.focus();
      return;
    }
    start(number, customButton);
  }

  customButton.addEventListener('click', startCustom);
  amountInput.addEventListener('keydown', function (event) {
    if (event.key === 'Enter') { event.preventDefault(); startCustom(); }
  });
  amountInput.addEventListener('input', function () {
    amountError.hidden = true;
    amountInput.removeAttribute('aria-invalid');
    var val = amountInput.value.trim();
    var label = /^\d{1,5}$/.test(val) ? currency.format(Number(val)) : '… €';
    customButton.textContent = customButton.dataset.on.replace('{importo}', label);
  });
  presetButtons.forEach(function (button) {
    button.addEventListener('click', function () { start(Number(button.dataset.pay), button); });
  });
  fetch(base + '/api/v1/public/config').then(function (response) { return response.json(); }).then(function (data) {
    if (data.card_donations_enabled === false) {
      enabled = false;
      allowSelection();
      if (phase === 'idle') display(message('v-warn', box.dataset.disabled), false);
    }
  }).catch(function () {});
})();
