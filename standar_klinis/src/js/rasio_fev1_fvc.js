// Rasio FEV1/FVC — implementasi JavaScript

export function rasio_fev1_fvc(...args) {
  const [f,fvc]=args; return fvc?Math.round(f/fvc*1000)/10:0;
}
