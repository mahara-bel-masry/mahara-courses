'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const cp = require('child_process');
const ENV = Object.assign({}, process.env, {
  GIT_AUTHOR_NAME: 'Release Bot',
  GIT_AUTHOR_EMAIL: 'bot@example.com',
  GIT_COMMITTER_NAME: 'Release Bot',
  GIT_COMMITTER_EMAIL: 'bot@example.com',
  GIT_AUTHOR_DATE: '2024-01-01T00:00:00+00:00',
  GIT_COMMITTER_DATE: '2024-01-01T00:00:00+00:00'
});
function git(dir, args) {
  return cp.execFileSync('git', args, { cwd: dir, env: ENV, encoding: 'utf8' }).trim();
}
function makeRepo() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'release-'));
  git(dir, ['init', '-q']);
  git(dir, ['config', 'user.name', 'Release Bot']);
  git(dir, ['config', 'user.email', 'bot@example.com']);
  return dir;
}
function commit(dir, file, content, message) {
  fs.writeFileSync(path.join(dir, file), content);
  git(dir, ['add', file]);
  git(dir, ['commit', '-q', '-m', message]);
}
module.exports = { makeRepo, commit, git, ENV };
