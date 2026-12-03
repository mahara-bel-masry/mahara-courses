const read = () => name;
try {
  console.log(read());
} catch (e) {
  console.log(e.name, e.message);
}
let name = 'outer value';
console.log(read());
