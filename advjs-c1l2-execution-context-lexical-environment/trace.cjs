function readConfig(path) {
  return parseConfig(path);
}
function parseConfig(path) {
  const text = path.trim();
  return JSON.parse(text).port;
}
function start() {
  return readConfig("   ");
}
console.log(start());
