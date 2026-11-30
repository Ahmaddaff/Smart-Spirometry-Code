/* Lightweight canvas chart helpers — no external chart library required. */
function drawSeries(canvasId, points, opts = {}) {
  const canvas = document.getElementById(canvasId);
  if (!canvas || !points.length) return;
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  canvas.width = rect.width * dpr;
  canvas.height = rect.height * dpr;
  const ctx = canvas.getContext('2d');
  ctx.scale(dpr, dpr);
  const w = rect.width, h = rect.height, pad = 28;
  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = '#ccfbf1'; ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i++) {
    const y = pad + (h - 2 * pad) * i / 4;
    ctx.beginPath(); ctx.moveTo(pad, y); ctx.lineTo(w - pad, y); ctx.stroke();
  }
  const xs = points.map(p => p.x), ys = points.map(p => p.y);
  const minX = Math.min(...xs), maxX = Math.max(...xs) || 1;
  const minY = Math.min(0, ...ys), maxY = Math.max(...ys) || 1;
  const X = x => pad + (x - minX) / (maxX - minX || 1) * (w - 2 * pad);
  const Y = y => h - pad - (y - minY) / (maxY - minY || 1) * (h - 2 * pad);
  ctx.strokeStyle = opts.color || '#0f766e'; ctx.lineWidth = 2.5;
  ctx.beginPath();
  points.forEach((p, i) => i ? ctx.lineTo(X(p.x), Y(p.y)) : ctx.moveTo(X(p.x), Y(p.y)));
  ctx.stroke();
}
