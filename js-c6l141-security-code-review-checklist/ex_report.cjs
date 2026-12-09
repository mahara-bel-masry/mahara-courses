const fs = require('fs');
const scan = fs.readFileSync('scan.cjs', 'utf8').split('\n').length;
const rank = fs.readFileSync('rank.cjs', 'utf8').split('\n').length;
const checklist = JSON.parse(fs.readFileSync('checklist.json', 'utf8'));
const pr = JSON.parse(fs.readFileSync('pr_files.json', 'utf8'));
console.log('scan.cjs_lines=' + scan);
console.log('rank.cjs_lines=' + rank);
console.log('checklist_items=' + checklist.items.length + ' files_scanned=' + pr.files.length);
