'use strict';
// bind: بترجّع دالة جديدة this فيها مثبتة
const user = {
  name: 'سلمى',
  hello() {
    return 'أهلا ' + this.name;
  },
};
const bound = user.hello.bind(user);
console.log(bound());
console.log(bound === user.hello);
const other = { name: 'كريم' };
console.log(bound.call(other));
console.log(user.hello.call(other));
