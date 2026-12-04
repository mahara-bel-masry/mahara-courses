// partial application بـbind: تثبيت أول باراميتر وترك الباقي
function greet(greeting, name) {
  return greeting + ', ' + name;
}
const hi = greet.bind(null, 'أهلاً');
const hello = greet.bind(null, 'مرحباً');
console.log(hi('سارة'));
console.log(hello('سارة'));
console.log(hi.length);
