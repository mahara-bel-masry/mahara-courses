'use strict';
const D = require('./data.cjs');
const T = function () { return globalThis.Temporal; };

const V = {
  date: [
    { n: 1, name: 'month-zero', v: function () { return new Date(2026, 0, 15).getMonth() === 0; } },
    { n: 2, name: 'epoch-zero', v: function () { return new Date(0).toISOString() === '1970-01-01T00:00:00.000Z'; } },
    { n: 3, name: 'utc-hours', v: function () { return new Date('2026-03-29T01:30:00Z').getUTCHours() === 1; } },
    { n: 4, name: 'local-hours', v: function () { return new Date('2026-03-29T01:30:00Z').getHours() === 3; } },
    { n: 5, name: 'iso-roundtrip', v: function () { return new Date(new Date(2026, 5, 1).toISOString()).getTime() === new Date(2026, 5, 1).getTime(); } },
    { n: 6, name: 'now-positive', v: function () { return Date.now() > 0; } },
    { n: 7, name: 'invalid-date', v: function () { return isNaN(new Date('not-a-date').getTime()); } }
  ],
  parse: [
    { n: 1, name: 'date-only-utc', v: function () { return new Date('2026-03-29').getUTCHours() === 0; } },
    { n: 2, name: 'date-only-local', v: function () { return new Date('2026-03-29').getHours() === 1; } },
    { n: 3, name: 'slash-local', v: function () { return new Date('2026/03/29').getHours() === 0; } },
    { n: 4, name: 'slash-differs', v: function () { return new Date('2026/03/29').toISOString() !== new Date('2026-03-29').toISOString(); } },
    { n: 5, name: 'offset-parsed', v: function () { return new Date('2026-03-29T01:30:00+02:00').getTime() === Date.parse('2026-03-28T23:30:00Z'); } },
    { n: 6, name: 'bad-month-nan', v: function () { return Number.isNaN(Date.parse('2026-13-01')); } },
    { n: 7, name: 'no-tz-local', v: function () { return new Date('2026-03-29T00:00:00').getHours() === 0; } }
  ],
  dst: [
    { n: 1, name: 'gap-hour', v: function () { return new Date(2026, 2, 29, 2, 30).getHours() === 3; } },
    { n: 2, name: 'gap-minute', v: function () { return new Date(2026, 2, 29, 2, 30).getMinutes() === 30; } },
    { n: 3, name: 'add-day-shifts', v: function () { return new Date(new Date(2026, 2, 28, 12, 0).getTime() + 86400000).getHours() === 13; } },
    { n: 4, name: 'fold-hour', v: function () { return new Date(2026, 9, 25, 2, 30).getHours() === 2; } },
    { n: 5, name: 'offset-winter', v: function () { return D.zoneOffset(new Date(2026, 0, 15), D.ZONE) === 'GMT+1'; } },
    { n: 6, name: 'offset-summer', v: function () { return D.zoneOffset(new Date(2026, 6, 15), D.ZONE) === 'GMT+2'; } },
    { n: 7, name: 'add-day-same-hour', v: function () { return new Date(new Date(2026, 2, 28, 12, 0).getTime() + 86400000).getHours() === 12; } }
  ],
  temporal: [
    { n: 1, name: 'exists', v: function () { return typeof T() === 'object' && T() !== null; } },
    { n: 2, name: 'plain-add-days', v: function () { return T().PlainDate.from('2026-03-28').add({ days: 1 }).toString() === '2026-03-29'; } },
    { n: 3, name: 'zoned-add-day', v: function () { return T().ZonedDateTime.from('2026-03-28T12:00[Europe/Berlin]').add({ days: 1 }).hour === 12; } },
    { n: 4, name: 'zoned-add-hours', v: function () { return T().ZonedDateTime.from('2026-03-28T12:00[Europe/Berlin]').add({ hours: 24 }).hour === 13; } },
    { n: 5, name: 'plain-equals', v: function () { return T().PlainDate.from('2026-03-29').equals('2026-03-29'); } },
    { n: 6, name: 'instant-epoch', v: function () { return T().Instant.fromEpochMilliseconds(0).toString() === '1970-01-01T00:00:00Z'; } },
    { n: 7, name: 'now-zone', v: function () { return typeof T().Now.timeZoneId() === 'string'; } }
  ]
};

function results() {
  const out = [];
  for (const fam of D.FAMILIES) {
    for (const t of V[fam]) { out.push({ n: t.n, name: t.name, family: fam, pass: t.v() === true }); }
  }
  return out;
}

function perFamily() {
  const res = results();
  return D.FAMILIES.map(function (fam) {
    const mine = res.filter(function (r) { return r.family === fam; });
    return { family: fam, passed: mine.filter(function (r) { return r.pass; }).length, total: mine.length };
  });
}

module.exports = { table: D.table, results: results, perFamily: perFamily };
