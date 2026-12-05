'use strict';
const D = require('./data.cjs');
let src = 'none';
JSON.parse(D.BIG, function (k, x, ctx) { src = ctx.source; return x; });
console.log('source=' + (src === D.BIG ? 'text' : 'none'));
console.log('rawjson=' + typeof JSON.rawJSON);
console.log('israwjson=' + typeof JSON.isRawJSON);
console.log('raw-kept=' + JSON.stringify({ v: JSON.rawJSON('1.0') }));
try { JSON.stringify({ x: 1n }); console.log('bigint=ok'); } catch (e) { console.log('bigint=' + e.name); }
const c = {}; c.self = c;
try { JSON.stringify(c); console.log('circular=ok'); } catch (e) { console.log('circular=' + e.name); }
const p = JSON.parse('{"__proto__":{"x":1}}');
console.log('proto-value=' + p.x + ' proto-clean=' + (Object.getPrototypeOf(p) === Object.prototype));
console.log('date=' + JSON.stringify({ d: new Date(0) }));
console.log('map=' + JSON.stringify({ m: new Map([['k', 'v']]) }));
console.log('err=' + JSON.stringify({ e: new Error('boom') }));
console.log('arr=' + JSON.stringify([1, undefined, function () { return 1; }, NaN]));
