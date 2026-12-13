// Avvia python3 -m http.server 8765 dalla radice del repository prima del test.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE });
  const sha256 = '0123456789abcdef'.repeat(4);
  const headers = { 'access-control-allow-origin': '*', 'content-type': 'application/json' };

  try {
    for (const lang of ['it', 'en', 'fr', 'de', 'es']) {
      const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
      const errors = [];
      let submitted;
      let submissions = 0;
      page.on('pageerror', error => errors.push(error.message));
      await page.route('**/modulo-config.js', route => route.fulfill({
        contentType: 'text/javascript',
        body: `window.DS_MODULO={enabled:true,apiBase:'https://srv.test',conditions:{version:'v6.2',sha256:{${lang}:'${sha256}'}}}`,
      }));
      await page.route('https://srv.test/api/v1/public/config', route => route.fulfill({
        headers, json: { allowed_countries: ['IT', 'DE', 'FR'] },
      }));
      await page.route('https://srv.test/api/v1/public/license-requests', route => {
        submissions += 1;
        submitted = route.request().postDataJSON();
        return route.fulfill({ status: 200, headers, json: { status: 'verification_sent' } });
      });
      const prefix = lang === 'it' ? '' : '/' + lang;
      await page.goto(`http://127.0.0.1:8765${prefix}/software/donorscribe/richiedi/`);
      const residence = page.locator('input[name="territory_ok"]');
      const submit = page.locator('button[type="submit"]');
      assert.equal(await residence.isEnabled(), true);
      assert.equal(await page.locator('input[value="telegram"]').count(), 0);
      await page.fill('#first', 'Prova');
      await page.fill('#last', 'Locale');
      await page.fill('#email', 'test@example.invalid');
      await page.selectOption('#country', 'IT');
      await residence.check();
      await page.selectOption('#country', 'DE');
      assert.equal(await residence.isChecked(), false);
      for (const field of ['age_declaration', 'terms', 'privacy_ack']) {
        await page.locator(`input[name="${field}"]`).check();
      }
      await page.locator('input[name="usage_type"][value="promiscuo"]').check();
      await submit.click();
      assert.equal(await page.locator('#err-territory').isVisible(), true);
      assert.equal(submissions, 0);
      await residence.focus();
      await page.keyboard.press('Space');
      assert.equal(await residence.isChecked(), true);
      await submit.click();
      await page.locator('#modulo-out.v-ok').waitFor();
      assert.equal(await page.locator('#modulo').isVisible(), false);
      assert.equal(submissions, 1);
      assert.equal(submitted.channel, 'email');
      assert.equal(submitted.lang, lang);
      assert.equal(submitted.country, 'DE');
      assert.equal(submitted.territory_ok, true);
      assert.equal(submitted.conditions_sha256, sha256);
      assert.equal(submitted.fundraising, false);
      assert.deepEqual(errors, []);
      await page.close();
    }
    console.log('Residenza, consenso separato e richiesta via e-mail verificati nelle cinque lingue.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
