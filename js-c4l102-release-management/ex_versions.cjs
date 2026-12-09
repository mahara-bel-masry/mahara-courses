'use strict';
const s = require('./semver.cjs');
const base = '1.2.3';
console.log('base=' + base);
console.log('bump_patch=' + s.bump(base, 'patch'));
console.log('bump_minor=' + s.bump(base, 'minor'));
console.log('bump_major=' + s.bump(base, 'major'));
console.log('prerelease=' + s.prerelease(base, 1));
