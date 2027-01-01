#!/usr/bin/env node
/*
 * Regenerate the raster brand assets: favicon.ico
 * and the touch icon from assets/img/favicon.svg (the simplified symbol, also
 * used in the header), the publisher logo and the 1200×630 social preview
 * cards from logo-mark.svg (the detailed mark). Run it by hand
 * after changing the mark or the card wording, then commit the results;
 * neither CI nor GitHub Pages runs it. Needs Playwright with Chromium, and
 * Inter (SIL Open Font License) from npm:
 *
 *   mkdir /tmp/fonts && (cd /tmp/fonts && npm pack @fontsource/inter && tar xzf *.tgz)
 *   node scripts/build_brand_assets.js /tmp/fonts/package/files
 *
 * _includes/head.html picks a card from the page's rubric and language:
 *   social-preview[-<rubric>][-fr].png
 */
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const fontDir = process.argv[2];
if (!fontDir) {
  console.error("usage: node scripts/build_brand_assets.js <directory of Inter .woff2 files>");
  process.exit(2);
}

const root = path.resolve(__dirname, "..");
const img = (name) => path.join(root, "assets/img", name);
const mark = fs.readFileSync(img("logo-mark.svg"), "utf8");
// The mark without its square padding, for layouts that set their own spacing.
const tightMark = mark.replace(/viewBox="[^"]*"/, 'viewBox="322 318 1332 1273"');

const favicon = fs.readFileSync(img("favicon.svg"), "utf8");

const fontFaces = [600, 700].flatMap((weight) => [["latin-ext", "U+0100-02FF"], ["latin", "U+0000-00FF, U+0152-0153, U+2010-2027"]].map(([subset, range]) => {
  const data = fs.readFileSync(path.join(fontDir, `inter-${subset}-${weight}-normal.woff2`)).toString("base64");
  return `@font-face{font-family:Inter;font-weight:${weight};unicode-range:${range};src:url(data:font/woff2;base64,${data}) format("woff2")}`;
})).join("\n");

const cards = [
  ["social-preview", "Responsible AI for surveys, censuses and administrative data", "Independent, bilingual analysis"],
  ["social-preview-fr", "L’IA responsable pour les enquêtes, les recensements et les données administratives", "Veille indépendante et bilingue"],
  ["social-preview-weekly-monitor", "Weekly Monitor", "New AI tools, methods and governance for official statistics"],
  ["social-preview-weekly-monitor-fr", "Veille hebdomadaire", "Outils, méthodes et gouvernance de l’IA pour la statistique officielle"],
  ["social-preview-ai-tools-tracker", "AI tools tracker", "Documented uses of AI by statistical agencies"],
  ["social-preview-ai-tools-tracker-fr", "Suivi des outils d’IA", "Les usages documentés de l’IA par les organismes statistiques"],
  ["social-preview-censuses-surveys-watch", "Censuses & Surveys Watch", "How countries design, conduct and modernise data collection"],
  ["social-preview-censuses-surveys-watch-fr", "Veille sur les recensements et enquêtes", "Comment les pays conçoivent, réalisent et modernisent la collecte"],
  ["social-preview-perspectives", "Perspectives", "Critical reflections on AI and the future of official statistics"],
  ["social-preview-perspectives-fr", "Perspectives", "Réflexions critiques sur l’IA et l’avenir de la statistique officielle"],
];

const escape = (text) => text.replace(/&/g, "&amp;");
const cardHtml = (title, text, french) => `<style>${fontFaces}
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;background:#faf9f9;color:#0f2a4a;font-family:Inter;display:grid;grid-template-columns:600px 1fr;gap:50px;align-items:center;padding:0 64px 12px 72px;border-bottom:12px solid #0d9488}
.brand{font-weight:700;font-size:25px;letter-spacing:.02em;margin-bottom:40px}
.brand b,.site{color:#0f7d71}
h1{font-weight:700;font-size:${title.length > 50 ? 42 : title.length > 30 ? 52 : 64}px;line-height:1.14;letter-spacing:-.015em}
p{font-weight:600;font-size:28px;line-height:1.4;margin-top:24px;color:#3c5069}
.site{font-weight:700;font-size:25px;margin-top:44px}
svg{width:100%;display:block}</style>
<div><div class="brand">${french ? "<b>IA</b> POUR LA STATISTIQUE OFFICIELLE" : "<b>AI</b> FOR OFFICIAL STATISTICS"}</div><h1>${escape(title)}</h1><p>${escape(text)}</p><div class="site">aiforstats.org</div></div>
<div>${tightMark}</div>`;

/* PNG-in-ICO container (supported by every browser that still asks for .ico). */
function ico(images) {
  const head = Buffer.alloc(6 + 16 * images.length);
  head.writeUInt16LE(1, 2);
  head.writeUInt16LE(images.length, 4);
  let offset = head.length;
  images.forEach(({ size, png }, i) => {
    const at = 6 + 16 * i;
    head.writeUInt8(size, at);
    head.writeUInt8(size, at + 1);
    head.writeUInt16LE(1, at + 4);
    head.writeUInt16LE(32, at + 6);
    head.writeUInt32LE(png.length, at + 8);
    head.writeUInt32LE(offset, at + 12);
    offset += png.length;
  });
  return Buffer.concat([head, ...images.map(({ png }) => png)]);
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const shoot = async (html, width, height, transparent = false) => {
    await page.setViewportSize({ width, height });
    await page.setContent(`<!DOCTYPE html><meta charset="utf-8">${html}`);
    await page.evaluate(() => document.fonts.ready);
    return page.screenshot({ omitBackground: transparent });
  };
  const square = (size, svg, { background = "transparent", pad = 0 } = {}) => shoot(
    `<style>body{margin:0;background:${background};height:100vh;display:grid;place-items:center}svg{width:${100 - 2 * pad}vw;display:block}</style>${svg}`,
    size, size, background === "transparent");

  const icons = [];
  for (const size of [16, 32, 48]) icons.push({ size, png: await square(size, favicon) });
  fs.writeFileSync(path.join(root, "favicon.ico"), ico(icons));
  fs.writeFileSync(img("apple-touch-icon.png"), await square(180, favicon, { background: "#ffffff", pad: 4 }));
  fs.writeFileSync(img("logo.png"), await square(512, tightMark, { background: "#ffffff", pad: 8 }));
  for (const [name, title, text] of cards) {
    fs.writeFileSync(img(`${name}.png`), await shoot(cardHtml(title, text, name.endsWith("-fr")), 1200, 630));
  }
  await browser.close();
})();
