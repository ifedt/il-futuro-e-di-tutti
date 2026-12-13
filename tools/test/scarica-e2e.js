// Prova la consegna in una pagina con un server di download simulato.
const assert = require('node:assert/strict');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE });
  const headers = { 'access-control-allow-origin': '*', 'content-type': 'application/json' };
  const token = 'abcdefghijklmnop1234';

  try {
    for (const mode of ['unregistered', 'valid', 'expired']) {
      const page = await browser.newPage();
      const errors = [];
      let submitted;
      page.on('pageerror', error => errors.push(error.message));
      await page.route('**/modulo-config.js', route => route.fulfill({
        contentType: 'text/javascript',
        body: "window.DS_MODULO={enabled:true,apiBase:'https://srv.test'}",
      }));
      await page.route('https://srv.test/api/v1/public/downloads', route => {
        submitted = route.request().postDataJSON();
        return mode === 'valid'
          ? route.fulfill({ headers, json: { url: 'https://download.test/file', expires_in: 300 } })
          : route.fulfill({ status: 410, headers, json: {} });
      });
      await page.route('https://download.test/file', route => route.fulfill({
        headers: { 'content-disposition': 'attachment; filename="DonorScribe_Setup.exe"' },
        body: 'Test fixture, not an installer',
      }));
      const fragment = mode === 'unregistered' ? '' : '#t=' + token;
      await page.goto('http://127.0.0.1:8765/software/donorscribe/scarica/' + fragment);
      assert.equal(new URL(page.url()).hash, '');
      const download = page.locator('#dl-btn');
      if (mode === 'valid') {
        const requested = page.waitForEvent('download');
        await download.click();
        assert.equal((await requested).suggestedFilename(), 'DonorScribe_Setup.exe');
        assert.equal(new URL(page.url()).pathname, '/software/donorscribe/scarica/');
        await page.locator('#v-file').setInputFiles({ name: 'prova.bin', mimeType: 'application/octet-stream', buffer: Buffer.from('fake') });
        await page.locator('#v-out.v-bad').waitFor();
        assert.deepEqual(submitted, { token });
      } else if (mode === 'expired') {
        await download.click();
        await page.locator('#dl-err').waitFor();
        assert.match(await page.locator('#dl-err a').getAttribute('href'), /^mailto:donorscribe\.licenza@/);
        assert.deepEqual(submitted, { token });
      } else {
        assert.equal(await page.locator('#dl-need').isVisible(), true);
        assert.equal(await download.isVisible(), false);
        assert.equal(submitted, undefined);
      }
      assert.deepEqual(errors, []);
      await page.close();
    }
    console.log('Download: token temporaneo, scadenza, download e verifica sulla stessa pagina.');
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
