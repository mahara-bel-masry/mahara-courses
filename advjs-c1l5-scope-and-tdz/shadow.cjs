let name = 'outer';
{
  let name = 'inner';
  console.log(name);
}
console.log(name);
