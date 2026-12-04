try {
  console.log(greet());
} catch (e) {
  console.log(e.name, e.message);
}
const greet = () => 'hello from the expression';
console.log(greet());
