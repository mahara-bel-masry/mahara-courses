'use strict';
// القياس: عدد المرات والقيمة في كل شكل
function readName() {
  return this === undefined ? 'undefined' : this.name;
}
const box = { name: 'الصندوق' };
box.readName = readName;

const results = [
  ['مباشر', readName.call(undefined)],
  ['method', box.readName()],
  ['bind', readName.bind(box)()],
  ['call', readName.call(box)],
];
for (const [shape, value] of results) {
  console.log(shape, value);
}

let calls = 0;
function counted() {
  calls++;
  return this.name;
}
for (let i = 0; i < 1000; i++) {
  counted.call(box);
}
const direct = calls;
const boundCounted = counted.bind(box);
for (let i = 0; i < 1000; i++) {
  boundCounted();
}
console.log('call', direct, 'bind', calls - direct);
