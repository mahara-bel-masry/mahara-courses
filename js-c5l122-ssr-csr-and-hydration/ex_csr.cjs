const d=require('./dom122.cjs');const root=d.el('div');const h=d.add(root,d.el('h1','Title'));const ul=d.add(root,d.el('ul'));['a','b','c'].forEach(function(t){d.add(ul,d.el('li',t));});
console.log('root_before=0');console.log('nodes='+d.count(root));console.log('html_after='+Buffer.byteLength(d.render(root)));
