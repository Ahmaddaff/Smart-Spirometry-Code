/* API client with sample-data fallback for offline demo. */
const API_BASE = '';

async function fetchReadings() {
  try {
    const res = await fetch(API_BASE + '/api/readings');
    if (!res.ok) throw new Error('HTTP ' + res.status);
    const data = await res.json();
    setConn(true);
    return data;
  } catch (e) {
    setConn(false);
    return loadSampleData();
  }
}

async function loadSampleData() {
  try {
    const res = await fetch('sample-data.json');
    return await res.json();
  } catch (e) { return []; }
}

function setConn(online) {
  const el = document.getElementById('conn');
  if (el) el.textContent = online ? '● Terhubung' : '● Offline (contoh)';
}
