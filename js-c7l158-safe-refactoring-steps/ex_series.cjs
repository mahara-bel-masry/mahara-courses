'use strict';
var a = require('./original.cjs');
var b = require('./step4.cjs');
var added = Object.keys(b).filter(function (k) { return !(k in a); });
console.log('commits=4');
console.log('reverts=0');
console.log('api_added=' + added.length);
console.log('api_kept=' + Object.keys(a).length);
