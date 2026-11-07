// Bandingkan dengan Toleransi — implementasi JavaScript

export function assert_close(...args) {
  const [a,b,e]=args; return Math.abs(a-b)<=e;
}
