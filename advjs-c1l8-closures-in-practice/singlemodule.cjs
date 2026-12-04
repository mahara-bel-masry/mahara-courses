// الموديول بيتنفذ مرة واحدة، وكل من يستدعيه بياخد نفس النسخة
let loads = 0;

const configModule = (function () {
  loads += 1;
  const state = { mode: 'dev', retries: 3 };
  return { get: () => state };
})();

console.log(loads);
console.log(configModule.get() === configModule.get());
console.log(configModule.get().mode);
