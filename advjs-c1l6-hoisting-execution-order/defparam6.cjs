function total(first = second, second = 2) {
  return first + second;
}
try {
  console.log(total());
} catch (e) {
  console.log(e.name, e.message);
}
function fixed(first = 2, second = first) {
  return first + second;
}
console.log(fixed());
