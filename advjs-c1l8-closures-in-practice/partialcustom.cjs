// نفس الفكرة بclosure، من غير bind
function add(a) {
  return function (b) {
    return function (c) {
      return a + b + c;
    };
  };
}
console.log(add(1)(2)(3));
const addTen = add(10);
const addTenFive = addTen(5);
console.log(addTenFive(1));
console.log(addTenFive(2));
