'use strict';
// Critical rendering path analyzer: reads the page, extracts the blocking
// chain in document order, and measures real parse cost of each resource.
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const DIR = path.join(__dirname, 'page');

function readHtml() {
  return fs.readFileSync(path.join(DIR, 'index.html'), 'utf8');
}

function resources(html) {
  const out = [];
  const link = /<link[^>]+rel="stylesheet"[^>]+href="([^"]+)"/g;
  const script = /<script[^>]*src="([^"]+)"[^>]*>/g;
  const marks = [];
  let m;
  while ((m = link.exec(html)) !== null) marks.push({ at: m.index, kind: 'css', file: m[1], defer: false });
  while ((m = script.exec(html)) !== null) marks.push({ at: m.index, kind: 'js', file: m[1], defer: /\bdefer\b/.test(m[0]) });
  marks.sort((a, b) => a.at - b.at);
  for (const k of marks) out.push(k);
  return out;
}

function countRules(css) {
  const stripped = css.replace(/\/\*[\s\S]*?\*\//g, '');
  return (stripped.match(/\{/g) || []).length;
}

function countFunctions(src) {
  return (src.match(/function\s+[A-Za-z_$][\w$]*\s*\(/g) || []).length;
}

function chain(list) {
  return ['html'].concat(list.map((r) => r.file)).join('>');
}

function summarize(list, html) {
  const css = list.filter((r) => r.kind === 'css');
  const js = list.filter((r) => r.kind === 'js');
  const blocking = js.filter((r) => !r.defer);
  const deferred = js.filter((r) => r.defer);
  return { html, css, js, blocking, deferred };
}

function bytes(file) {
  return fs.statSync(path.join(DIR, file)).size;
}

function timeExec(src, inner) {
  const start = process.hrtime.bigint();
  for (let i = 0; i < inner; i = i + 1) {
    vm.runInNewContext(src, { sink: 0 });
  }
  return Number(process.hrtime.bigint() - start) / 1000;
}

function median(xs) {
  const s = xs.slice().sort((a, b) => a - b);
  return s[Math.floor(s.length / 2)];
}

module.exports = { DIR, readHtml, resources, countRules, countFunctions, chain, summarize, bytes, timeExec, median };
