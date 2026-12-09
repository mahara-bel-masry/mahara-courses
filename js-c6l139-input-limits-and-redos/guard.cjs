const limit = require('./limit.cjs');
const cases = require('./cases.json');
const checks = ['length', 'shape'];
function verdict(c) {
  if (limit.tooLong(c.input)) return 'reject';
  if (!limit.shapeOk(c.input)) return 'reject';
  return 'accept';
}
function run() { return cases.map(c => ({ id: c.id, got: verdict(c), expect: c.expect })); }
module.exports = { checks, run, verdict };
