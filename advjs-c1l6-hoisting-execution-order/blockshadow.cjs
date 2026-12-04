let name = 'outer';
{
  try {
    console.log(name);
  } catch (e) {
    console.log(e.name, e.message);
  }
  let name = 'inner';
  console.log(name);
}
console.log(name);
