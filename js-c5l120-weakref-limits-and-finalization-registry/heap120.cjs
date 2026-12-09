const fs = require('fs');
const path = require('path');
function data() {
  return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8'));
}
function make(n) {
  const out = [];
  for (let i = 0; i < n; i += 1) out.push({ id: i, payload: 'y' + i });
  return out;
}
function tick() {
  return new Promise((r) => setTimeout(r, 0));
}
module.exports = { data, make, tick };
