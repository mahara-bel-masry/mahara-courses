'use strict';
const { JSDOM } = require('./vendor/jsdom.cjs');
const { findByText, getByRole } = require('./vendor/rtl-dom.cjs');
const userEvent = require('./vendor/rtl-user.cjs').default || require('./vendor/rtl-user.cjs');
const { createSearchBox } = require('./component.cjs');
const { createSearch } = require('./search-fake.cjs');

(async () => {
  const dom = new JSDOM('<!doctype html><html><body></body></html>');
  const { document } = dom.window;
  const labels = JSON.parse(require('node:fs').readFileSync('./proj/results.json', 'utf8')).labels;
  const fake = createSearch('./proj/results.json');
  const box = createSearchBox({ root: document.body, search: fake.search, labels });
  const user = userEvent.setup({ document });

  await user.type(box.input, 'شاي');
  const typed = box.input.value.length;
  await user.click(getByRole(document.body, 'button', { name: labels.submit }));
  await findByText(document.body, 'لقينا 3 نتائج');

  const items = box.list.querySelectorAll('li').length;
  console.log('typed_chars = ' + typed);
  console.log('search_calls = ' + fake.calls);
  console.log('rendered_items = ' + items);
  console.log('status_text = ' + box.status.textContent);
})();
