
# CFD Analysis Report — Swimming Head-Mounted Device Comparison
## v2  (Y+=Forward, Z+=Up, U∞=1.5 m/s, Water ρ=997 kg/m³)

---
## Model Geometry

| Property | Hammerhead | VR HMD (Quest 3) |
|----------|-----------|-----------------|
| Y-extent (streamwise) | 11.5 cm | 10.6 cm |
| Frontal area (0°) | 52.2 cm² | 173.3 cm² |
| Wetted area | 421.6 cm² | 715.5 cm² |
| Reynolds number | 1.72e+05 | 1.59e+05 |
| ITTC-57 Cf | 0.00716 | 0.00732 |
| Drag coeff Cd (0°) | 0.421 | 1.321 |

---
## 1. Straight Swimming (Yaw=0°, Pitch=0°)

- **Hammerhead drag** : 2.4661 N
- **VR HMD drag**     : 25.6918 N
- **Difference**      : Hammerhead is **90.4% lower** than VR HMD

→ The Hammerhead design achieves **90.4% lower hydrodynamic resistance** in straight swimming.
This is attributable to its smaller frontal area (52.2 cm² vs 173.3 cm²)
and lower drag coefficient (Cd=0.421 vs 1.321).

---
## 2. Yaw Rotation ±15° (Head Turning / Breathing Stroke)

| Force/Moment | HH Yaw+15° | HMD Yaw+15° | HH vs HMD |
|---|---|---|---|
| Drag (N) | 2.6512 | 24.6742 | -89.3% |
| \|Side Force\| (N) | 0.5148 | 2.3082 | -77.7% |
| \|Yaw Moment Mz\| (Nm) | 0.0390 | 0.1458 | -73.2% |

**At Yaw=+15° (head turns to the swimmer's left):**
- VR HMD lateral (side) force = 2.3082 N;
  Hammerhead = 0.5148 N
  → Hammerhead generates 78% less lateral force
- Yaw moment Mz: HMD=0.1458 Nm, HH=0.0390 Nm
  → Hammerhead reduces yaw moment by 73%

---
## 3. Pitch Rotation ±15° (Head Tilt — Look Up / Look Down)

| Force/Moment | HH Pitch+15° | HMD Pitch+15° | HH Pitch-15° | HMD Pitch-15° |
|---|---|---|---|---|
| Drag (N) | 3.3508 | 23.7868 | 4.7699 | 26.4926 |
| Lift (N) | 4.0309 | -2.8562 | -5.9128 | -0.7296 |
| \|My\| (Nm) | 0.0044 | 0.0053 | 0.0055 | 0.0001 |

**Drag at Pitch=−15° (look down, common in freestyle stroke):**
→ HH = 4.7699 N vs HMD = 26.4926 N  (-82.0% for HH)

---
## 4. Biomechanical Impact Assessment

### 4.1 Drag-Induced Neck Loading (Straight Swimming)

Assuming attachment point ~0.30 m from swimmer's centre of rotation (C7 vertebra):

| | Hammerhead | VR HMD |
|--|--|--|
| Device drag | 2.4661 N | 25.6918 N |
| Body pitch moment (drag × 0.30 m) | 0.7398 Nm | 7.7075 Nm |

Reference: neck extensor muscles fatigue threshold ≈ 2–5 Nm sustained
(Netto et al., 2009; Strimpakos et al., 2005).

→ VR HMD exceeds or approaches the neck fatigue threshold; Hammerhead remains below.

### 4.2 Yaw Moment During Breathing (Head Turning)

Every breathing stroke in freestyle requires ~60–70° yaw.
Here we assess the ±15° intermediate angle:

- Hammerhead |Mz| = 0.0390 Nm at yaw=+15°
- VR HMD     |Mz| = 0.1458 Nm at yaw=+15°

The cervical rotator muscles (sternocleidomastoid, splenius capitis) must
overcome this resisting torque every stroke cycle.
At 60 strokes/min over a 30-min workout: ≈ 1800 breathing actions.
→ Lower Mz for the Hammerhead reduces cumulative rotational fatigue.

### 4.3 Lateral Force During Breathing

At yaw=+15°, the lateral (side) force tends to yaw the swimmer's body:

- Hammerhead side force = 0.5148 N  → smaller than HMD
- VR HMD     side force = 2.3082 N

A larger lateral force at the head must be counteracted by core/trunk
muscles (obliques, transversus abdominis, erector spinae) to maintain
straight-line swimming trajectory — especially relevant for open-water
swim where no lane rope provides tactile feedback.

### 4.4 Pitch Moment — Neck Flexor/Extensor Balance

During freestyle the face is angled ~20° downward (resting pitch).
At pitch=−15° (looking slightly down, representative case):

- HH pitch moment |My| = 0.0055 Nm
- HMD pitch moment |My| = 0.0001 Nm

→ Hammerhead shows larger |My|, indicating greater neck extensor demand for the Hammerhead design.

### 4.5 Lift Force — Effect on Body Buoyancy Balance

Upward lift helps maintain horizontal posture (reduces hip-drop tendency):

| Condition | HH Lift (N) | HMD Lift (N) |
|---|---|---|
| Straight | -1.1280 | -2.1178 |
| Pitch+15° (look up) | 4.0309 | -2.8562 |
| Pitch-15° (look down) | -5.9128 | -0.7296 |

Positive lift assists buoyancy; negative lift increases hip-drop moment.

---
## 5. Summary & Design Recommendations

1. **Drag**: Hammerhead achieves 90.4% lower resistance in straight swimming (Cd=0.42 vs 1.32).
   This translates directly to reduced energy expenditure per stroke cycle.

2. **Yaw stability**: Hammerhead shows lower yaw moment during head turns, reducing
   cervical rotator muscle demand during breathing strokes.

3. **Lateral forces**: The HMD's boxy profile generates
   smaller lateral force at yaw angles, requiring more core stabilisation.

4. **Neck fatigue risk**: The VR HMD generates 7.71 Nm body-pitch moment
   (drag × moment arm) vs Hammerhead 0.74 Nm.
   For extended swimming sessions (>20 min), this difference in neck extensor
   loading is biomechanically significant.

5. **Target specifications** (recommended for wearable swim devices):
   - Cd ≤ 0.50 at 0° (competitive), ≤ 0.80 (recreational)
   - |Mz| ≤ 0.05 Nm at ±15° yaw
   - Body pitch moment ≤ 1.5 Nm at straight swimming
