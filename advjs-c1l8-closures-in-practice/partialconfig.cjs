// partial application للتهيئة: إعداد ثابت ودالة جاهزة
function makeLogger(level, prefix, message) {
  return '[' + level + '] ' + prefix + ': ' + message;
}
const logError = makeLogger.bind(null, 'error', 'api');
const logInfo = makeLogger.bind(null, 'info', 'api');
console.log(logError('فشل الاتصال'));
console.log(logInfo('تم الاتصال'));
