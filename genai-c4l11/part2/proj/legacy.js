const fs = require('fs');
const path = require('path');

function read(name) {
  return JSON.parse(fs.readFileSync(path.join(__dirname, name), 'utf8'));
}

function legacyRun() {
  const clock = read('clock.json').clock;
  const client = read('client.json').client;
  const store = read('store.json').store;
  let now = clock.start;
  let advanced = 0;
  clock.steps.forEach((step) => {
    now += step;
    advanced += step;
  });
  const ok = client.responses.filter((r) => r.status < 400).length;
  const saved = store.rows.filter((r) => r.saved).length;
  return {
    steps: clock.steps.length,
    advanced,
    calls: client.responses.length,
    ok,
    rows: store.rows.length,
    saved,
    touches: 4
  };
}

module.exports = { legacyRun };
