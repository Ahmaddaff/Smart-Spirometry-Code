// Nilai Terbaik dari Tiga — implementasi JavaScript

export function best_of_three(...args) {
  const [v]=args; return v.length?Math.max(...v):0;
}
