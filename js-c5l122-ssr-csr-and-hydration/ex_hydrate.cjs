const d=require('./dom122.cjs');const root=d.el('div');const h=d.add(root,d.el('h1','Title'));const ul=d.add(root,d.el('ul'));['a','b','c'].forEach(function(t){d.add(ul,d.el('li',t));});
d.attach(h);d.attach(ul);
console.log('reused_nodes='+d.count(root));console.log('handlers='+d.handlers(root));console.log('html_bytes='+Buffer.byteLength(d.render(root)));
