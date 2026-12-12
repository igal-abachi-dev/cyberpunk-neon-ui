#!/usr/bin/env node
// Run from the application so its own Playwright installation is used.
const { createRequire } = require("node:module");
const { parseArgs } = require("node:util");
const { mkdtemp, writeFile } = require("node:fs/promises");
const { tmpdir } = require("node:os");
const path = require("node:path");

const usage = [
  "node capture.cjs <local-preview-url> [options]",
  "  --viewport WIDTHxHEIGHT   Repeat to replace the six default sizes",
  "  --theme light|dark|both   Emulate a color preference (default: browser)",
  "  --motion normal|reduce|both   Default: normal",
  "  --ready SELECTOR          Wait for the first match to be visible",
  "  --action SELECTOR         Report the first match's initial viewport position",
  "  --channel chrome|msedge   Use installed Chrome or Edge instead of bundled Chromium",
].join("\n");

const defaults = ["320x700", "390x844", "768x720", "1024x600", "1440x900", "1920x1080"];

function localPreview(input) {
  const url = new URL(input);
  if (!["http:", "https:"].includes(url.protocol) || url.username || url.password ||
      !["localhost", "127.0.0.1", "[::1]"].includes(url.hostname)) {
    throw new Error("Use a trusted local HTTP(S) preview without embedded credentials.");
  }
  return url.href;
}

function viewport(size) {
  if (!/^[1-9]\d{0,3}x[1-9]\d{0,3}$/.test(size)) {
    throw new Error("Expected a viewport such as 768x720, got " + size);
  }
  const [width, height] = size.split("x").map(Number);
  return { width, height };
}

function chromium() {
  const fromApp = createRequire(path.resolve("package.json"));
  for (const name of ["playwright", "@playwright/test"]) {
    try {
      fromApp.resolve(name);
    } catch {
      continue;
    }
    return fromApp(name).chromium;
  }
  throw new Error("Run from an app with playwright or @playwright/test installed.");
}

// This runs in the page before the full-page capture can affect the layout.
function inspect(action) {
  const root = document.documentElement;
  const brokenImages = Array.from(document.images)
    .filter(img => img.complete && !img.naturalWidth && (img.currentSrc || img.getAttribute("src")))
    .map(img => (img.currentSrc || img.src).split(/[?#]/)[0].slice(0, 180));
  const report = {
    overflowPx: Math.max(0, root.scrollWidth - root.clientWidth),
    brokenImages,
  };
  if (action) {
    const el = document.querySelector(action);
    report.action = { position: "missing" };
    if (el) {
      const r = el.getBoundingClientRect();
      const style = getComputedStyle(el);
      const hidden = !r.width || !r.height || style.visibility !== "visible" || style.opacity === "0";
      const outside = r.bottom <= 0 || r.top >= innerHeight || r.right <= 0 || r.left >= innerWidth;
      const inside = r.top >= 0 && r.left >= 0 && r.bottom <= innerHeight && r.right <= innerWidth;
      report.action = {
        position: hidden ? "hidden" : outside ? "outside" : inside ? "inside" : "partial",
        top: Math.round(r.top), bottom: Math.round(r.bottom),
      };
    }
  }
  return report;
}

async function capture(browser, directory, url, options, config) {
  const { viewport, colorScheme, reducedMotion } = config;
  const id = [viewport.width + "x" + viewport.height, colorScheme || "default", reducedMotion].join("-");
  const result = { id, ...config, files: [], errors: [] };
  const page = await browser.newPage(config);
  page.setDefaultTimeout(15000);
  page.on("pageerror", error => result.errors.push(error.message));
  page.on("console", msg => {
    if (msg.type() === "error") result.errors.push(msg.text());
  });
  try {
    const response = await page.goto(url, { waitUntil: "load" });
    result.status = response?.status();
    localPreview(page.url());
    if (options.ready) await page.locator(options.ready).first().waitFor({ state: "visible" });
    await page.evaluate(() => document.fonts.ready.then(() => true));
    Object.assign(result, await page.evaluate(inspect, options.action));
    for (const fullPage of [false, true]) {
      const file = id + (fullPage ? "-full.png" : "-first.png");
      await page.screenshot({ path: path.join(directory, file), fullPage, animations: "disabled" });
      result.files.push(file);
    }
  } catch (error) {
    result.errors.push(error.message);
  } finally {
    await page.close();
  }
  result.ok = result.status < 400 && !result.errors.length && result.overflowPx === 0 &&
    result.brokenImages.length === 0;
  return result;
}

async function main() {
  const { positionals, values } = parseArgs({
    allowPositionals: true,
    options: {
      help: { type: "boolean", short: "h" },
      viewport: { type: "string", multiple: true },
      theme: { type: "string" }, motion: { type: "string", default: "normal" },
      ready: { type: "string" }, action: { type: "string" }, channel: { type: "string" },
    },
  });
  if (values.help) return console.log(usage);
  if (positionals.length !== 1 || ![undefined, "light", "dark", "both"].includes(values.theme) ||
      !["normal", "reduce", "both"].includes(values.motion) ||
      ![undefined, "chrome", "msedge"].includes(values.channel)) throw new Error(usage);

  const url = localPreview(positionals[0]);
  const sizes = [...new Set(values.viewport || defaults)].map(viewport);
  const themes = values.theme === "both" ? ["light", "dark"] : [values.theme];
  const motions = values.motion === "both" ? ["normal", "reduce"] : [values.motion];
  const browser = await chromium().launch({ channel: values.channel });
  try {
    const directory = await mkdtemp(path.join(tmpdir(), "cyberpunk-neon-ui-"));
    console.log("Review folder:", directory);
    const results = [];
    for (const viewport of sizes) {
      for (const colorScheme of themes) {
        for (const motion of motions) {
          const reducedMotion = motion === "reduce" ? "reduce" : "no-preference";
          const result = await capture(browser, directory, url, values, { viewport, colorScheme, reducedMotion });
          results.push(result);
          await writeFile(path.join(directory, "report.json"), JSON.stringify(results, null, 2) + "\n");
          console.log(result.id, result.ok ? "OK" : "Check report.json", result.action?.position || "");
        }
      }
    }
    if (results.some(result => !result.ok)) process.exitCode = 1;
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 2;
});
