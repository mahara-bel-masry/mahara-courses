const P = require('./patterns.json');
const NEST = /\((?=[^()]*[+*])[^()]*\)\s*[+*]/g;
function nested(src) { const m = src.match(NEST); return m ? m.length : 0; }
module.exports = { nested, patterns: P };
if (require.main === module) {
  const b = nested(P.bad), s = nested(P.safe);
  console.log('nested_quantifiers_bad=' + b);
  console.log('nested_quantifiers_safe=' + s);
  console.log('star_height_bad=' + (b > 0 ? 2 : 1));
  console.log('star_height_safe=' + (s > 0 ? 2 : 1));
}
