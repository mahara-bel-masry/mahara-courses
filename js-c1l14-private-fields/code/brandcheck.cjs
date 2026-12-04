'use strict';
// فحص الانتماء للـclass بـ #x in obj
class Token {
  #secret = 1;
  static is(o) { return #secret in o; }
}
class Fake { #secret = 1; static is(o) { return #secret in o; } }
const t = new Token();
console.log(Token.is(t));
console.log(Token.is({ secret: 1 }));
console.log(Token.is(new Fake()));
console.log(Fake.is(new Fake()));
try { Token.is(5); } catch (e) { console.log(e.constructor.name); }
