// report.js - schedules an async report upload for the shop server.
function schedule(endpoint) {
  setTimeout(() => {
    const url = new URL(endpoint);
    console.log('posting to ' + url.host);
  }, 10);
}
module.exports = { schedule };
