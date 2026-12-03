var moduleVar = "module scope";
const vm = require("node:vm");
vm.runInThisContext('var scriptVar = "global scope";');
console.log("this.moduleVar:", this.moduleVar);
console.log("globalThis.scriptVar:", globalThis.scriptVar);
console.log("globalThis.moduleVar:", globalThis.moduleVar);
