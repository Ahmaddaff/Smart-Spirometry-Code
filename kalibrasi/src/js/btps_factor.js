// Faktor Konversi BTPS — implementasi JavaScript

export function btps_factor(...args) {
  const [t,p]=args; return Math.round(((273.15+37)/(273.15+t))*((p-6.3)/(101.3-6.3))*1e4)/1e4;
}
