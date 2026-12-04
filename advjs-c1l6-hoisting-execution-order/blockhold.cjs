{
  let inside = 'block value';
  console.log(inside);
}
try {
  console.log(inside);
} catch (e) {
  console.log(e.name, e.message);
}
