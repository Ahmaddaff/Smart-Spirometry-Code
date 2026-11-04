// Durasi Ekspirasi — implementasi JavaScript

export function durasi_detik(...args) {
  const [sr,n]=args; return sr?Math.round(n/sr*100)/100:0;
}
