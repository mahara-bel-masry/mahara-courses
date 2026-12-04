try {
  console.log(typeof item);
} catch (e) {
  console.log(e.name, e.message);
}
let item = 'ready';
console.log(typeof item);
console.log(typeof neverDeclared);
