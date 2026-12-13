// Usa un server licenze simulato e un widget SumUp simulato.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE });
  const headers = { 'access-control-allow-origin': '*', 'content-type': 'application/json' };

  try {
    for (const mode of ['off', 'success', 'failure']) {
      const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
      const errors = [];
      const posted = [];
      page.on('pageerror', error => errors.push(error.message));
      await page.route('**/modulo-config.js', route => route.fulfill({
        contentType: 'text/javascript',
        body: "window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}",
      }));
      await page.route('https://srv.test/api/v1/public/config', route => route.fulfill({
        headers, json: { card_donations_enabled: mode !== 'off' },
      }));
      await page.route('https://srv.test/api/v1/public/donations', route => {
        posted.push(route.request().postDataJSON());
        return mode === 'failure'
          ? route.fulfill({ status: 500, headers, json: {} })
          : route.fulfill({ headers, json: { checkout_id: 'co1', reference: 'REF1', amount: '25', currency: 'EUR' } });
      });
      await page.route('https://srv.test/api/v1/public/donations/REF1/status*', route => route.fulfill({
        headers, json: { status: 'paid', thanks: { title: 'Merci !', text: 'Test' } },
      }));
      await page.route('https://gateway.sumup.com/**', route => route.fulfill({
        contentType: 'text/javascript',
        body: 'window.SumUpCard={mount:function(config){window.checkout=config;document.getElementById(config.id).textContent="SumUp";return {unmount:function(){window.cleaned=true}}}};',
      }));

      await page.goto('http://127.0.0.1:8765/fr/dona/');
      const checkout = page.locator('#ds-pay');
      const firstAmount = page.locator('[data-pay]').first();
      const other = page.locator('#pay-other');
      if (mode === 'off') {
        await checkout.locator('.v-warn').waitFor();
        assert.equal(await firstAmount.isDisabled(), true);
        assert.equal(await other.isDisabled(), true);
        assert.equal(await page.locator('#bonifico').isVisible(), true);
        assert.deepEqual(posted, []);
      } else {
        await other.fill('3');
        await other.press('Enter');
        assert.equal(await page.locator('#pay-other-err').isVisible(), true);
        assert.deepEqual(posted, []);
        await other.fill('25');
        await other.press('Enter');
        if (mode === 'success') {
          await page.locator('#sumup-card').waitFor();
          assert.match(await checkout.textContent(), /Il Futuro è di Tutti APS-ETS.*SumUp.*25/);
          assert.equal(await firstAmount.isDisabled(), true);
          const locale = await page.evaluate(() => {
            window.checkout.onResponse('sent');
            window.checkout.onResponse('success');
            return window.checkout.locale;
          });
          assert.equal(locale, 'fr-FR');
          await checkout.locator('.v-ok').waitFor();
          assert.equal(await page.evaluate(() => window.cleaned), true);
        } else {
          await checkout.locator('.v-bad').waitFor();
        }
        assert.equal(await firstAmount.isEnabled(), true);
        assert.deepEqual(posted, [{ amount: '25', lang: 'fr' }]);
      }
      assert.deepEqual(errors, []);
      await page.close();
    }
    console.log('Donazioni: campo personalizzato, widget, stato server e alternativa tramite bonifico verificati.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
