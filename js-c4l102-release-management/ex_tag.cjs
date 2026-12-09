'use strict';
const repo = require('./repo.cjs');
const dir = repo.makeRepo();
repo.commit(dir, 'app.js', 'console.log("v1");\n', 'feat: first release');
repo.git(dir, ['tag', '-a', 'v1.0.0', '-m', 'release v1.0.0']);
repo.commit(dir, 'app.js', 'console.log("v1.0.1");\n', 'fix: keep output stable');
repo.git(dir, ['tag', 'v1.0.1']);
const list = repo.git(dir, ['tag', '--list']).split('\n').filter(Boolean);
let annotated = 0;
for (const t of list) {
  const type = repo.git(dir, ['cat-file', '-t', 'refs/tags/' + t]);
  if (type === 'tag') annotated++;
}
console.log('tags=' + list.length);
console.log('annotated=' + annotated);
console.log('lightweight=' + (list.length - annotated));
console.log('tag_list=' + list.join(','));
console.log('commits=' + repo.git(dir, ['rev-list', '--count', 'HEAD']));
