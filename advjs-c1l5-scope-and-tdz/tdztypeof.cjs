try {
  console.log(typeof later);
} catch (e) {
  console.log(e.name, e.message);
}
let later = 'ready';
console.log(typeof later);
console.log(typeof neverDeclared);
