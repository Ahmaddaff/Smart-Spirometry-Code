// Prediksi FVC — implementasi JavaScript

export function prediksi_fvc(...args) {
  const [a,b,c,t,u]=args; return Math.round((a+b*t+c*u)*1000)/1000;
}
