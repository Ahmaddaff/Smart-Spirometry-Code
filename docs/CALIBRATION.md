# Calibration Procedure

Accurate spirometry depends on two calibrations: **zero offset** and
**orifice gain**.

## 1. Zero offset

With the mouthpiece open to ambient air and no flow, sample 200 readings
at 100 Hz. Store the mean differential pressure as `P_ZERO` in `config.h`.

## 2. Orifice gain

Flow through a differential orifice follows:

```
Q = C * sqrt(2 * deltaP / rho)
```

where `C` is the discharge coefficient, `rho` is air density (~1.225 kg/m^3),
and `deltaP` is pressure in Pa. Determine `C` using a known calibration
flow (e.g. a 3 L syringe pushed over exactly 1 s -> 3 L/s) and solve for C.

## 3. Volume integration

```
V(t) = integral Q(t) dt
```

Use trapezoidal integration over the constant `DT_MS` sample interval.
Reset the integrator at the start of every maneuver.

## 4. Verification

Compare against a commercial spirometer; aim for < 5% error on FVC and FEV1
for a healthy adult reference maneuver.
