// Kelulusan Kalibrasi — implementasi JavaScript

export function kalibrasi_lulus(...args) {
  return Math.abs(volumetric_error(args[0],args[1]))<=3.0;
}
