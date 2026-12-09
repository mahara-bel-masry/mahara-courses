const a = require('./analyze.cjs');
const P = a.patterns;
const b = a.nested(P.bad), s = a.nested(P.safe);
console.log('nested_quantifiers_bad=' + b);
console.log('nested_quantifiers_safe=' + s);
console.log('star_height_bad=' + (b > 0 ? 2 : 1));
console.log('star_height_safe=' + (s > 0 ? 2 : 1));
