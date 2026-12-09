'use strict';
const fs = require('fs');
const path = require('path');
const c = require('./crp.cjs');
const html = c.readHtml();
const list = c.resources(html);
const s = c.summarize(list, html);
let rules = 0;
for (const r of s.css) rules = rules + c.countRules(fs.readFileSync(path.join(c.DIR, r.file), 'utf8'));
let fns = 0;
let jsBytes = 0;
for (const r of s.js) {
  const src = fs.readFileSync(path.join(c.DIR, r.file), 'utf8');
  fns = fns + c.countFunctions(src);
  jsBytes = jsBytes + Buffer.byteLength(src);
}
let cssBytes = 0;
for (const r of s.css) cssBytes = cssBytes + c.bytes(r.file);
console.log('css_rules=' + rules);
console.log('js_functions=' + fns);
console.log('css_bytes=' + cssBytes);
console.log('js_bytes=' + jsBytes);
console.log('total_blocking_bytes=' + (cssBytes + jsBytes));
console.log('rules_per_css_file=' + Math.round(rules / s.css.length));
