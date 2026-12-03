function build(first = second, second = 'value') {
  return first;
}
try {
  console.log(build());
} catch (e) {
  console.log(e.name, e.message);
}
