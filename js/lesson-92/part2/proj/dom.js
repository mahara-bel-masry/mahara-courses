function el(tag, attrs, children) {
  const node = { tag: tag, attrs: Object.assign({}, attrs || {}), children: [], listeners: {}, parent: null, text: '' };
  node.setAttribute = function (k, v) { node.attrs[k] = String(v); };
  node.getAttribute = function (k) { return Object.prototype.hasOwnProperty.call(node.attrs, k) ? node.attrs[k] : null; };
  node.appendChild = function (c) { c.parent = node; node.children.push(c); return c; };
  node.on = function (type, fn) { (node.listeners[type] = node.listeners[type] || []).push(fn); };
  node.click = function () { (node.listeners.click || []).forEach(function (fn) { fn(node); }); };
  node.textContent = function () {
    if (node.tag === '#text') { return node.text; }
    return node.children.map(function (c) { return c.textContent(); }).join('');
  };
  node.find = function (id) {
    if (node.attrs['data-testid'] === id) { return node; }
    for (let i = 0; i < node.children.length; i += 1) {
      const hit = node.children[i].find ? node.children[i].find(id) : null;
      if (hit) { return hit; }
    }
    return null;
  };
  node.findAll = function (id) {
    const hits = [];
    if (node.attrs['data-testid'] === id) { hits.push(node); }
    for (let i = 0; i < node.children.length; i += 1) {
      const c = node.children[i];
      if (c.findAll) { c.findAll(id).forEach(function (n) { hits.push(n); }); }
    }
    return hits;
  };
  (children || []).forEach(function (c) { node.appendChild(c); });
  return node;
}
function text(t) {
  const node = el('#text', {});
  node.text = String(t);
  return node;
}
module.exports = { el: el, text: text };
