'use strict';
// مجموعة واحدة، خمس عمليات، وأربع طرق للكتابة: قبل وبعد
const ITEMS = [3, 8, 1, 6, 5, 9, 2, 7, 4, 10];
const OPS = ['firstTwoDoubled', 'evensAll', 'afterThree', 'totalSum', 'countBig'];
const MODES = ['M1', 'M2', 'M3', 'M4'];

function syncSource(st) {
  function* g() {
    for (const v of ITEMS) { st.pulls += 1; yield v; }
  }
  return g();
}

async function* asyncSource(st) {
  for (const v of ITEMS) { st.pulls += 1; yield v; }
}

// قبل: حلقة يدوية على نسخة من المصفوفة
function manual(op, st) {
  const arr = [...syncSource(st)];
  const out = [];
  let acc = 0;
  if (op === 'firstTwoDoubled') { for (const v of arr) { out.push(v * 2); if (out.length === 2) break; } return out; }
  if (op === 'evensAll') { for (const v of arr) { if (v % 2 === 0) out.push(v); } return out; }
  if (op === 'afterThree') { for (let k = 3; k < arr.length; k += 1) { out.push(arr[k]); } return out; }
  if (op === 'totalSum') { for (const v of arr) { acc += v; } return [acc]; }
  if (op === 'countBig') { for (const v of arr) { if (v > 4) acc += 1; } return [acc]; }
}

// بعد: سلسلة مساعدات على المكرر نفسه
function lazy(op, st) {
  const src = syncSource(st);
  if (op === 'firstTwoDoubled') return src.map(function (v) { return v * 2; }).take(2).toArray();
  if (op === 'evensAll') return src.filter(function (v) { return v % 2 === 0; }).toArray();
  if (op === 'afterThree') return src.drop(3).toArray();
  if (op === 'totalSum') return [src.reduce(function (a, b) { return a + b; }, 0)];
  if (op === 'countBig') return [src.filter(function (v) { return v > 4; }).reduce(function (a) { return a + 1; }, 0)];
}

// بعد مع تجهيز كامل: نفس المساعدات على مصفوفة جاهزة
function eager(op, st) {
  const arr = [...syncSource(st)];
  if (op === 'firstTwoDoubled') return arr.map(function (v) { return v * 2; }).slice(0, 2);
  if (op === 'evensAll') return arr.filter(function (v) { return v % 2 === 0; });
  if (op === 'afterThree') return arr.slice(3);
  if (op === 'totalSum') return [arr.reduce(function (a, b) { return a + b; }, 0)];
  if (op === 'countBig') return [arr.filter(function (v) { return v > 4; }).reduce(function (a) { return a + 1; }, 0)];
}

// المسار غير المتزامن: fromAsync بيجمع الأول
async function asyncRun(op, st) {
  const arr = await Array.fromAsync(asyncSource(st));
  if (op === 'firstTwoDoubled') return arr.map(function (v) { return v * 2; }).slice(0, 2);
  if (op === 'evensAll') return arr.filter(function (v) { return v % 2 === 0; });
  if (op === 'afterThree') return arr.slice(3);
  if (op === 'totalSum') return [arr.reduce(function (a, b) { return a + b; }, 0)];
  if (op === 'countBig') return [arr.filter(function (v) { return v > 4; }).reduce(function (a) { return a + 1; }, 0)];
}

const REF = {};
(function buildRef() {
  for (const op of OPS) { REF[op] = manual(op, { pulls: 0 }); }
})();

module.exports = { ITEMS: ITEMS, OPS: OPS, MODES: MODES, REF: REF, syncSource: syncSource, asyncSource: asyncSource, manual: manual, lazy: lazy, eager: eager, asyncRun: asyncRun };
