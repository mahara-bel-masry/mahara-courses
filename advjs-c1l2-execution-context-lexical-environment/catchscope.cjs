let saved;
try {
  null.x;
} catch (err) {
  saved = err;
  console.log("inside:", err.name);
}
console.log("after:", saved.name);
try { console.log(typeof err); } catch (e) { console.log(e.name); }
