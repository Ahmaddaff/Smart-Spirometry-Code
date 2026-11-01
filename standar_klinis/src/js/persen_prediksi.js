// Persen Prediksi — implementasi JavaScript

export function persen_prediksi(...args) {
  const [v,p]=args; return p?Math.round(v/p*1000)/10:0;
}
