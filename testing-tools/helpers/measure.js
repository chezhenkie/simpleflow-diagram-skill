// Collect SVG box, text and connector geometry as JSON for map checks.
// Usage: node testing-tools/helpers/measure.js <page.html|url> [viewport-width] [viewport-height]
// A local path may carry a query string, for example page.html?mode=light.
// Requires Playwright with Chromium. Set BROWSER_PATH to run a specific browser binary.

const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

function toUrl(arg) {
  if (/^(https?|file|data):/.test(arg)) return arg;
  const q = arg.indexOf('?');
  const file = q === -1 ? arg : arg.slice(0, q);
  const search = q === -1 ? '' : arg.slice(q);
  return pathToFileURL(path.resolve(file)).href + search;
}

(async () => {
  const target = process.argv[2];
  if (!target) {
    console.error('usage: node testing-tools/helpers/measure.js <page.html|url> [width] [height]');
    process.exit(1);
  }
  const width = parseInt(process.argv[3], 10) || 1800;
  const height = parseInt(process.argv[4], 10) || 1000;
  const launch = { headless: true };
  if (process.env.BROWSER_PATH) launch.executablePath = process.env.BROWSER_PATH;
  const browser = await chromium.launch(launch);
  const page = await browser.newPage({ viewport: { width: width, height: height } });
  await page.goto(toUrl(target));
  await page.waitForTimeout(300);
  const data = await page.evaluate(() => {
    const out = { tags: [], texts: [], boxes: [], connectors: [], page: {} };
    const svgs = Array.from(document.querySelectorAll('main svg'));
    out.page = { scrollW: document.documentElement.scrollWidth, scrollH: document.documentElement.scrollHeight };
    svgs.forEach((svg, si) => {
      const sb = svg.getBoundingClientRect();
      const vb = svg.viewBox.baseVal;
      const scale = sb.width / vb.width;
      out.page['svg' + si] = { x: sb.x, y: sb.y + window.scrollY, w: sb.width, h: sb.height, scale: scale };
      const toSvg = (r) => ({
        x: Math.round(((r.left - sb.left) / scale) * 10) / 10,
        y: Math.round(((r.top - sb.top) / scale) * 10) / 10,
        w: Math.round((r.width / scale) * 10) / 10,
        h: Math.round((r.height / scale) * 10) / 10
      });
      svg.querySelectorAll('rect.card, rect.focus, rect.tag').forEach((c) => {
        const b = toSvg(c.getBoundingClientRect());
        out.boxes.push({ svg: si, cls: c.getAttribute('class'), ...b });
      });
      svg.querySelectorAll('text').forEach((t) => {
        const r = toSvg(t.getBoundingClientRect());
        out.texts.push({ svg: si, cls: t.getAttribute('class'), text: t.textContent, anchor: t.getAttribute('text-anchor') || 'start',
          x: parseFloat(t.getAttribute('x')), y: parseFloat(t.getAttribute('y')), bx: r.x, by: r.y, bw: r.w, bh: r.h });
      });
      svg.querySelectorAll('line.arrow, line.arrow-a, line.dash, line.loop, path.arrow, path.arrow-a, path.dash, path.loop').forEach((el) => {
        out.connectors.push({ svg: si, tag: el.tagName, cls: el.getAttribute('class'), d: el.getAttribute('d') || '',
          x1: el.getAttribute('x1'), y1: el.getAttribute('y1'), x2: el.getAttribute('x2'), y2: el.getAttribute('y2'),
          marker: el.getAttribute('marker-end') || '' });
      });
    });
    return out;
  });
  console.log(JSON.stringify(data));
  await browser.close();
})();
