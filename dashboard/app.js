/* Dashboard bootstrap. */
function renderMetrics(r) {
  const box = document.getElementById('metrics');
  box.innerHTML = '';
  for (const [key, [label, unit]] of Object.entries(METRIC_LABELS)) {
    const el = document.createElement('div');
    el.className = 'metric';
    el.innerHTML = `<div class="label">${label}</div><div class="value">${r[key] ?? '-'}`
      + `<span class="unit"> ${unit}</span></div>`;
    box.appendChild(el);
  }
  const interp = interpretRatio(r.fev1_fvc_pct || 0);
  const note = document.createElement('div');
  note.className = 'metric';
  note.innerHTML = `<div class="label">Interpretasi</div><div class="value" style="font-size:1.1rem">${interp.label}</div>`;
  box.appendChild(note);
}

function selectReading(r) {
  renderMetrics(r);
  const samples = r.samples || [];
  drawSeries('flowVolume', samples.map(s => ({ x: s.volume_l, y: s.flow_lps })), { color: '#0d9488' });
  drawSeries('volumeTime', samples.map(s => ({ x: s.t_ms / 1000, y: s.volume_l })), { color: '#0f766e' });
}

async function init() {
  const readings = await fetchReadings();
  renderHistory(readings);
  if (readings.length) selectReading(readings[readings.length - 1]);
  document.getElementById('refresh')?.addEventListener('click', init);
}
init();
