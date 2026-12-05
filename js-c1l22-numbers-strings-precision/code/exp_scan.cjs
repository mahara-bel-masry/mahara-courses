'use strict';
const D = require('./data.cjs');
console.log('safe max=' + D.MAX + ' next=' + (D.MAX + 1) + ' next2=' + (D.MAX + 2));
console.log('pow53+1=' + (Math.pow(2, 53) + 1) + ' pow53=' + Math.pow(2, 53));
console.log('third=' + (1 / 3) + ' length=' + String(1 / 3).length);
for (const s of D.STRS) { console.log('str=' + s + ' escaped=' + D.esc(s)); }
console.log('en=' + D.intl(1234.5, 'en-US') + ' ar=' + D.intl(1234.5, 'ar-EG'));
