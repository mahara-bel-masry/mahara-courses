if (true) {
  try {
    console.log(inside);
  } catch (e) {
    console.log(e.name, e.message);
  }
  let inside = 'branch value';
  console.log(inside);
}
