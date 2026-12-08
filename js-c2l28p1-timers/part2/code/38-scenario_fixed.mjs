const form = { value: 'draft' };
let ticks = 0;
const id = setInterval(() => {
  ticks += 1;
  console.log('after save:', form.value);
  if (ticks === 3) {
    clearInterval(id);
    console.log('after ticks done:', ticks);
  }
}, 5);
form.value = 'saved';
