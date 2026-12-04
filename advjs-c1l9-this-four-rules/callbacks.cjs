'use strict';
// المكتبة هي اللي بتنادي، ومش انت
const team = { name: 'الفريق', members: ['سارة', 'منى'] };

function label(name) {
  return this.name + ': ' + name;
}
try {
  console.log(team.members.map(label));
} catch (e) {
  console.log(e.constructor.name);
}
console.log(team.members.map(label.bind(team)));
console.log(team.members.map((n) => team.name + ': ' + n));

Promise.resolve(team).then(function () {
  console.log(this === undefined ? 'undefined' : this.name);
});
