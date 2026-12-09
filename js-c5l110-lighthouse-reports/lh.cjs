const fs = require('fs');
const path = require('path');
function load(name) { return JSON.parse(fs.readFileSync(path.join(__dirname, 'reports', name), 'utf8')); }
function failing(report) { return report.audits.filter((a) => a.score !== null && a.score < 0.9); }
function opportunities(report) {
  return report.audits
    .filter((a) => a.details && a.details.savings_ms > 0)
    .sort((a, b) => (b.details.savings_ms - a.details.savings_ms) || (a.id < b.id ? -1 : 1));
}
function totalSavings(report) { return opportunities(report).reduce((s, a) => s + a.details.savings_ms, 0); }
function scoreOf(report, id) { return report.categories[id]; }
function find(report, id) { return report.audits.filter((a) => a.id === id)[0]; }
module.exports = { load, failing, opportunities, totalSavings, scoreOf, find };
