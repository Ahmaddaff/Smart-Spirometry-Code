// Bandingkan Golden Output — implementasi JavaScript

export function golden_compare(...args) {
  const [a,g,e]=args; return assert_close(a,g,e);
}
