const vm = require("node:vm");
vm.runInThisContext('var inScript = "attached to globalThis"; let notGlobal = "script scope only";');
console.log("globalThis.inScript:", globalThis.inScript);
console.log("globalThis.notGlobal:", globalThis.notGlobal);
console.log("globalThis === global:", globalThis === global);
