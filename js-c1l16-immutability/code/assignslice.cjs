'use strict';
// assign وslice وnew Map كلهم نسخ سطحية
const src = { list: [1, 2], k: 'v' };
const viaAssign = Object.assign({}, src);
viaAssign.list.push(3);
console.log(src.list, viaAssign.list === src.list);
const nums = [[1], [2]];
const viaSlice = nums.slice();
viaSlice[0].push(9);
console.log(nums, viaSlice === nums, viaSlice[0] === nums[0]);
const m = new Map([['a', { n: 1 }]]);
const mapCopy = new Map(m);
mapCopy.get('a').n = 5;
console.log(m.get('a').n, mapCopy === m);
