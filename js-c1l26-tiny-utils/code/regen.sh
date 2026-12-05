#!/bin/sh
set -e
node scripts/measure.mjs > measure.out
node scripts/count.mjs
cp out/measure.txt measure.out
cp out/tests.txt tests.out
ls -1 package.json README.md src/index.js test/tiny-utils.test.js scripts/measure.mjs scripts/count.mjs out/measure.txt out/tests.txt measure.out tests.out | sort > file_list.txt
sha256sum package.json README.md src/index.js test/tiny-utils.test.js scripts/measure.mjs scripts/count.mjs out/measure.txt out/tests.txt measure.out tests.out regen.sh > sha256sums.txt
rm -rf node_modules
