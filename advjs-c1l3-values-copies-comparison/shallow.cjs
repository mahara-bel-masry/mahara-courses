const cfg = { name: 'app', db: { host: 'local' } };
const copy = { ...cfg };
copy.db.host = 'prod';
console.log(cfg.db.host, copy.db.host);
console.log(cfg === copy);
