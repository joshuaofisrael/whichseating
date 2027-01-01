#!/usr/bin/env node
/**
 * Consent network/storage test for whichseating.com.
 * Usage:
 *   node _build/consent_test.mjs --target=http://127.0.0.1:8765 --locale=en-US --tz=America/New_York
 *   node _build/consent_test.mjs --target=https://whichseating.com --locale=de-DE --tz=Europe/Berlin --gpc
 */
import { chromium } from "playwright";

function arg(name, fallback = "") {
  const hit = process.argv.find((a) => a.startsWith(`--${name}=`));
  return hit ? hit.slice(name.length + 3) : fallback;
}
function flag(name) {
  return process.argv.includes(`--${name}`);
}

const TARGET = arg("target", "https://whichseating.com").replace(/\/$/, "");
const LOCALE = arg("locale", "en-US");
const TZ = arg("tz", "America/New_York");
const USE_GPC = flag("gpc");
const PATHS = ["/", "/venues/fenway-park/", "/privacy/"];

const TRACKERS = [
  "googletagmanager.com",
  "google-analytics.com",
  "pagead2.googlesyndication.com",
  "adsbygoogle",
  "doubleclick.net",
  "fundingchoicesmessages.google.com",
  "static.cloudflareinsights.com/beacon.min.js",
];

function isTracker(url) {
  return TRACKERS.some((t) => url.includes(t));
}

async function withContext(fn) {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    locale: LOCALE,
    timezoneId: TZ,
    extraHTTPHeaders: USE_GPC ? { "Sec-GPC": "1" } : {},
  });
  if (USE_GPC) {
    await context.addInitScript(() => {
      Object.defineProperty(navigator, "globalPrivacyControl", {
        get: () => true,
        configurable: true,
      });
    });
  }
  const page = await context.newPage();
  const reqs = [];
  const onReq = (req) => {
    const u = req.url();
    if (isTracker(u)) reqs.push(u);
  };
  page.on("request", onReq);
  let result = { trackerRequests: [], cookies: [], localStorage: {} };
  try {
    await fn(page, context, reqs, () => {
      reqs.length = 0;
    });
    const cookies = await context.cookies();
    const storage = await page.evaluate(() => {
      const out = {};
      try {
        for (let i = 0; i < localStorage.length; i++) {
          const k = localStorage.key(i);
          out[k] = localStorage.getItem(k);
        }
      } catch (e) {
        out.__error = String(e);
      }
      return out;
    });
    result = {
      trackerRequests: [...new Set(reqs)],
      cookies: cookies.map((c) => `${c.name}@${c.domain}`),
      localStorage: storage,
    };
  } finally {
    await browser.close();
  }
  return result;
}

function printResult(label, r) {
  console.log("\n=== " + label + " ===");
  console.log("trackers:", r.trackerRequests.length ? r.trackerRequests.join("\n  ") : "(none)");
  console.log("cookies:", r.cookies.length ? r.cookies.join(", ") : "(none)");
  console.log("localStorage:", JSON.stringify(r.localStorage));
}

async function main() {
  console.log(JSON.stringify({ target: TARGET, locale: LOCALE, tz: TZ, gpc: USE_GPC, note: "Real geo-IP cannot be simulated; locale/timezone only." }, null, 2));

  printResult(
    "before_interaction",
    await withContext(async (page) => {
      for (const p of PATHS) {
        await page.goto(TARGET + p, { waitUntil: "networkidle", timeout: 60000 });
        await page.waitForTimeout(1200);
      }
    })
  );

  printResult(
    "after_reject",
    await withContext(async (page) => {
      await page.goto(TARGET + "/", { waitUntil: "networkidle", timeout: 60000 });
      const reject = page.locator('[data-consent="no"]');
      if (await reject.count()) await reject.first().click();
      await page.waitForTimeout(1000);
      await page.goto(TARGET + "/venues/fenway-park/", { waitUntil: "networkidle", timeout: 60000 });
      await page.waitForTimeout(1000);
    })
  );

  printResult(
    "after_withdraw",
    await withContext(async (page, _ctx, _reqs, clearReqs) => {
      await page.goto(TARGET + "/", { waitUntil: "networkidle", timeout: 60000 });
      const accept = page.locator('[data-consent="yes"]');
      if (await accept.count()) await accept.first().click();
      await page.waitForTimeout(800);
      clearReqs();
      const settings = page.locator("#cookie-settings");
      if (await settings.count()) await settings.first().click();
      await page.waitForTimeout(400);
      const reject = page.locator('[data-consent="no"]');
      if (await reject.count()) {
        await Promise.all([
          page.waitForNavigation({ waitUntil: "networkidle", timeout: 60000 }).catch(() => null),
          reject.first().click(),
        ]);
      }
      await page.waitForTimeout(800);
      clearReqs();
      await page.goto(TARGET + "/privacy/", { waitUntil: "networkidle", timeout: 60000 });
      await page.waitForTimeout(1000);
    })
  );

  printResult(
    "after_accept",
    await withContext(async (page) => {
      await page.goto(TARGET + "/", { waitUntil: "networkidle", timeout: 60000 });
      const accept = page.locator('[data-consent="yes"]');
      if (await accept.count()) await accept.first().click();
      await page.waitForTimeout(1500);
      await page.goto(TARGET + "/venues/fenway-park/", { waitUntil: "networkidle", timeout: 60000 });
      await page.waitForTimeout(1500);
    })
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
