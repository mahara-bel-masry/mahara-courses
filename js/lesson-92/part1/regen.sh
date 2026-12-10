#!/bin/sh
# يعيد توليد كل النواتج من الصفر. مفيش npm install ومفيش شبكة.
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
lines.push("# packages: none (no npm install, no network)");
for (const f of ["vendor/jsdom.cjs", "vendor/rtl-dom.cjs", "vendor/rtl-user.cjs", "vendor/xhr-sync-worker.js"]) {
  const h = crypto.createHash("sha256").update(fs.readFileSync(f)).digest("hex");
  lines.push("# " + f + " sha256 " + h);
}
lines.push("# runs: 5 scripts = 4 experiments + 1 report collector");
fs.writeFileSync("runs.log", lines.join("\n") + "\n");
'
sh -c 'cd . && sha256sum *.cjs *.json *.sh proj/*.json vendor/* runs.log 2>/dev/null | grep -v sha256sums > sha256sums.txt'
echo "REBUILT"
