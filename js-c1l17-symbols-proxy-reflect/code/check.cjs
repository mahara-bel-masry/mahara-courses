'use strict';
const { HIDDEN, LOCKED, CONFIGS, OPS } = require('./data.cjs');
function build(config) {
  const log = { reads: [], writes: [], has: [] };
  const target = { name: 'المستخدم', level: 1 };
  if (config.define === 'string') Object.defineProperty(target, 'hidden', { value: 'داخلي', enumerable: true });
  else if (config.define !== false) Object.defineProperty(target, HIDDEN, { value: 'داخلي', enumerable: false });
  if (!config.proxy) return { obj: target, log, target };
  const handler = {};
  if (config.read) handler.get = (t, k, r) => { log.reads.push(String(k)); return Reflect.get(t, k, r); };
  if (config.write) handler.set = (t, k, v, r) => { log.writes.push(String(k)); if (config.lock && k === LOCKED) return false; return Reflect.set(t, k, v, r); };
  if (config.has) handler.has = (t, k) => { log.has.push(String(k)); return Reflect.has(t, k); };
  return { obj: new Proxy(target, handler), log, target };
}
function run(config, op) {
  const { obj, log, target } = build(config);
  let value = null;
  let ok = true;
  if (op.kind === 'read') { value = obj[op.key]; }
  else if (op.kind === 'write') { ok = Reflect.set(obj, op.key, op.value); }
  else if (op.kind === 'has') { value = op.key in obj; }
  return { value, ok, log, target };
}
const TESTS = [
  { name: 'الرمز مابيظهرش في المفاتيح', fn: (c) => { const r = run(c, OPS[0]); return Object.keys(r.target).length === 2; } },
  { name: 'الرمز بيتقرا بالرمز', fn: (c) => { const r = run(c, OPS[1]); return r.value === 'داخلي'; } },
  { name: 'البروكسي بيسجل القراءة', fn: (c) => { const r = run(c, OPS[0]); return r.log.reads.length > 0; } },
  { name: 'البروكسي بيسجل الكتابة', fn: (c) => { const r = run(c, OPS[2]); return r.log.writes.length > 0; } },
  { name: 'الحماية بترفض المقفول', fn: (c) => { const r = run(c, OPS[3]); return r.ok === false; } },
  { name: 'الفحص بيسجل', fn: (c) => { const r = run(c, OPS[4]); return r.log.has.length > 0; } },
];
function passCount(config) { return TESTS.filter((t) => t.fn(config)).length; }
module.exports = { build, run, TESTS, passCount, CONFIGS, OPS };
