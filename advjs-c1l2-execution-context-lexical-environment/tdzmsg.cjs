function show() { return total; }
try {
  show();
} catch (err) {
  console.log(err.name + ": " + err.message);
}
let total = 5;
console.log("after init:", show());
