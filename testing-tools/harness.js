'use strict';
var fs = require('fs');
var path = require('path');

function El(attrs) {
  var el = {
    attrs: Object.assign({}, attrs || {}),
    classes: {},
    handlers: {},
    children: [],
    style: {
      props: {},
      setProperty: function (k, v) { this.props[k] = String(v); }
    },
    textContent: '',
    className: '',
    innerHTML: '',
    setAttribute: function (k, v) { el.attrs[k] = String(v); },
    getAttribute: function (k) { return k in el.attrs ? el.attrs[k] : null; },
    addEventListener: function (k, fn) { el.handlers[k] = fn; },
    appendChild: function (child) { el.children.push(child); },
    focus: function () { el.focused = true; },
    click: function () {
      if (el.handlers.click) el.handlers.click({ stopPropagation: function () {}, target: el });
    },
    classList: {
      add: function (n) { el.classes[n] = true; },
      remove: function (n) { delete el.classes[n]; },
      toggle: function (n, on) { el.classes[n] = !!on; },
      contains: function (n) { return !!el.classes[n]; }
    }
  };
  return el;
}

function makeContext(osDark, search, backLen) {
  var root = El({});
  var meta = El({ content: 'light dark' });
  var mode = El({ 'aria-checked': 'true' });
  var back = El({});
  back.disabled = true;
  var bri = El({});
  bri.value = '0';
  var sat = El({});
  sat.value = '0';
  var weight = El({});
  weight.value = '400';
  var size = El({});
  size.value = '16';
  var briOut = El({});
  var satOut = El({});
  var weightOut = El({});
  var sizeOut = El({});
  var themeBtn = El({ 'aria-expanded': 'false' });
  var themeMenu = El({});
  var printIco = El({}); printIco.className = 'menu-ico';
  var printLabel = El({}); printLabel.textContent = 'print friendly';
  var print = El({ role: 'menuitemradio', 'data-mode': 'light', 'data-name': 'print', 'aria-checked': 'false' });
  print.appendChild(printIco); print.appendChild(printLabel);
  var sep = El({ role: 'separator' });
  themeMenu.children.push(print, sep);
  var adjustBtn = El({ 'aria-expanded': 'false' });
  var adjustPanel = El({});
  mode.classes.on = true;
  var byId = {
    back: back, mode: mode, brightness: bri, saturation: sat,
    'mock-weight': weight, 'mock-size': size,
    'brightness-value': briOut, 'saturation-value': satOut,
    'mock-weight-val': weightOut, 'mock-size-val': sizeOut,
    'theme-btn': themeBtn, 'theme-menu': themeMenu, print: print,
    'adjust-btn': adjustBtn, 'adjust-panel': adjustPanel
  };
  var mq = {
    matches: osDark,
    handlers: {},
    addEventListener: function (k, fn) { this.handlers[k] = fn; },
    addListener: function (fn) { this.handlers.change = fn; },
    set: function (v) {
      this.matches = v;
      if (this.handlers.change) this.handlers.change({ matches: v });
    }
  };
  var link = El({ href: 'other-page.html' });
  var docLink = El({ href: 'notes.md' });
  var document = {
    documentElement: root,
    handlers: {},
    getElementById: function (id) { return byId[id] || null; },
    createElement: function () { return El({}); },
    querySelector: function (sel) { return sel === 'meta[name="color-scheme"]' ? meta : null; },
    querySelectorAll: function () { return [link, docLink]; },
    addEventListener: function (k, fn) { document.handlers[k] = fn; }
  };
  var history = {
    length: backLen === undefined ? 1 : backLen,
    backCalled: false,
    url: '',
    back: function () { history.backCalled = true; },
    replaceState: function (state, title, url) { history.url = url; }
  };
  var window = {
    matchMedia: function () { return mq; },
    location: { search: search || '', hash: '', protocol: 'http:' },
    history: history,
    handlers: {},
    addEventListener: function (k, fn) { window.handlers[k] = fn; }
  };
  return {
    root: root, meta: meta, mode: mode, back: back,
    themeBtn: themeBtn, themeMenu: themeMenu, print: print,
    adjustBtn: adjustBtn, adjustPanel: adjustPanel,
    bri: bri, sat: sat, weight: weight, size: size,
    briOut: briOut, satOut: satOut, weightOut: weightOut, sizeOut: sizeOut,
    mq: mq, document: document, window: window, link: link, docLink: docLink,
    bg: function () { return root.style.props['--page-bg']; },
    prop: function (k) { return root.style.props[k]; }
  };
}

function pageScripts() {
  var html = fs.readFileSync(path.join(__dirname, '..', 'agent-skill', 'demo.html'), 'utf8');
  var out = [], re = /<script>([\s\S]*?)<\/script>/g, m;
  while ((m = re.exec(html))) out.push(m[1]);
  if (out.length !== 2) throw new Error('expected two inline scripts, found ' + out.length);
  return out;
}

var code = pageScripts().join('\n');

function run(ctx) {
  global.window = ctx.window;
  global.document = ctx.document;
  (0, eval)(code);
}

var failures = 0;
function ok(value, label) {
  if (!value) {
    failures++;
    console.log('FAIL ' + label);
  }
}

function rows(menu) {
  return menu.children.filter(function (c) { return c.getAttribute('role') === 'menuitemradio'; });
}
function names(menu) {
  return rows(menu).map(function (r) {
    var label = r.children.filter(function (c) { return c.className !== 'menu-ico'; })[0];
    return label ? label.textContent : '';
  }).join(',');
}
function row(menu, mode, name) {
  return rows(menu).filter(function (r) {
    return r.getAttribute('data-mode') === mode && r.getAttribute('data-name') === name;
  })[0];
}

var DARK = 'harbor,github,solarized,oledblack,ayu';
var LIGHT = 'vercel,tokyonight,cursor,orng';

var c = makeContext(false);
run(c);
ok(c.root.getAttribute('data-theme') === 'light', 'initial light theme');
ok(c.meta.getAttribute('content') === 'light', 'boot narrows color-scheme meta to light');
ok(c.mode.getAttribute('aria-checked') === 'true', 'initial light aria');
ok(c.mode.classList.contains('on') === true, 'initial light thumb');
ok(c.bg() === '#E1E2E7', 'initial vercel background');
ok(names(c.themeMenu) === 'print friendly,' + DARK + ',' + LIGHT, 'theme menu rows');
ok(c.themeMenu.children.filter(function (x) { return x.getAttribute('role') === 'separator'; }).length === 2,
   'two menu separators');
ok(row(c.themeMenu, 'light', 'vercel').getAttribute('aria-checked') === 'true', 'vercel checked in light');
ok(row(c.themeMenu, 'dark', 'harbor').getAttribute('aria-checked') === 'false', 'dark pick unchecked in light');
ok(c.print.getAttribute('aria-checked') === 'false', 'print unchecked by default');
ok(c.link.getAttribute('href') === 'other-page.html?mode=light&dark=harbor&light=vercel&bold=400&size=16&via=1',
   'link carries initial state');
ok(c.docLink.getAttribute('href') === 'notes.md', 'non-page links untouched');
ok(c.prop('--mock-weight') === '400' && c.prop('--mock-weight-strong') === '600'
   && c.prop('--mock-scale') === '1', 'default typography vars');
ok(c.back.disabled === true, 'back disabled with no earlier page');

ok(c.briOut.textContent === '0' && c.satOut.textContent === '0', 'slider readouts start at 0');
c.bri.value = '2';
c.bri.handlers.input();
ok(c.bg() === '#FFFFFF', 'brightness +2 lifts the vercel page to white');
ok(c.briOut.textContent === '2', 'brightness readout follows');
c.bri.value = '9';
c.bri.handlers.input();
ok(c.briOut.textContent === '3' && c.bg() === '#FFFFFF', 'brightness clamps at +3');
c.bri.value = '0';
c.bri.handlers.input();
ok(c.bg() === '#E1E2E7', 'brightness back to the shipped page');
c.sat.value = '3';
c.sat.handlers.input();
ok(c.prop('--accent') !== '#AD720A', 'saturation moves the accent');
ok(c.satOut.textContent === '3', 'saturation readout follows');
c.sat.value = '0';
c.sat.handlers.input();
ok(c.prop('--accent') === '#AD720A', 'saturation back to the shipped accent');

c.mq.set(true);
ok(c.root.getAttribute('data-theme') === 'dark', 'os change to dark');
ok(c.meta.getAttribute('content') === 'dark', 'meta follows os dark');
ok(c.mode.getAttribute('aria-checked') === 'false', 'os dark aria');
ok(c.bg() === '#0C192E', 'os dark uses harbor');
ok(row(c.themeMenu, 'dark', 'harbor').getAttribute('aria-checked') === 'true', 'dark pick marks in dark');
ok(row(c.themeMenu, 'light', 'vercel').getAttribute('aria-checked') === 'false', 'light pick unmarks in dark');
c.mq.set(false);
ok(c.meta.getAttribute('content') === 'light', 'meta follows os light');
ok(c.bg() === '#E1E2E7', 'os back to vercel');

c.themeBtn.click();
ok(c.themeMenu.classList.contains('open') === true, 'theme menu opens');
ok(c.themeBtn.getAttribute('aria-expanded') === 'true', 'theme button expanded');
ok(row(c.themeMenu, 'light', 'vercel').focused === true, 'menu opens on the checked row');
var rws = rows(c.themeMenu);
c.document.activeElement = row(c.themeMenu, 'light', 'vercel');
c.themeMenu.handlers.keydown.call(c.themeMenu, { key: 'ArrowDown', preventDefault: function () {} });
ok(row(c.themeMenu, 'light', 'tokyonight').focused === true, 'arrow down moves one row');
c.document.activeElement = row(c.themeMenu, 'light', 'orng');
c.themeMenu.handlers.keydown.call(c.themeMenu, { key: 'End', preventDefault: function () {} });
ok(c.document.activeElement !== null, 'End keeps a focused row');
ok(row(c.themeMenu, 'light', 'orng').focused === true, 'End moves to the last row');
c.themeMenu.handlers.keydown.call(c.themeMenu, { key: 'Home', preventDefault: function () {} });
ok(c.print.focused === true, 'Home moves to the first row');
c.document.activeElement = row(c.themeMenu, 'light', 'vercel');
c.themeMenu.handlers.keydown.call(c.themeMenu, { key: 'ArrowUp', preventDefault: function () {} });
ok(row(c.themeMenu, 'dark', 'ayu').focused === true, 'arrow up skips the separator');
c.document.handlers.keydown.call(c.document, { key: 'Escape' });
ok(c.themeMenu.classList.contains('open') === false, 'escape closes the menu');
ok(c.themeBtn.focused === true, 'escape returns focus to the theme button');

c.themeBtn.click();
row(c.themeMenu, 'dark', 'harbor').click();
ok(c.root.getAttribute('data-theme') === 'dark', 'pick harbor switches to dark');
ok(c.meta.getAttribute('content') === 'dark', 'meta follows manual dark pick');
ok(c.bg() === '#0C192E', 'harbor background applied');
ok(row(c.themeMenu, 'dark', 'harbor').getAttribute('aria-checked') === 'true', 'harbor marked');
ok(row(c.themeMenu, 'dark', 'ayu').getAttribute('aria-checked') === 'false', 'ayu unmarked');
ok(c.themeMenu.classList.contains('open') === false, 'menu closes after pick');
ok(c.themeBtn.getAttribute('aria-expanded') === 'false', 'button collapsed after pick');
ok(c.themeBtn.focused === true, 'focus returns to the theme button after pick');
ok(c.window.history.url === '?mode=dark&dark=harbor&light=vercel&bold=400&size=16',
   'theme pick rewrites the history entry');

c.mode.click();
ok(c.meta.getAttribute('content') === 'light', 'meta follows mode switch to light');
ok(c.bg() === '#E1E2E7', 'mode switch returns to vercel');
ok(c.window.history.url === '?mode=light&dark=harbor&light=vercel&bold=400&size=16',
   'mode change rewrites the history entry');
row(c.themeMenu, 'light', 'tokyonight').click();
ok(c.prop('--line') === '#6B7280', 'tokyonight light line applied');
ok(c.link.getAttribute('href') === 'other-page.html?mode=light&dark=harbor&light=tokyonight&bold=400&size=16&via=1',
   'link follows a theme pick');
ok(c.window.history.url === '?mode=light&dark=harbor&light=tokyonight&bold=400&size=16',
   'theme pick rewrites the history entry with the pick');
c.mode.click();
ok(c.bg() === '#0C192E', 'harbor remembered across mode switch');
ok(c.window.history.url === '?mode=dark&dark=harbor&light=tokyonight&bold=400&size=16',
   'mode change from a pick rewrites the entry');
c.mq.set(true);
c.mq.set(false);
ok(c.root.getAttribute('data-theme') === 'dark', 'os ignored after manual toggle');

c.print.click();
ok(c.root.getAttribute('data-theme') === 'light', 'print friendly switches to light');
ok(c.bg() === '#FFFFFF' && c.prop('--card') === '#FFFFFF', 'print theme white page and card');
ok(c.prop('--page-ink') === '#000000' && c.prop('--accent') === '#000000', 'print theme black ink');
ok(c.prop('--page-muted') === '#333333' && c.prop('--page-line') === '#9A9A9A', 'print theme muted and line');
ok(c.print.getAttribute('aria-checked') === 'true', 'print row checked');
ok(row(c.themeMenu, 'light', 'vercel').getAttribute('aria-checked') === 'false', 'vercel unchecked in print');
ok(c.prop('--thumb') === '#CBCBCB' && c.prop('--thumb-line') === '#888888', 'print uses light thumb');
c.bri.value = '-1';
c.bri.handlers.input();
ok(c.prop('--page-bg') !== '#FFFFFF', 'print theme adjusts with the sliders');
c.bri.value = '0';
c.bri.handlers.input();
ok(c.bg() === '#FFFFFF' && c.prop('--accent') === '#000000', 'print theme back at zero steps');
c.mode.click();
ok(c.root.getAttribute('data-theme') === 'dark', 'mode switch leaves the print light pick');
ok(c.prop('--page-bg') === '#0C192E', 'dark keeps harbor after print');
c.mode.click();
ok(c.bg() === '#FFFFFF', 'light remembers print friendly');

c.adjustBtn.click();
ok(c.adjustPanel.classList.contains('open') === true, 'adjust panel opens');
ok(c.adjustBtn.getAttribute('aria-expanded') === 'true', 'adjust button expanded');
c.themeBtn.click();
ok(c.themeMenu.classList.contains('open') === true, 'theme menu opens');
ok(c.adjustPanel.classList.contains('open') === false, 'opening the theme menu closes the adjust panel');
c.adjustBtn.click();
ok(c.adjustPanel.classList.contains('open') === true, 'adjust opens from theme open');
ok(c.themeMenu.classList.contains('open') === false, 'opening adjust closes the theme menu');
c.document.handlers.keydown.call(c.document, { key: 'Escape' });
ok(c.adjustPanel.classList.contains('open') === false, 'escape closes the adjust panel');
ok(c.adjustBtn.focused === true, 'escape returns focus to adjust');
var outside = { closest: function () { return null; } };
c.adjustBtn.click();
c.document.handlers.click.call(c.document, { target: outside });
ok(c.adjustPanel.classList.contains('open') === false, 'outside click closes adjust');
c.themeBtn.click();
c.document.handlers.click.call(c.document, { target: outside });
ok(c.themeMenu.classList.contains('open') === false, 'outside click closes theme menu');

// Typography controls: bold and size rewrite history, keep OS following, and travel in links.
var t = makeContext(false);
run(t);
t.weight.value = '600';
t.weight.handlers.input();
ok(t.prop('--mock-weight') === '600' && t.prop('--mock-weight-strong') === '800', 'bold slider sets weights');
ok(t.weightOut.textContent === '600', 'bold readout follows');
ok(t.window.history.url === '?mode=light&dark=harbor&light=vercel&bold=600&size=16', 'bold writes the history entry');
ok(t.link.getAttribute('href') === 'other-page.html?mode=light&dark=harbor&light=vercel&bold=600&size=16&via=1',
   'bold travels in links');
t.size.value = '18.5';
t.size.handlers.input();
ok(t.prop('--mock-scale') === String(18.5 / 16), 'size slider sets the scale');
ok(t.sizeOut.textContent === '18.50', 'size readout shows two decimals');
ok(t.link.getAttribute('href') === 'other-page.html?mode=light&dark=harbor&light=vercel&bold=600&size=18.5&via=1',
   'size travels in links');
t.mq.set(true);
ok(t.root.getAttribute('data-theme') === 'dark', 'os still follows after bold and size');
t.weight.value = '999';
t.weight.handlers.input();
ok(t.prop('--mock-weight') === '400' && t.prop('--mock-weight-strong') === '600',
   'invalid bold falls back to 400 in the engine');

var b = makeContext(false, '', 2);
run(b);
ok(b.back.disabled === false, 'back enabled with an earlier page');
b.back.click();
ok(b.window.history.backCalled === true, 'back calls browser history');

var n = makeContext(false, '?mode=light&dark=harbor&light=vercel&via=1', 2);
n.window.navigation = { canGoBack: false };
n.window.location.protocol = 'file:';
run(n);
ok(n.back.disabled === false, 'back enabled by the marker on a local file');
ok(n.back.title === 'Go back', 'marker title follows the state');

var nl = makeContext(false, '?mode=light&dark=harbor&light=vercel&via=1', 1);
nl.window.navigation = { canGoBack: false };
nl.window.location.protocol = 'file:';
run(nl);
ok(nl.back.disabled === true, 'marker ignored in a new tab');

var na = makeContext(false, '', 1);
na.window.navigation = { canGoBack: true };
run(na);
ok(na.back.disabled === false, 'navigation api reports a back entry');

var nx = makeContext(false, '?mode=light&dark=harbor&light=vercel&via=1', 2);
nx.window.navigation = { canGoBack: false };
run(nx);
ok(nx.back.disabled === true, 'marker ignored outside a local file');

var f = makeContext(false, '', 2);
run(f);
ok(f.back.disabled === false, 'history length is the fallback without the navigation api');

var s = makeContext(false, '', 1);
run(s);
ok(s.back.disabled === true, 'back disabled before an entry arrives');
s.window.history.length = 2;
s.window.handlers.pageshow();
ok(s.back.disabled === false, 'back rechecks when the page is shown');
ok(s.back.title === 'Go back', 'back title follows the state');

var d = makeContext(true);
run(d);
ok(d.root.getAttribute('data-theme') === 'dark', 'initial os dark theme');
ok(d.bg() === '#0C192E', 'initial os dark harbor');
ok(d.mode.getAttribute('aria-checked') === 'false', 'initial os dark aria');
d.mq.set(false);
ok(d.root.getAttribute('data-theme') === 'light', 'os follow before manual');
ok(d.bg() === '#E1E2E7', 'os light vercel');

var g = makeContext(false);
run(g);
row(g.themeMenu, 'light', 'tokyonight').click();
ok(g.root.getAttribute('data-theme') === 'light', 'theme pick stays light');
ok(g.prop('--line') === '#6B7280', 'tokyonight line after pick');
g.mq.set(true);
ok(g.root.getAttribute('data-theme') === 'light', 'theme pick stops os follow');
ok(g.prop('--line') === '#6B7280', 'theme pick survives os change');

var p = makeContext(false, '?mode=dark&dark=ayu&light=cursor&bold=600&size=18&via=1');
p.window.location.protocol = 'http:';
run(p);
ok(p.root.getAttribute('data-theme') === 'dark', 'link mode read on load');
ok(p.bg() === '#0B0E14', 'link dark pick applied');
ok(row(p.themeMenu, 'dark', 'ayu').getAttribute('aria-checked') === 'true', 'link dark pick marked');
ok(row(p.themeMenu, 'light', 'cursor').getAttribute('aria-checked') === 'false', 'inactive mode pick unmarked');
ok(p.prop('--mock-weight') === '600' && p.prop('--mock-weight-strong') === '800', 'link bold applied');
ok(p.prop('--mock-scale') === String(18 / 16), 'link size applied');
ok(p.weightOut.textContent === '600' && p.sizeOut.textContent === '18.00', 'link typography readouts');
ok(p.link.getAttribute('href') === 'other-page.html?mode=dark&dark=ayu&light=cursor&bold=600&size=18&via=1',
   'link state carried onward');
ok(p.window.history.url === '?mode=dark&dark=ayu&light=cursor&bold=600&size=18&via=1',
   'initial link state stays in the history entry with the marker');
p.mq.set(false);
ok(p.root.getAttribute('data-theme') === 'dark', 'link state survives an os change');
row(p.themeMenu, 'dark', 'harbor').click();
ok(p.window.history.url === '?mode=dark&dark=harbor&light=cursor&bold=600&size=18&via=1',
   'arrival marker survives a theme pick');
ok(row(p.themeMenu, 'light', 'cursor').getAttribute('aria-checked') === 'false',
   'inactive light pick stays unmarked');

var inv = makeContext(false, '?mode=light&dark=constructor&light=print&bold=555&size=17.1');
run(inv);
ok(inv.root.getAttribute('data-theme') === 'light', 'invalid query keeps the mode');
ok(inv.bg() === '#FFFFFF', 'print name accepted as a light theme');
ok(inv.print.getAttribute('aria-checked') === 'true', 'print marked from link');
ok(inv.prop('--mock-weight') === '400' && inv.prop('--mock-scale') === '1', 'invalid bold and size ignored');
ok(inv.window.history.url === '?mode=light&dark=harbor&light=print&bold=400&size=16',
   'invalid query fields are dropped from the entry');

var uni = makeContext(false, '?bold=500&size=18');
run(uni);
ok(uni.root.getAttribute('data-theme') === 'light', 'typography-only query starts in os mode');
ok(uni.prop('--mock-weight') === '500', 'typography-only query applies bold');
uni.mq.set(true);
ok(uni.root.getAttribute('data-theme') === 'dark', 'typography-only query keeps os following');
ok(uni.bg() === '#0C192E', 'os dark after typography-only query');
ok(uni.window.history.url === '?mode=dark&dark=harbor&light=vercel&bold=500&size=18',
   'bold change syncs the entry without manual mode');

var junk = makeContext(false, '?foo=bar&dark=constructor');
run(junk);
ok(junk.root.getAttribute('data-theme') === 'light' && junk.bg() === '#E1E2E7', 'unknown fields and names ignored');
ok(junk.window.history.url === '', 'unknown fields do not rewrite the entry');

if (failures) {
  console.log('harness failures: ' + failures);
  process.exit(1);
}
console.log('harness ok');
