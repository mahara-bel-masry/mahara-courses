'use strict';
// بحث مزيّف بيقرا من ملف ثابت: مفيش شبكة ومفيش قراية زمن.
const fs = require('node:fs');
const path = require('node:path');

function createSearch(file) {
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  let calls = 0;
  async function search(query) {
    calls += 1;
    if (query === data.defaults.error_query) {
      throw new Error('search failed');
    }
    return data.defaults.items;
  }
  return { search, get calls() { return calls; } };
}

module.exports = { createSearch, DATA: path.join(__dirname, 'proj', 'results.json') };
