console.log(0.1 + 0.2);
console.log(0.1 + 0.2 === 0.3);
console.log(Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON);
const piasters = (price) => Math.round(price * 100);
console.log(piasters(0.1) + piasters(0.2));
