// Bersihkan Nama Pasien — implementasi JavaScript

export function sanitize_nama(...args) {
  const [s]=args; return String(s).trim().replace(/\s+/g,' ').slice(0,60);
}
