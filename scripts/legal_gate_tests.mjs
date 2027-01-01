import { chromium } from 'playwright';
import { createServer } from 'http';
import { readFileSync, existsSync, statSync } from 'fs';
import { extname, join, normalize } from 'path';
import { fileURLToPath } from 'url';
import { dirname } from 'path';

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = join(__dirname, '..');
const TRACK = [/googletagmanager/i, /google-analytics/i, /gtag\/js/i, /pagead2/i, /adsbygoogle/i, /doubleclick/i, /fundingchoices/i];
const mime = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.png':'image/png', '.svg':'image/svg+xml', '.xml':'application/xml', '.txt':'text/plain', '.json':'application/json' };

function startServer() {
  const server = createServer((req, res) => {
    let urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
    if (urlPath.endsWith('/')) urlPath += 'index.html';
    if (urlPath === '') urlPath = '/index.html';
    const file = normalize(join(ROOT, urlPath.replace(/^\//,'')));
    if (!file.startsWith(ROOT) || !existsSync(file) || statSync(file).isDirectory()) {
      res.writeHead(404); res.end('missing'); return;
    }
    res.writeHead(200, { 'content-type': mime[extname(file)] || 'application/octet-stream' });
    res.end(readFileSync(file));
  });
  return new Promise(resolve => server.listen(0, '127.0.0.1', () => resolve(server)));
}

function trackHits(reqs) {
  return [...new Set(reqs.filter(u => TRACK.some(rx => rx.test(u))))];
}

async function snapshot(page) {
  const reqs = [];
  const onReq = r => reqs.push(r.url());
  page.on('request', onReq);
  await page.waitForTimeout(1500);
  const cookies = await page.context().cookies();
  const ls = await page.evaluate(() => ({ ...localStorage }));
  page.off('request', onReq);
  return { track: trackHits(reqs), cookies: cookies.map(c => c.name), localStorage: ls, reqs };
}

async function runScenario(browser, base, label, opts = {}) {
  const context = await browser.newContext({
    locale: opts.locale || 'en-US',
    timezoneId: opts.tz || 'America/New_York',
    extraHTTPHeaders: opts.gpc ? { 'Sec-GPC': '1' } : undefined,
  });
  if (opts.gpc) {
    await context.addInitScript(() => { Object.defineProperty(navigator, 'globalPrivacyControl', { get: () => true }); });
  }
  const page = await context.newPage();
  const out = { label, base, steps: {} };
  await page.goto(base + '/', { waitUntil: 'domcontentloaded' });
  out.steps.before = await snapshot(page);
  const banner = await page.locator('#consent-banner').count();
  out.bannerVisibleBefore = banner > 0;
  if (banner && !opts.gpc) {
    // Reject path in a fresh page later; here capture reject if requested
  }
  await context.close();
  return out;
}

async function detailedLocal(browser, origin) {
  const results = {};
  // 1 before
  {
    const ctx = await browser.newContext({ locale: 'en-US', timezoneId: 'America/New_York' });
    const page = await ctx.newPage();
    const reqs = [];
    page.on('request', r => reqs.push(r.url()));
    await page.goto(origin + '/', { waitUntil: 'networkidle' });
    await page.waitForTimeout(1200);
    results.us_before = {
      track: trackHits(reqs),
      localStorage: await page.evaluate(() => ({ ...localStorage })),
      cookies: (await ctx.cookies()).map(c => `${c.name}`),
      banner: await page.locator('#consent-banner').count(),
      acceptRejectEqual: await page.evaluate(() => {
        const a = document.getElementById('consent-accept');
        const r = document.getElementById('consent-reject');
        if (!a || !r) return false;
        const as = getComputedStyle(a), rs = getComputedStyle(r);
        return a.className === r.className && as.backgroundColor === rs.backgroundColor;
      })
    };
    await ctx.close();
  }
  // 2 reject
  {
    const ctx = await browser.newContext({ locale: 'en-US', timezoneId: 'America/New_York' });
    const page = await ctx.newPage();
    const reqs = [];
    page.on('request', r => reqs.push(r.url()));
    await page.goto(origin + '/', { waitUntil: 'networkidle' });
    await page.click('#consent-reject');
    await page.waitForTimeout(1200);
    results.us_after_reject = {
      track: trackHits(reqs),
      localStorage: await page.evaluate(() => ({ ...localStorage })),
      cookies: (await ctx.cookies()).map(c => `${c.name}`),
      banner: await page.locator('#consent-banner').count(),
    };
    // withdraw via cookie settings then leave denied
    const after = [];
    page.on('request', r => after.push(r.url()));
    await page.click('#cookie-settings');
    await page.waitForTimeout(400);
    results.us_withdraw_reopen = {
      banner: await page.locator('#consent-banner').count(),
      track: trackHits(after),
      localStorage: await page.evaluate(() => ({ ...localStorage })),
    };
    await page.click('#consent-reject');
    await ctx.close();
  }
  // 3 accept
  {
    const ctx = await browser.newContext({ locale: 'en-US', timezoneId: 'America/New_York' });
    const page = await ctx.newPage();
    const reqs = [];
    page.on('request', r => reqs.push(r.url()));
    await page.goto(origin + '/?utm_source=test&email=person@example.com', { waitUntil: 'networkidle' });
    await page.click('#consent-accept');
    await page.waitForTimeout(2000);
    results.us_after_accept = {
      track: trackHits(reqs),
      localStorage: await page.evaluate(() => ({ ...localStorage })),
      cookies: (await ctx.cookies()).map(c => `${c.name}`),
      pageLocation: await page.evaluate(() => {
        const hits = (window.dataLayer || []).filter(x => x && x[0] === 'config');
        return hits;
      })
    };
    await ctx.close();
  }
  // 4 GPC
  {
    const ctx = await browser.newContext({
      locale: 'en-US', timezoneId: 'America/New_York',
      extraHTTPHeaders: { 'Sec-GPC': '1' }
    });
    await ctx.addInitScript(() => { Object.defineProperty(navigator, 'globalPrivacyControl', { get: () => true }); });
    const page = await ctx.newPage();
    const reqs = [];
    page.on('request', r => reqs.push(r.url()));
    await page.goto(origin + '/', { waitUntil: 'networkidle' });
    await page.waitForTimeout(1200);
    results.us_gpc = {
      track: trackHits(reqs),
      localStorage: await page.evaluate(() => ({ ...localStorage })),
      banner: await page.locator('#consent-banner').count(),
    };
    await ctx.close();
  }
  // EEA-like locale (geo-IP cannot be simulated)
  {
    const ctx = await browser.newContext({ locale: 'de-DE', timezoneId: 'Europe/Berlin' });
    const page = await ctx.newPage();
    const reqs = [];
    page.on('request', r => reqs.push(r.url()));
    await page.goto(origin + '/', { waitUntil: 'networkidle' });
    await page.waitForTimeout(1200);
    results.eea_like_before = {
      note: 'Locale/timezone only; real geo-IP cannot be simulated',
      track: trackHits(reqs),
      banner: await page.locator('#consent-banner').count(),
      localStorage: await page.evaluate(() => ({ ...localStorage })),
    };
    await page.click('#consent-reject');
    await page.waitForTimeout(800);
    results.eea_like_after_reject = {
      track: trackHits(reqs),
      localStorage: await page.evaluate(() => ({ ...localStorage })),
    };
    await ctx.close();
  }
  return results;
}

async function axePages(browser, origin, paths) {
  const axeSource = readFileSync(join(ROOT, 'node_modules/axe-core/axe.min.js'), 'utf8');
  const out = {};
  for (const path of paths) {
    const ctx = await browser.newContext();
    const page = await ctx.newPage();
    await page.goto(origin + path, { waitUntil: 'domcontentloaded' });
    await page.addScriptTag({ content: axeSource });
    const res = await page.evaluate(async () => await axe.run(document, { resultTypes: ['violations'] }));
    out[path] = res.violations.map(v => ({ id: v.id, impact: v.impact, nodes: v.nodes.length, help: v.help }));
    await ctx.close();
  }
  return out;
}

async function liveConsentSpot(browser) {
  const ctx = await browser.newContext({ locale: 'en-US', timezoneId: 'America/New_York' });
  const page = await ctx.newPage();
  const reqs = [];
  page.on('request', r => reqs.push(r.url()));
  await page.goto('https://whichseniorplan.com/', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1500);
  const result = {
    track_before_interaction: trackHits(reqs),
    note: 'Live currently fetches gtag before Accept (ahead of repo). Branch target is deny-until-accept.'
  };
  await ctx.close();
  return result;
}

const server = await startServer();
const port = server.address().port;
const origin = `http://127.0.0.1:${port}`;
const browser = await chromium.launch({ headless: true });
const consent = await detailedLocal(browser, origin);
const axe = await axePages(browser, origin, ['/', '/guides/medicare-costs-2027/', '/guides/irmaa-brackets-2027/']);
let live = null;
try { live = await liveConsentSpot(browser); } catch (e) { live = { error: String(e) }; }
await browser.close();
server.close();

const summary = { origin, consent, axe, live, generatedAt: new Date().toISOString() };
console.log(JSON.stringify(summary, null, 2));
