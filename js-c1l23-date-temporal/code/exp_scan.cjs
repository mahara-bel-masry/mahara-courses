'use strict';
const D = require('./data.cjs');
const T = globalThis.Temporal;
console.log('zone=' + D.ZONE + ' ref=' + D.REF);
for (const z of D.ZONES) { console.log(z + ' ' + D.zoneTime(new Date('2026-03-29T01:30:00Z'), z)); }
console.log('offsets=' + D.ZONES.map(function (z) { return z + ':' + D.zoneOffset(new Date('2026-07-15T12:00:00Z'), z); }).join(' '));
console.log('gap=' + new Date(2026, 2, 29, 2, 30).toISOString() + ' local=' + D.measure(D.CASES[1], 'local'));
console.log('fold=' + new Date(2026, 9, 25, 2, 30).toISOString() + ' local=' + D.measure(D.CASES[6], 'local'));
console.log('temporal=' + (typeof T) + ' zoned=' + T.ZonedDateTime.from('2026-03-28T12:00[Europe/Berlin]').add({ days: 1 }).toString());
console.log('zoned24=' + T.ZonedDateTime.from('2026-03-28T12:00[Europe/Berlin]').add({ hours: 24 }).toString());
console.log('plain=' + T.PlainDate.from('2026-03-28').add({ days: 1 }).toString());
