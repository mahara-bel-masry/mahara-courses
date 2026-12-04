'use strict';
// تحديث بدون تغيير الأصل، والفروع اللي ما اتغيرتش بتتشارك
const old = { user: { name: 'Ali', tags: ['a'] }, ui: { dark: false } };
const mid = { ...old, user: { ...old.user, name: 'Omar' } };
console.log(old.user.name, mid.user.name);
console.log(mid.ui === old.ui, mid.user.tags === old.user.tags, mid.user === old.user);
const latest = { ...mid, user: { ...mid.user, tags: [...mid.user.tags, 'b'] } };
console.log(mid.user.tags, latest.user.tags, latest.ui === old.ui);
