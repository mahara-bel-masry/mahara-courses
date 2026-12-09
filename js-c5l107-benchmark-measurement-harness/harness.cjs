'use strict';
// Measurement harness: warmup, repeats, inner loop, and a few stats.
function nowNs() { return process.hrtime.bigint(); }

function timeOnce(fn, inner) {
  const start = nowNs();
  let sink = 0;
  for (let i = 0; i < inner; i = i + 1) sink = sink + fn();
  const end = nowNs();
  return { us: Number(end - start) / 1000, sink };
}

function measure(fn, opts) {
  const warmup = opts.warmup;
  const repeats = opts.repeats;
  const inner = opts.inner;
  let sink = 0;
  for (let w = 0; w < warmup; w = w + 1) sink = sink + timeOnce(fn, inner).sink;
  const samples = [];
  for (let r = 0; r < repeats; r = r + 1) {
    const t = timeOnce(fn, inner);
    sink = sink + t.sink;
    samples.push(t.us);
  }
  return { samples, sink, warmup, repeats, inner };
}

function stats(samples) {
  const sorted = samples.slice().sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  const median = sorted.length % 2 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
  const min = sorted[0];
  const max = sorted[sorted.length - 1];
  const spreadPct = Math.round(((max - min) / median) * 100);
  return { min, median, max, spreadPct };
}

module.exports = { measure, stats, timeOnce };
