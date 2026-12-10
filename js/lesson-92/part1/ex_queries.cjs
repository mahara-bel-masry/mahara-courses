'use strict';
const { JSDOM } = require('./vendor/jsdom.cjs');
const { getByRole, getByLabelText, queryByRole, within } = require('./vendor/rtl-dom.cjs');
const { createSearchBox } = require('./component.cjs');
const { createSearch } = require('./search-fake.cjs');

const dom = new JSDOM('<!doctype html><html><body></body></html>');
const { document } = dom.window;
const labels = JSON.parse(require('node:fs').readFileSync('./proj/results.json', 'utf8')).labels;
const box = createSearchBox({ root: document.body, search: createSearch('./proj/results.json').search, labels });

const hits = {
  search_landmark: !!queryByRole(document.body, 'search'),
  searchbox: !!queryByRole(document.body, 'searchbox'),
  button: !!queryByRole(document.body, 'button', { name: labels.submit }),
  list: !!queryByRole(document.body, 'list', { name: labels.results }),
  status: !!queryByRole(document.body, 'status'),
  labelled_input: !!getByLabelText(document.body, labels.search),
};
const role_hits = Object.values(hits).filter(Boolean).length;
const brittle = document.querySelectorAll('div > form > input').length;

console.log('role_hits = ' + role_hits);
console.log('labelled_input = ' + (hits.labelled_input ? 1 : 0));
console.log('brittle_selector_hits = ' + brittle);
console.log('role_query_failures = ' + (6 - role_hits));
