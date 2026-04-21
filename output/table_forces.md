# Hydrodynamic Force & Moment Comparison

> **Setup**: Water (ρ=997 kg/m³, ν=1.004×10⁻⁶ m²/s), U∞=1.5 m/s,  Q∞=1121.6 Pa  
> **Method**: Modified Newtonian pressure theory + ITTC-57 turbulent friction  
> **Coords**: Y+=Forward, Z+=Up, water flows +Y→−Y

## Geometry Summary

| Property | Hammerhead | VR HMD |
|----------|-----------|--------|
| Streamwise length (Y-extent) | 11.5 cm | 10.6 cm |
| Frontal area (0°) | 52.2 cm² | 173.3 cm² |
| Wetted area | 421.6 cm² | 715.5 cm² |
| Reynolds number | 1.72e+05 | 1.59e+05 |
| Cf (ITTC-57) | 0.00716 | 0.00732 |

## Force & Moment Results

| Condition | Model | Drag (N) | Lift (N) | Side (N) | Mx (Nm) | My (Nm) | Mz (Nm) | A_front (cm²) |
|-----------|-------|:--------:|:--------:|:--------:|:-------:|:-------:|:-------:|:-------------:|
| Straight | Hammerhead | 2.4661 | -1.1280 | 0.0129 | -0.0249 | -0.0052 | -0.0067 | 52.24 |
| Straight | VR HMD | 25.6918 | -2.1178 | -0.0133 | -0.0189 | -0.0016 | 0.0105 | 173.34 |
| Yaw+15° | Hammerhead | 2.6512 | -0.8720 | -0.5148 | -0.0198 | -0.0226 | -0.0390 | 53.21 |
| Yaw+15° | VR HMD | 24.6742 | -1.9141 | 2.3082 | -0.0226 | 0.0148 | -0.1458 | 180.38 |
| Yaw-15° | Hammerhead | 2.6575 | -1.3456 | 0.5021 | -0.0199 | 0.0082 | 0.0252 | 53.42 |
| Yaw-15° | VR HMD | 24.6739 | -1.9181 | -2.3075 | -0.0246 | -0.0199 | 0.1661 | 179.70 |
| Pitch+15° | Hammerhead | 3.3508 | 4.0309 | -0.2233 | 0.0452 | -0.0044 | -0.0125 | 64.95 |
| Pitch+15° | VR HMD | 23.7868 | -2.8562 | 0.0095 | -0.0716 | -0.0053 | 0.0085 | 173.09 |
| Pitch-15° | Hammerhead | 4.7699 | -5.9128 | 0.2394 | -0.0942 | -0.0055 | -0.0012 | 74.32 |
| Pitch-15° | VR HMD | 26.4926 | -0.7296 | 0.0193 | 0.0452 | 0.0001 | 0.0119 | 189.78 |