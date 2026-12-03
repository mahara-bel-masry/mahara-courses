console.log({} === {});
const same = {};
console.log(same === same);
console.log(NaN === NaN);
console.log(Object.is(NaN, NaN));
console.log(0 === -0, Object.is(0, -0));
