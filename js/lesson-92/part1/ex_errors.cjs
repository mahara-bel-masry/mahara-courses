'use strict';
const { JSDOM } = require('./vendor/jsdom.cjs');
const { getByRole, queryAllByRole, fireEvent, findByRole } = require('./vendor/rtl-dom.cjs');
const { createSearchBox } = require('./component.cjs');
const { createSearch } = require('./search-fake.cjs');

(async () => {
  const dom = new JSDOM('<!doctype html><html><body></body></html>');
  const { document } = dom.window;
  const labels = JSON.parse(require('node:fs').readFileSync('./proj/results.json', 'utf8')).labels;
  const fake = createSearch('./proj/results.json');
  const box = createSearchBox({ root: document.body, search: fake.search, labels });

  // 1) إرسال بخانة فاضية: لازم تحذير ومن غير أي نداء بحث
  fireEvent.click(getByRole(document.body, 'button', { name: labels.submit }));
  await Promise.resolve();
  const alerts_after_empty = queryAllByRole(document.body, 'alert').length;
  const calls_after_empty = fake.calls;

  // 2) إرسال بنص بيرمي خطأ: لازم تحذير تاني
  box.input.value = 'خطأ';
  fireEvent.click(getByRole(document.body, 'button', { name: labels.submit }));
  await findByRole(document.body, 'alert');
  await Promise.resolve();
  const alerts_total = queryAllByRole(document.body, 'alert').length;
  const items_after_error = box.list.querySelectorAll('li').length;

  console.log('alerts_after_empty = ' + alerts_after_empty);
  console.log('calls_after_empty = ' + calls_after_empty);
  console.log('alerts_total = ' + alerts_total);
  console.log('search_calls = ' + fake.calls);
  console.log('items_after_error = ' + items_after_error);
})();
