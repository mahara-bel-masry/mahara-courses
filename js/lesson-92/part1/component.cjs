'use strict';
// مكوّن خانة البحث: بيعتمد على دالة بحث متسلّمة له (زي درس Dependency injection).
function createSearchBox({ root, search, labels }) {
  const form = root.ownerDocument.createElement('form');
  form.setAttribute('role', 'search');

  const input = root.ownerDocument.createElement('input');
  input.setAttribute('type', 'search');
  input.setAttribute('aria-label', labels.search);

  const button = root.ownerDocument.createElement('button');
  button.setAttribute('type', 'submit');
  button.textContent = labels.submit;

  const status = root.ownerDocument.createElement('p');
  status.setAttribute('role', 'status');

  const list = root.ownerDocument.createElement('ul');
  list.setAttribute('aria-label', labels.results);

  form.append(input, button);
  root.append(form, status, list);

  let pending = 0;
  let calls = 0;

  function render(items) {
    list.replaceChildren();
    for (const item of items) {
      const li = root.ownerDocument.createElement('li');
      li.textContent = item;
      list.append(li);
    }
  }

  function alert(message) {
    const p = root.ownerDocument.createElement('p');
    p.setAttribute('role', 'alert');
    p.textContent = message;
    root.append(p);
  }

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const query = input.value.trim();
    if (query === '') {
      status.textContent = labels.status_empty;
      alert(labels.status_empty);
      render([]);
      return;
    }
    pending += 1;
    calls += 1;
    status.textContent = labels.status_pending;
    try {
      const items = await search(query);
      pending -= 1;
      status.textContent = 'لقينا ' + items.length + ' نتائج';
      render(items);
    } catch (error) {
      pending -= 1;
      status.textContent = labels.status_error;
      alert(labels.status_error);
      render([]);
    }
  });

  return {
    input,
    button,
    status,
    list,
    get calls() { return calls; },
    get pending() { return pending; },
  };
}

module.exports = { createSearchBox };
