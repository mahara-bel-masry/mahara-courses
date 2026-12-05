'use strict';
// تمان حالات أخطاء، وأربع قياسات لكل حالة
class AppError extends Error {
  constructor(msg, opts) { super(msg, opts); this.name = 'AppError'; this.code = 'E_APP'; }
}
class DbError extends AppError {
  constructor(msg, opts) { super(msg, opts); this.name = 'DbError'; this.code = 'E_DB'; }
}
function thrower(kind) {
  if (kind === 'plain') return new Error('boom');
  if (kind === 'type') return new TypeError('bad type');
  if (kind === 'range') return new RangeError('out of range');
  if (kind === 'app') return new AppError('app failed');
  if (kind === 'db') return new DbError('db failed');
  if (kind === 'cause') return new Error('query failed', { cause: new DbError('connect failed') });
  if (kind === 'agg') return new AggregateError([new Error('a'), new Error('b')], 'two failed');
  return 'not an error';
}
const CASES = [
  { id: 'plain', make: function () { return thrower('plain'); } },
  { id: 'type', make: function () { return thrower('type'); } },
  { id: 'range', make: function () { return thrower('range'); } },
  { id: 'app', make: function () { return thrower('app'); } },
  { id: 'db', make: function () { return thrower('db'); } },
  { id: 'cause', make: function () { return thrower('cause'); } },
  { id: 'agg', make: function () { return thrower('agg'); } },
  { id: 'string', make: function () { return thrower('string'); } }
];
const MEASURES = ['name', 'iserror', 'haserror', 'cause'];
const FAMILIES = ['iserror', 'cause', 'hierarchy', 'chain'];
const ROOT = 'E_APP';

function isErr(x) {
  if (typeof Error.isError === 'function') return Error.isError(x);
  return x instanceof Error;
}

function measure(c, m) {
  const e = c.make();
  if (m === 'name') return isErr(e) ? e.name : 'NA';
  if (m === 'iserror') return String(isErr(e));
  if (m === 'haserror') return String(e instanceof Error);
  const c2 = isErr(e) ? e.cause : undefined;
  return c2 === undefined ? 'none' : (isErr(c2) ? c2.name : 'raw');
}

function table() {
  const rows = [];
  for (const c of CASES) { for (const m of MEASURES) { rows.push({ id: c.id, measure: m, value: measure(c, m) }); } }
  return rows;
}

module.exports = { AppError: AppError, DbError: DbError, CASES: CASES, MEASURES: MEASURES, FAMILIES: FAMILIES, ROOT: ROOT, isErr: isErr, measure: measure, table: table };
