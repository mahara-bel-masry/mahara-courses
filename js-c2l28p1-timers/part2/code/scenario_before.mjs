const form = { value: 'draft' };
const snapshot = form.value;
let ticks = 0;
const id = setInterval(() => {
  ticks += 1;
  console.log('before save:', snapshot);
  if (ticks === 3) {
    clearInterval(id);
    console.log('before ticks done:', ticks);
  }
}, 5);
form.value = 'saved';
