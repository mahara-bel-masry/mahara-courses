// أدوات القياس: بيانات ثابتة عشان الناتج يطلع زي بعضه في كل تشغيل
const RAW=[118,41,44,39,43];
function mean(a){return a.reduce(function(s,x){return s+x;},0)/a.length;}
function median(a){const b=a.slice().sort(function(x,y){return x-y;});const m=Math.floor(b.length/2);return b.length%2?b[m]:(b[m-1]+b[m])/2;}
function spread(a){return Math.max.apply(null,a)-Math.min.apply(null,a);}
function dropOutliers(a){const b=a.slice().sort(function(x,y){return x-y;});const cut=Math.max(1,Math.floor(b.length/4));return b.slice(0,b.length-cut);}
module.exports={RAW:RAW,mean:mean,median:median,spread:spread,dropOutliers:dropOutliers};
