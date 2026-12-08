// إعدادات المشروع المحلي: العنوان المحلي بس، ومنفذ server ومنفذ التصحيح.
module.exports = {
  host: '127.0.0.1',
  port: 8651,
  inspectPort: 9351,
  entry: 'server.js',
  routes: ['/sum', '/ratio', '/health']
};
