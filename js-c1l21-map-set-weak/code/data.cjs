'use strict';
// عشر أرقام فيها تكرار، وسبع مفاتيح، وأربع بنى: ماب وسيت وويك ماب وويك سيت
const NUMS = [4, 7, 4, 9, 2, 7, 5, 9, 3, 6];
const UNIQ = [4, 7, 9, 2, 5, 3, 6];
const KEYS = UNIQ.map(function (id) { return { id: id }; });
const STRUCTS = ['map', 'set', 'weakmap', 'weakset'];
const MEASURES = ['add', 'hit', 'del', 'size', 'iter'];

const VALUES = { map: NUMS, set: NUMS, weakmap: KEYS, weakset: KEYS };
const LOOK = { map: UNIQ, set: UNIQ, weakmap: KEYS, weakset: KEYS };
const DEL = { map: UNIQ.slice(0, 3), set: UNIQ.slice(0, 3), weakmap: KEYS.slice(0, 3), weakset: KEYS.slice(0, 3) };

function fresh(name) {
  if (name === 'map') return new Map();
  if (name === 'set') return new Set();
  if (name === 'weakmap') return new WeakMap();
  return new WeakSet();
}

function adapter(name) {
  const box = fresh(name);
  return {
    name: name,
    add: function (k) { if (name === 'map' || name === 'weakmap') { box.set(k, k); return box; } return box.add(k); },
    has: function (k) { return box.has(k); },
    del: function (k) { return box.delete(k); },
    size: function () { return ('size' in box) ? box.size : 'NA'; },
    iterable: function () { return typeof box[Symbol.iterator] === 'function'; }
  };
}

function fill(st) {
  let accepted = 0;
  let threw = false;
  for (const v of VALUES[st.name]) {
    st.touches += 1;
    try { st.add(v); accepted += 1; } catch (e) { threw = true; }
  }
  return { accepted: accepted, threw: threw };
}

function lookups(st) {
  let hits = 0;
  for (const q of LOOK[st.name]) {
    st.touches += 1;
    if (st.has(q)) hits += 1;
  }
  return hits;
}

function deletes(st) {
  let gone = 0;
  for (const q of DEL[st.name]) {
    st.touches += 1;
    if (st.del(q)) gone += 1;
  }
  return gone;
}

// مفتاح رقم على بنية جديدة: بيتقبل ولا بيترفض
function numberKey(name) {
  const box = fresh(name);
  try {
    if (name === 'map' || name === 'weakmap') box.set(1, 1); else box.add(1);
    return 'accepted';
  } catch (e) {
    return 'throws';
  }
}

// بحث خطي على المصفوفة: كل مقارنة بتتعد
function scan(arr, q) {
  let steps = 0;
  for (let i = 0; i < arr.length; i += 1) {
    steps += 1;
    if (arr[i] === q) return { found: true, steps: steps };
  }
  return { found: false, steps: steps };
}

function scanAll() {
  let steps = 0;
  let found = 0;
  for (const q of UNIQ) {
    const r = scan(NUMS, q);
    steps += r.steps;
    if (r.found) found += 1;
  }
  return { steps: steps, found: found };
}

module.exports = {
  NUMS: NUMS, UNIQ: UNIQ, KEYS: KEYS, STRUCTS: STRUCTS, MEASURES: MEASURES,
  VALUES: VALUES, LOOK: LOOK, DEL: DEL,
  adapter: adapter, fill: fill, lookups: lookups, deletes: deletes,
  numberKey: numberKey, scan: scan, scanAll: scanAll
};
