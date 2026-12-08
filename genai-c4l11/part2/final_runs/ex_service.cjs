const fs = require('fs');
const { legacyRun } = require('../proj/legacy.js');
const { makeService } = require('../proj/service.js');
const { makeStore } = require('../proj/store-adapter.js');
const clock = JSON.parse(fs.readFileSync('../proj/clock.json', 'utf8')).clock;
const client = JSON.parse(fs.readFileSync('../proj/client.json', 'utf8')).client;
const storeData = JSON.parse(fs.readFileSync('../proj/store.json', 'utf8'));
const service = makeService({ clock, client, store: makeStore(storeData) });
const r = service.run();
const old = legacyRun();
console.log(`steps=${r.steps} advanced=${r.advanced}`);
console.log(`calls=${r.calls} ok=${r.ok}`);
console.log(`rows=${r.rows} saved=${r.saved}`);
const same = r.steps === old.steps && r.advanced === old.advanced && r.calls === old.calls &&
  r.ok === old.ok && r.rows === old.rows && r.saved === old.saved;
console.log(`equal=${same ? 'yes' : 'no'} params=${service.params.length}`);
