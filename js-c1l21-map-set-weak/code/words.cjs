'use strict';
const W = ['صفر', 'واحد', 'اتنين', 'تلاتة', 'أربعة', 'خمسة', 'ستة', 'سبعة', 'تمانية', 'تسعة', 'عشرة'];
module.exports = function (n) { return n >= 0 && n <= 10 ? W[n] : String(n); };
