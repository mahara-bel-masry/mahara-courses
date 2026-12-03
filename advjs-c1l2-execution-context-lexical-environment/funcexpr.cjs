console.log(typeof declared);
console.log(typeof assigned);
try { assigned(); } catch (err) { console.log(err.name); }
function declared() { return "hoisted with body"; }
var assigned = function () { return "ready after its line"; };
console.log(declared(), assigned());
