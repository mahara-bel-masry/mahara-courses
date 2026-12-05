'use strict';
const U = ['صفر','واحد','اتنين','تلاتة','أربعة','خمسة','ستة','سبعة','تمانية','تسعة'];
const T = ['','عشرة','عشرين','تلاتين','أربعين','خمسين','ستين','سبعين','تمانين','تسعين'];
function words(n) {
  if (n < 10) return U[n];
  if (n === 10) return 'عشرة';
  if (n < 20) return U[n - 10] + 'اشر';
  if (n === 20) return 'عشرين';
  if (n < 100) { const a = Math.floor(n / 10); const b = n % 10; return b === 0 ? T[a] : U[b] + ' و' + T[a]; }
  if (n === 100) return 'مية';
  if (n < 200) return 'مية و' + words(n - 100);
  if (n === 200) return 'ميتين';
  return String(n);
}
module.exports = { words };
