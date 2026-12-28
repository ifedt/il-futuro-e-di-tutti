/* Misurazione facoltativa delle donazioni provenienti dagli annunci (Google Ads / Ad Grants). Su /natale/annunci/ e sulle pagine /sostieni-progetti/annunci/ (progetti, OrientaSostegni informativa, associazione, come donare).
   Regole: nulla di Google viene caricato prima del «sì»; nessun remarketing né personalizzazione; si conta solo che una donazione con carta è andata a buon fine (senza importo);
   la scelta resta solo per la sessione del browser ed è modificabile in ogni momento. Il resto del sito non usa questo file. */
(function () {
  var CFG = window.DS_ADS || {}, box = document.getElementById('ads-consent');
  if (!box) return;
  if (!CFG.tagId || !/^AW-\d+$/.test(CFG.tagId)) { box.hidden = true; return; }
  var KEY = 'ds_ads_misura', loaded = false;
  function get() { try { return sessionStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { sessionStorage.setItem(KEY, v); } catch (e) {} }
  function load() {
    if (loaded) return; loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied' });
    gtag('consent', 'update', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'denied', analytics_storage: 'denied' });
    var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(CFG.tagId);
    document.head.appendChild(s);
    gtag('js', new Date()); gtag('config', CFG.tagId, { allow_ad_personalization_signals: false, allow_google_signals: false });
  }
  function clearCookies() {
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (/^(_gcl_|_gac_|_ga)/.test(n)) {
        var h = location.hostname.split('.');
        for (var i = 0; i < h.length - 1; i++) document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/; domain=.' + h.slice(i).join('.');
        document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/';
      }
    });
  }
  var ask = box.querySelector('[data-ask]'), done = box.querySelector('[data-done]'), msg = box.querySelector('[data-msg]');
  function render() {
    var v = get();
    ask.hidden = !!v; done.hidden = !v;
    if (v) msg.textContent = box.getAttribute(v === 'yes' ? 'data-saved-yes' : 'data-saved-no');
    if (v === 'yes') load();
  }
  box.querySelector('[data-yes]').addEventListener('click', function () { set('yes'); render(); });
  box.querySelector('[data-no]').addEventListener('click', function () { set('no'); render(); });
  box.querySelector('[data-change]').addEventListener('click', function () {
    var was = get(); try { sessionStorage.removeItem(KEY); } catch (e) {}
    if (was === 'yes') { clearCookies(); location.reload(); } else render();
  });
  document.addEventListener('ds:donation-paid', function () {
    if (get() === 'yes' && window.gtag && CFG.label) gtag('event', 'conversion', { send_to: CFG.tagId + '/' + CFG.label });
  });
  // Bonifico: se il visitatore ha detto «sì», si conta (una volta per visita) l'uso del pulsante «Copia IBAN». Non si invia l'IBAN né altro dato.
  // Resta spento finché ads-config.js non ha l'etichetta labelIban.
  var ibanSent = false; try { ibanSent = sessionStorage.getItem('ds_ads_iban') === '1'; } catch (e) {}
  document.addEventListener('click', function (ev) {
    var b = ev.target && ev.target.closest ? ev.target.closest('button[data-copy]') : null;
    if (!b || !/^[A-Z]{2}\d{2}[A-Z0-9]{10,30}$/.test((b.getAttribute('data-copy') || '').replace(/\s/g, ''))) return;
    if (ibanSent || get() !== 'yes' || !window.gtag || !CFG.labelIban) return;
    ibanSent = true; try { sessionStorage.setItem('ds_ads_iban', '1'); } catch (e) {} gtag('event', 'conversion', { send_to: CFG.tagId + '/' + CFG.labelIban });
  });
  render();
})();
