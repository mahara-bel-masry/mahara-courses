const p = require('./page.cjs');
const rec = p.load();
const c = rec.css;
console.log('css_files=' + c.files);
console.log('rules_total=' + c.rules_total);
console.log('rules_critical=' + c.rules_critical);
console.log('rules_unused=' + (c.rules_total - c.rules_critical));
console.log('unused_percent=' + Math.round(((c.rules_total - c.rules_critical) / c.rules_total) * 100));
