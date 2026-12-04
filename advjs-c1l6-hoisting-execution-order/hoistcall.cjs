try {
  console.log(greet());
} catch (e) {
  console.log(e.name, e.message);
}
function greet() {
  return 'hello from the declaration';
}
console.log(greet());
