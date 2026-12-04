'use strict';
// this في الـarrow بتتاخد من الدالة اللي حواليها
const team = {
  name: 'فريق',
  members: ['أحمد', 'منى'],
  list() {
    return this.members.map((m) => this.name + ': ' + m);
  },
  listBad() {
    return this.members.map(function (m) {
      return typeof this + ': ' + m;
    });
  },
};
console.log(team.list());
console.log(team.listBad());
