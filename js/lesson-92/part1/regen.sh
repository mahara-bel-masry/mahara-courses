#!/bin/sh
# يعيد توليد كل النواتج من الصفر. الاعتماديات من node_modules (بعد npm install)، ومفيش شبكة.
set -e
cd "$(dirname "$0")"
for f in ex_queries ex_events ex_async ex_errors ex_report; do
  node "$f.cjs" > "$f.out"
done
node -e '
const os = require("node:os");
const fs = require("node:fs");
const crypto = require("node:crypto");
const lines = [];
lines.push("# node: " + process.version);
lines.push("# platform: " + process.platform + " " + process.arch);
lines.push("# timezone: " + (process.env.TZ || Intl.DateTimeFormat().resolvedOptions().timeZone));
lines.push("# packages: node_modules (jsdom, @testing-library/dom, @testing-library/user-event)");
lines.push("# runs: 5 scripts = 4 experiments + 1 report collector");
fs.writeFileSync("runs.log", lines.join("\n") + "\n");
'
sh -c 'cd . && sha256sum *.cjs *.json *.sh proj/*.json runs.log 2>/dev/null | grep -v sha256sums > sha256sums.txt'
echo "REBUILT"
