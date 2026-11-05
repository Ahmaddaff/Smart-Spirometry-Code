// Tip Edukasi — implementasi JavaScript

export function edukasi_tip(...args) {
  const [z]=args; return {Hijau:'Pertahankan rutin harian.',Kuning:'Konsultasikan penggunaan inhaler.',Merah:'Segera hubungi dokter.'}[z]||'';
}
