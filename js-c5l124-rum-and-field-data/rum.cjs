const data = require('./tasks.json');
const sorted = () => data.samples.map(s => s.ms).sort((a, b) => a - b);
function percentile(p) {
  const v = sorted();
  const rank = Math.ceil((p / 100) * v.length);
  return v[Math.max(0, rank - 1)];
}
function allowed() { return data.samples.filter(s => s.consent); }
function blocked() { return data.samples.filter(s => !s.consent); }
function sessions() {
  const m = new Map();
  for (const s of allowed()) m.set(s.session, (m.get(s.session) || 0) + 1);
  return [...m.entries()].sort();
}
module.exports = { data, percentile, allowed, blocked, sessions };
