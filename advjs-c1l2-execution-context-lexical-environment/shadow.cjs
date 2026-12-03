let count = 10;
function bump(count) {
  count = count + 1;
  console.log("inside:", count);
  return count;
}
bump(count);
console.log("outside:", count);
