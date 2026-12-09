const fs = require('fs');
const path = require('path');
const file = path.join(__dirname, 'events.json');
function load() { return JSON.parse(fs.readFileSync(file, 'utf8')); }
function verdictLcp(ms) { if (ms <= 2500) return 'good'; if (ms <= 4000) return 'needs_improvement'; return 'poor'; }
function verdictCls(milli) { if (milli <= 100) return 'good'; if (milli <= 250) return 'needs_improvement'; return 'poor'; }
function verdictInp(ms) { if (ms <= 200) return 'good'; if (ms <= 500) return 'needs_improvement'; return 'poor'; }
function lcp(data) {
  const list = data.lcp_candidates.slice().sort((a, b) => (b.size_bytes - a.size_bytes) || (a.time_ms - b.time_ms));
  return list[0];
}
function cls(data) {
  let total = 0;
  let worst = null;
  let worstScore = -1;
  for (const s of data.layout_shifts) {
    const score = (s.impact_permille * s.distance_permille) / 1000000;
    total += score;
    if (score > worstScore) { worstScore = score; worst = s; }
  }
  return { milli: Math.round(total * 1000), worst, worstMilli: Math.round(worstScore * 1000) };
}
function inp(data) {
  return data.interactions.slice().sort((a, b) => b.latency_ms - a.latency_ms)[0];
}
module.exports = { load, verdictLcp, verdictCls, verdictInp, lcp, cls, inp };
