# Sources FE 1.3 (fetched Nov 28 2026)
Vite guide https://vite.dev/guide/ : "Vite requires Node.js version 20.19+, 22.12+."; dev server + build command bullets; "index.html is front-and-central instead of being tucked away inside public"
npm package.json https://docs.npmjs.com/cli/v11/configuring-npm/package-json : "Consider also setting "private": true to prevent accidental publication."
npm package-lock https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json : "automatically generated for any operations where npm modifies either the node_modules tree, or package.json..." and "guaranteed to install exactly the same dependencies"
npm ci https://docs.npmjs.com/cli/v11/commands/npm-ci : "If a node_modules is already present, it will be automatically removed before npm ci begins its install."
npm folders https://docs.npmjs.com/cli/v11/configuring-npm/folders : "Local install (default): puts stuff in ./node_modules of the current package root."
Docs are npm v11; lab ran npm 10.9.9 (not compared).
Common knowledge, not verified here (labelled): caret meaning, Ctrl+C, strictPort behaviour, npm install with only package.json, live edit in dev server.
