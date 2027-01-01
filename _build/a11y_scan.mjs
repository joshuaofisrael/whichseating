#!/usr/bin/env node
import { chromium } from "playwright";
import { createRequire } from "module";
const require = createRequire(import.meta.url);
const axeSource = require("axe-core").source;

const pages = process.argv.slice(2);
if (!pages.length) {
  console.error("Usage: node _build/a11y_scan.mjs <url> [url...]");
  process.exit(2);
}

const browser = await chromium.launch({ headless: true });
let failed = 0;
for (const url of pages) {
  const page = await browser.newPage();
  await page.goto(url, { waitUntil: "networkidle", timeout: 60000 });
  await page.addScriptTag({ content: axeSource });
  const results = await page.evaluate(async () => await axe.run(document, {
    resultTypes: ["violations"],
  }));
  const v = results.violations || [];
  console.log("\n===", url, "===");
  console.log("violations:", v.length);
  for (const item of v) {
    console.log(`- [${item.impact}] ${item.id}: ${item.help} (${item.nodes.length} nodes)`);
  }
  if (v.length) failed += 1;
  await page.close();
}
await browser.close();
process.exit(failed ? 1 : 0);
