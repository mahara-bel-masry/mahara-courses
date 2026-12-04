'use strict';
// freeze بيجمد المستوى الأول بس
const cfg = { name: 'app', opts: { debug: false }, list: [1, 2] };
Object.freeze(cfg);
cfg.opts.debug = true;
cfg.list.push(3);
console.log(cfg.opts.debug, cfg.list);
function deep(o) {
  Object.values(o).forEach((v) => { if (typeof v === 'object' && v) deep(v); });
  return Object.freeze(o);
}
deep(cfg);
try { cfg.list.push(4); } catch (e) { console.log(e.constructor.name); }
console.log(Object.isFrozen(cfg.opts));
