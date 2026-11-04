// Skor Kualitas 0-100 — implementasi JavaScript

export function skor_kualitas(...args) {
  const [d,p,s,r]=args; return 25*(+d)+25*(+p)+25*(+s)+25*(+r);
}
