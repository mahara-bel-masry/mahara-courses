'use strict';
// arrow مش hoisted: const بيطبق TDZ
console.log(typeof decl);
try {
  console.log(typeof expr);
  console.log(expr());
} catch (e) {
  console.log(e.constructor.name);
}
function decl() {
  return 'decl';
}
const expr = () => 'expr';
console.log(decl(), expr());
console.log(decl.name, expr.name);
