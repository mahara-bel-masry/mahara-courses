'use strict';
const { JSDOM } = require('./vendor/jsdom.cjs');
const { findByText, getByRole, queryByText, fireEvent } = require('./vendor/rtl-dom.cjs');
const userEvent = require('./vendor/rtl-user.cjs').default || require('./vendor/rtl-user.cjs');
const { createSearchBox } = require('./component.cjs');

(async () => {
  const dom = new JSDOM('<!doctype html><html><body></body></html>');
  const { document } = dom.window;
  const labels = JSON.parse(require('node:fs').readFileSync('./proj/results.json', 'utf8')).labels;
  const items = JSON.parse(require('node:fs').readFileSync('./proj/results.json', 'utf8')).defaults.items;
  let release;
  const gate = new Promise((resolve) => { release = resolve; });
  const search = async () => { await gate; return items; };
  const box = createSearchBox({ root: document.body, search, labels });
  const user = userEvent.setup({ document });

  await user.type(box.input, 'قهوة');
  fireEvent.click(getByRole(document.body, 'button', { name: labels.submit }));
  await Promise.resolve();
  const pending_seen = queryByText(document.body, labels.status_pending) ? 1 : 0;
  release();
  await findByText(document.body, 'لقينا 3 نتائج');
  const settled = queryByText(document.body, labels.status_pending) ? 0 : 1;
  console.log('pending_seen = ' + pending_seen);
  console.log('pending_after = ' + box.pending);
  console.log('settled = ' + settled);
  console.log('rendered_items = ' + box.list.querySelectorAll('li').length);
})();
