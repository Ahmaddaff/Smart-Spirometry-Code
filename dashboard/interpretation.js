/* Human-readable interpretation of FEV1/FVC ratio (educational only). */
function interpretRatio(pct) {
  if (pct >= 70) return { label: 'Normal', tone: 'ok' };
  if (pct >= 60) return { label: 'Pola obstruktif ringan', tone: 'warn' };
  return { label: 'Perlu evaluasi lanjutan', tone: 'warn' };
}

const METRIC_LABELS = {
  fev1_l: ['FEV1', 'L'],
  fvc_l: ['FVC', 'L'],
  pef_lps: ['PEF', 'L/s'],
  fev1_fvc_pct: ['FEV1/FVC', '%']
};
