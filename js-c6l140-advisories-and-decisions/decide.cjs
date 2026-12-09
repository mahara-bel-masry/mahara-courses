const p = require('./parse.cjs');
function decide(a) {
  if (!p.affected(a)) return 'hold';
  if (a.fixed) return 'upgrade';
  if (!a.feature_used) return 'hold';
  return 'disable';
}
module.exports = { decide };
