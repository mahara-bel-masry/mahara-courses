const fs = require('fs');
const plan = JSON.parse(fs.readFileSync('../proj/refactor.json', 'utf8')).refactor;
const saved = JSON.parse(fs.readFileSync('../proj/report.json', 'utf8')).report;
console.log(`legacy_touches=${saved.legacyTouches} service_touches=${saved.serviceTouches}`);
console.log(`seam_params=${saved.seamParams} methods=${saved.methods}`);
console.log(`equal=${saved.equal ? 'yes' : 'no'} planned=${plan.legacyTouches - plan.serviceTouches}`);
