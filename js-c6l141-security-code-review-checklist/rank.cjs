const fs = require('fs');
const checklist = JSON.parse(fs.readFileSync('checklist.json', 'utf8'));
const pr = JSON.parse(fs.readFileSync('pr_files.json', 'utf8'));
const order = { blocker: 0, warn: 1, info: 2 };
let findings = [];
for (const item of checklist.items) {
  for (const file of pr.files) {
    for (const line of file.lines) {
      if (line.includes(item.needle)) findings.push({ id: item.id, sev: item.sev, path: file.path, line: line });
    }
  }
}
findings.sort((a, b) => order[a.sev] - order[b.sev]);
const paths = new Set(findings.map((f) => f.path)).size;
const blockers = findings.filter((f) => f.sev === 'blocker').length;
const warns = findings.filter((f) => f.sev === 'warn').length;
console.log('order=blocker_first blockers=' + blockers + ' warns=' + warns + ' paths=' + paths);
for (const f of findings) console.log(f.sev + ' ' + f.id + ' ' + f.path);
