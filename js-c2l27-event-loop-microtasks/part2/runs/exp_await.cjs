async function inner() { console.log('inner before await'); await null; console.log('inner after await'); }
console.log('outer before call');
inner();
console.log('outer after call');
Promise.resolve().then(() => console.log('promise in main'));
