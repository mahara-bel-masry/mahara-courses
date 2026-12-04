'use strict';
// arrow كـmethod على كائن: this مش الكائن
const user = {
  name: 'سلمى',
  hello() {
    return 'أهلا ' + this.name;
  },
  helloArrow: () => typeof this,
};
console.log(user.hello());
console.log(user.helloArrow());
console.log(this === module.exports);
console.log(Object.keys(this).length);
