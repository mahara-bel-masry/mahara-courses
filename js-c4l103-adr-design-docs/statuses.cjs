'use strict';
const ALLOWED = {
  proposed: ['accepted', 'rejected'],
  accepted: ['superseded', 'deprecated'],
  rejected: [],
  superseded: [],
  deprecated: [],
};
function can(from, to) {
  const list = ALLOWED[String(from).toLowerCase()] || [];
  return list.includes(String(to).toLowerCase());
}
const PAIRS = [
  ['proposed', 'accepted'],
  ['proposed', 'rejected'],
  ['accepted', 'superseded'],
  ['accepted', 'deprecated'],
  ['rejected', 'accepted'],
  ['superseded', 'accepted'],
];
module.exports = { can, ALLOWED, PAIRS };
