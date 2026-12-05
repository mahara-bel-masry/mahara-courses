'use strict';
const D = require('./data.cjs');

const V = {
  iserror: [
    { n: 1, name: 'iserror-exists', v: function () { return typeof Error.isError === 'function'; } },
    { n: 2, name: 'iserror-error', v: function () { return Error.isError(new Error('x')) === true; } },
    { n: 3, name: 'iserror-string', v: function () { return Error.isError('x') === false; } },
    { n: 4, name: 'iserror-plain-obj', v: function () { return Error.isError({ message: 'x' }) === false; } },
    { n: 5, name: 'iserror-aggregate', v: function () { return Error.isError(new AggregateError([], 'x')) === true; } },
    { n: 6, name: 'iserror-subclass', v: function () { return Error.isError(new D.AppError('x')) === true; } },
    { n: 7, name: 'iserror-thrown-string', v: function () { return Error.isError(D.CASES[7].make()) === false; } }
  ],
  cause: [
    { n: 1, name: 'cause-set', v: function () { return D.CASES[5].make().cause !== undefined; } },
    { n: 2, name: 'cause-name', v: function () { return D.CASES[5].make().cause.name === 'DbError'; } },
    { n: 3, name: 'cause-is-error', v: function () { return Error.isError(D.CASES[5].make().cause) === true; } },
    { n: 4, name: 'cause-absent', v: function () { return D.CASES[0].make().cause === undefined; } },
    { n: 5, name: 'cause-not-in-json', v: function () { return JSON.stringify(D.CASES[5].make()).indexOf('DbError') < 0; } },
    { n: 6, name: 'cause-nested', v: function () { return new Error('a', { cause: new Error('b', { cause: new Error('c') }) }).cause.cause.message === 'c'; } },
    { n: 7, name: 'cause-raw-string', v: function () { return new Error('a', { cause: 'x' }).cause === 'x'; } }
  ],
  hierarchy: [
    { n: 1, name: 'instanceof-app', v: function () { return D.CASES[3].make() instanceof D.AppError; } },
    { n: 2, name: 'instanceof-error', v: function () { return D.CASES[4].make() instanceof Error; } },
    { n: 3, name: 'db-is-app', v: function () { return D.CASES[4].make() instanceof D.AppError; } },
    { n: 4, name: 'db-name', v: function () { return D.CASES[4].make().name === 'DbError'; } },
    { n: 5, name: 'db-code', v: function () { return D.CASES[4].make().code === 'E_DB'; } },
    { n: 6, name: 'plain-not-app', v: function () { return D.CASES[0].make() instanceof D.AppError === false; } },
    { n: 7, name: 'stack-present', v: function () { return typeof D.CASES[4].make().stack === 'string'; } }
  ],
  chain: [
    { n: 1, name: 'agg-count', v: function () { return D.CASES[6].make().errors.length === 2; } },
    { n: 2, name: 'agg-name', v: function () { return D.CASES[6].make().name === 'AggregateError'; } },
    { n: 3, name: 'agg-iserror', v: function () { return Error.isError(D.CASES[6].make()) === true; } },
    { n: 4, name: 'message-kept', v: function () { return D.CASES[0].make().message === 'boom'; } },
    { n: 5, name: 'name-default', v: function () { return D.CASES[0].make().name === 'Error'; } },
    { n: 6, name: 'serialize-loses-cause', v: function () { return JSON.parse(JSON.stringify(D.CASES[5].make())).cause === undefined; } },
    { n: 7, name: 'string-thrown-shape', v: function () { return typeof D.CASES[7].make() === 'string'; } }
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
