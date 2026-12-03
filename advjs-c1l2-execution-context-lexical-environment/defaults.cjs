function make(label, count = label + ":" + total) {
  var total = 3;
  return count;
}
try {
  console.log(make("x"));
} catch (err) {
  console.log(err.name + ": " + err.message);
}
function safe(label, count = label + ":" + 3) { return count; }
console.log(safe("x"));
