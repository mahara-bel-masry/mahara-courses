'use strict';
// تمان حالات وقت وتاريخ، وأربع قياسات لكل حالة، وتلات مناطق زمنية للتنسيق
process.env.TZ = 'Europe/Berlin';
const ZONE = 'Europe/Berlin';
const CASES = [
  { id: 'parse-iso', make: function () { return new Date('2026-03-29T01:30:00Z'); } },
  { id: 'dst-gap', make: function () { return new Date(2026, 2, 29, 2, 30); } },
  { id: 'dst-add-day', make: function () { return new Date(new Date(2026, 2, 28, 12, 0).getTime() + 24 * 3600 * 1000); } },
  { id: 'month-zero', make: function () { return new Date(2026, 0, 15); } },
  { id: 'date-only', make: function () { return new Date('2026-03-29'); } },
  { id: 'slash-date', make: function () { return new Date('2026/03/29'); } },
  { id: 'autumn-fold', make: function () { return new Date(2026, 9, 25, 2, 30); } },
  { id: 'epoch-zero', make: function () { return new Date(0); } }
];
const MEASURES = ['iso', 'local', 'zone', 'offset'];
const FAMILIES = ['date', 'parse', 'dst', 'temporal'];
const ZONES = ['UTC', 'Europe/Berlin', 'Africa/Cairo'];
const REF = '2026-03-29';

function pad(n) { return (n < 10 ? '0' : '') + n; }

function zoneTime(d, zone) {
  return new Intl.DateTimeFormat('en-GB', { timeZone: zone, hour: '2-digit', minute: '2-digit', hour12: false }).format(d);
}

function zoneOffset(d, zone) {
  return new Intl.DateTimeFormat('en-GB', { timeZone: zone, timeZoneName: 'shortOffset' }).formatToParts(d).filter(function (p) { return p.type === 'timeZoneName'; })[0].value;
}

function measure(c, m) {
  const d = c.make();
  if (m === 'iso') return d.toISOString();
  if (m === 'local') return pad(d.getHours()) + ':' + pad(d.getMinutes());
  if (m === 'zone') return zoneTime(d, ZONE);
  return zoneOffset(d, ZONE);
}

function table() {
  const rows = [];
  for (const c of CASES) { for (const m of MEASURES) { rows.push({ id: c.id, measure: m, value: measure(c, m) }); } }
  return rows;
}

module.exports = { ZONE: ZONE, CASES: CASES, MEASURES: MEASURES, FAMILIES: FAMILIES, ZONES: ZONES, REF: REF, measure: measure, table: table, zoneTime: zoneTime, zoneOffset: zoneOffset };
