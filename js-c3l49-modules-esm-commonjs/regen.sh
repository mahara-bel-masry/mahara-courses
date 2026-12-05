#!/bin/sh
set -e
cd "$(dirname "$0")"
for f in esm interop live meta tla registry; do
  /usr/bin/node "$f.mjs" > "$f.out"
done
/usr/bin/node cjs.cjs > cjs.out
/usr/bin/node a.mjs > a.out
ls | grep -v sha256sums | sort | xargs sha256sum > sha256sums.txt
