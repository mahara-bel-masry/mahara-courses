const fs = require('fs');
const checklist = JSON.parse(fs.readFileSync('checklist.json', 'utf8'));
const pr = JSON.parse(fs.readFileSync('pr_files.json', 'utf8'));
let findings = [];
for (const item of checklist.items) {
  for (const file of pr.files) {
    for (const line of file.lines) {
      if (line.includes(item.needle)) findings.push({ id: item.id, sev: item.sev, path: file.path, line: line });
    }
  }
}
for (const f of findings) console.log(f.id + ' ' + f.sev + ' ' + f.path + ' :: ' + f.line);
const blockers = findings.filter((f) => f.sev === 'blocker').length;
console.log('checks=' + checklist.items.length + ' findings=' + findings.length + ' blockers=' + blockers + ' files_scanned=' + pr.files.length);
