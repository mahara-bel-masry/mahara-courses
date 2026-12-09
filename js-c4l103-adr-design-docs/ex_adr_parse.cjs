'use strict';
const { parse, FIXTURES } = require('./adr.cjs');
const parsed = FIXTURES.map(parse);
const withStatus = parsed.filter((a) => a.status.length > 0);
console.log(`adrs=${FIXTURES.length}`);
console.log(`parsed=${parsed.filter((a) => a.id !== null).length}`);
console.log(`with_status=${withStatus.length}`);
console.log(`first_id=${parsed[0].id}`);
console.log(`last_id=${parsed[parsed.length - 1].id}`);
