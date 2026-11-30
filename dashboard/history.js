/* Render the maneuver history list. */
function renderHistory(readings) {
  const box = document.getElementById('history');
  if (!box) return;
  box.innerHTML = '';
  if (!readings.length) {
    box.innerHTML = '<p class="flag">Belum ada maneuver. Hubungkan perangkat atau gunakan data contoh.</p>';
    return;
  }
  readings.slice().reverse().forEach(r => {
    const row = document.createElement('div');
    row.className = 'row';
    const flag = r.quality_ok ? '' : '<span class="flag">⚠ ' + (r.quality_issues || []).join(', ') + '</span>';
    row.innerHTML = `<span><strong>${r.deviceId || 'Demo'}</strong> · ${r.date || ''}</span>`
      + `<span>FEV1 ${r.fev1_l} L · FVC ${r.fvc_l} L ${flag}</span>`;
    row.addEventListener('click', () => selectReading(r));
    box.appendChild(row);
  });
}
