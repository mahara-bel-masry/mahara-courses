// شيم بسيط للدوم: عقدة فيها نوع ونص وأولاد وعدد هاندلرز
function el(tag,text){return {tag:tag,text:text||'',children:[],handlers:0};}
function add(parent,child){parent.children.push(child);return child;}
function attach(node){node.handlers+=1;return node.handlers;}
function render(node){let s='<'+node.tag+'>'+(node.text||'');for(const c of node.children){s+=render(c);}return s+'</'+node.tag+'>';}
function count(node){return 1+node.children.reduce(function(a,c){return a+count(c);},0);}
function handlers(node){return node.handlers+node.children.reduce(function(a,c){return a+handlers(c);},0);}
module.exports={el:el,add:add,attach:attach,render:render,count:count,handlers:handlers};
