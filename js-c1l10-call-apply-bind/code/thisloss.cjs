'use strict';
// المشكلة: this بتضيع لما الدالة تتفصل عن الكائن
const user = {
  name: 'سلمى',
  hello() {
    return 'أهلا ' + this.name;
  },
};
console.log(user.hello());
const loose = user.hello;
try {
  console.log(loose());
} catch (e) {
  console.log(e.constructor.name + ': ' + e.message);
}
console.log(loose.call(user));
