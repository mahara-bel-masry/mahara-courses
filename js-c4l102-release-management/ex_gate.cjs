'use strict';
const fs = require('fs');
const path = require('path');
const repo = require('./repo.cjs');
const s = require('./semver.cjs');
const dir = repo.makeRepo();
repo.commit(dir, 'package.json', JSON.stringify({ name: 'demo', version: '1.1.0' }, null, 2) + '\n', 'feat: add release endpoint');
repo.commit(dir, 'CHANGELOG.md', '# v1.1.0\n\n## Features\n- add release endpoint\n', 'docs: write changelog');
repo.git(dir, ['tag', '-a', 'v1.1.0', '-m', 'release v1.1.0']);
const pkg = JSON.parse(fs.readFileSync(path.join(dir, 'package.json'), 'utf8'));
const tags = repo.git(dir, ['tag', '--list']).split('\n').filter(Boolean);
const changelog = fs.readFileSync(path.join(dir, 'CHANGELOG.md'), 'utf8');
const checks = [
  { name: 'version_matches_tag', ok: tags.includes('v' + pkg.version) },
  { name: 'tag_is_annotated', ok: repo.git(dir, ['cat-file', '-t', 'refs/tags/v' + pkg.version]) === 'tag' },
  { name: 'changelog_has_version', ok: changelog.includes('v' + pkg.version) }
];
for (const c of checks) console.log('check_' + c.name + '=' + c.ok);
console.log('checks=' + checks.length);
console.log('failed=' + checks.filter(c => !c.ok).length);
