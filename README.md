<p align="center">
  <img src="assets/fig11_helderberg_night.gif" alt="Figure 11 — Helderberg ridge at night, obstruction beacons" width="760" />
</p>

<p align="center">
  <img src="assets/icon.jpg" alt="Kaila" width="72" height="72" />
</p>

<h1 align="center">KAILA</h1>

<p align="center">
  <strong>The Flight Simulator for broadcast engineers.</strong>
</p>

<p align="center">
  <sub>UHF television transmitter training simulator · technical reference · public preview</sub>
</p>

<p align="center">
  <img alt="Status" src="https://img.shields.io/badge/status-COMING%20SOON-f0a030?style=for-the-badge&labelColor=0b0e14" />
  <img alt="Client" src="https://img.shields.io/badge/client-Unreal%20Engine%205.8-3ec8e8?style=for-the-badge&labelColor=0b0e14" />
  <img alt="Authority" src="https://img.shields.io/badge/physics-Python-3ecf8e?style=for-the-badge&labelColor=0b0e14" />
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-d8e2f0?style=for-the-badge&labelColor=0b0e14" /></a>
</p>

<p align="center">
  <a href="https://coldbricks.github.io/kaila/">Technical brief (HTML)</a>
  ·
  <a href="docs/VISION.md">Vision</a>
  ·
  <a href="docs/BRAND.md">Brand notes</a>
  ·
  <a href="#figures">Figures</a>
</p>

---

## 1. General data

| Item | Value |
|:-----|:------|
| System type | Dual-mode UHF TV transmitter plant training simulator |
| Product name | Kaila |
| Presentation client | Unreal Engine 5.8 |
| Simulation authority | Python (local process) |
| Modes | Analog (NTSC/PAL-class) · Digital (8VSB / ATSC-class) |
| IPC | Schema-versioned control / telemetry bus (local) |
| GPU role | Optional acceleration (PIC beam, coverage, spectacle kernels) |
| Accuracy class | Training-plausible · **not** lab metrology · **not** on-air control |
| Author | David Lombardo ([coldbricks](https://github.com/coldbricks)) |
| Public status | Coming soon — this repository is the public technical surface |
| License | MIT |

> **WARNING.** Training digital twin only. Do not connect to operational transmitter plant control. Do not treat meters, coverage, or station stubs as certified measurements.

---

## 2. System description

Kaila is an end-to-end training system for UHF television transmitter facilities. The operator enters a facility representation, occupies the control position, and exercises plant procedures under a live physics model.

The system is split for correctness:

| Layer | Responsibility |
|:------|:---------------|
| Unreal Engine 5.8 | World, console, HUD, instruments presentation, operator presence |
| Python | RF chains, amplifier models, instruments math, scenarios, GPU kernels |
| Control bus | Controls downstream · telemetry upstream · versioned schema |
| Data | Station / site YAML stubs · DEM terrain · training scenarios |

RF math is not reimplemented in Blueprints. The presentation client consumes authority state.

```
Unreal (presentation)
        │  controls / telemetry
        ▼
Python (physics authority)
        │
        ├── analog chain
        ├── digital chain
        ├── amplifier models (tube-class / solid-state stubs)
        ├── instruments (meters, spectrum, constellation)
        └── GPU kernels (PIC, coverage, spectacle) [optional]
```

---

## 3. Operating modes

| Mode | Plant behavior (training model) |
|:-----|:--------------------------------|
| Analog | Baseband → RF chain · tube-class amplifier discipline · filament / HV / drive procedure space |
| Digital | 8VSB / ATSC-class chain · solid-state PA stubs · MER / constellation instrumentation |
| Site set | Multi-tower mountain farm + supporting sites (public-data parameterization) |
| Terrain | DEM-driven ridgeline coverage and multipath visualization |

Station parameters are training stubs derived from public filings. Operational use requires verification against primary sources and facility documentation.

---

## 4. Figures

### Figure 11 — Helderberg night ridge (animated)

<p align="center">
  <img src="assets/fig11_helderberg_night.gif" alt="Fig 11 Helderberg night" width="760" />
</p>

<p align="center"><sub>Fig. 11 — Helderberg escarpment at night · staggered obstruction beacons · city glow on the horizon</sub></p>

### Figure 12 — Tower farm beacons (animated)

<p align="center">
  <img src="assets/fig12_tower_beacons_night.gif" alt="Fig 12 night tower beacons" width="760" />
</p>

<p align="center"><sub>Fig. 12 — Night tower farm close-in · red L-864-class flash bloom · light shafts</sub></p>

### Figure 1 — System overview (animated)

<p align="center">
  <img src="assets/fig01_system_overview.gif" alt="Fig 1 system overview" width="760" />
</p>

<p align="center"><sub>Fig. 1 — Plant spectacle chain: beam · multipath · coverage · instruments · site</sub></p>

### Figure 2 — PIC beam cutaway (animated)

<p align="center">
  <img src="assets/fig02_pic_compare.gif" alt="Fig 2 PIC beam cutaway" width="760" />
</p>

<p align="center"><sub>Fig. 2 — Electron-beam PIC cutaway (live bunching path)</sub></p>

### Figure 3 — Instrument panel (animated)

<p align="center">
  <img src="assets/fig03_instruments.gif" alt="Fig 3 instruments" width="720" />
</p>

<p align="center"><sub>Fig. 3 — Operator instruments: spectrum, meters, digital quality glass</sub></p>

### Figure 4 — Mission control (animated)

<p align="center">
  <img src="assets/fig04_mission_control.gif" alt="Fig 4 mission control" width="720" />
</p>

<p align="center"><sub>Fig. 4 — Aggregate plant / coverage dashboard</sub></p>

### Figure 5 — Live bunching (animated)

<p align="center">
  <img src="assets/fig05_bunching_live.gif" alt="Fig 5 bunching" width="720" />
</p>

<p align="center"><sub>Fig. 5 — Live electron bunching cutaway (GPU PIC path)</sub></p>

### Figure 6 — Particle stream (animated)

<p align="center">
  <img src="assets/fig06_particle_stream.gif" alt="Fig 6 particle stream" width="720" />
</p>

<p align="center"><sub>Fig. 6 — Particle-stream beam spectacle</sub></p>

### Figure 7 — Coverage map (animated)

<p align="center">
  <img src="assets/fig07_coverage_map.gif" alt="Fig 7 coverage" width="720" />
</p>

<p align="center"><sub>Fig. 7 — Terrain coverage visualization</sub></p>

### Figure 8 — Tower site (animated)

<p align="center">
  <img src="assets/fig08_tower_site.gif" alt="Fig 8 tower site" width="720" />
</p>

<p align="center"><sub>Fig. 8 — Mountain tower farm site presentation</sub></p>

### Figure 9 — Control room (animated)

<p align="center">
  <img src="assets/fig09_control_room.gif" alt="Fig 9 control room" width="720" />
</p>

<p align="center"><sub>Fig. 9 — Control room / console environment</sub></p>

### Figure 10 — Multipath field (animated)

<p align="center">
  <img src="assets/fig10_multipath.gif" alt="Fig 10 multipath" width="720" />
</p>

<p align="center"><sub>Fig. 10 — Multipath ray field over terrain</sub></p>

Source stills and alternate encodings: [`assets/`](assets/).

---

## 5. Operator sequence (target public build)

| Step | Action | Expected training outcome |
|:----:|:-------|:--------------------------|
| 1 | Boot plant (analog or digital path) | Stable authority process + client telemetry |
| 2 | Apply startup procedure | Safe warm-up / chain enable discipline |
| 3 | Adjust drive / tune / load parameters | Meter and spectrum response |
| 4 | Observe VSWR / reflection behavior | Fault recognition under load scenarios |
| 5 | Switch or compare modes | Analog ↔ digital plant literacy |
| 6 | Run scenario pack | Repeatable drills (startup, ice/VSWR, arc recovery, multi-tower balance) |

Scenario definitions ship as data files in the private tree; public packaging is pending.

---

## 6. Architecture constraints

| Constraint | Rule |
|:-----------|:-----|
| Authority | Python owns plant state |
| Presentation | Unreal renders; does not invent RF math |
| Schema | Versioned controls and telemetry |
| Hardware link | Local training only — no on-air plant interface |
| Accuracy language | Training-plausible; not certified |

---

## 7. Release status

| Track | State |
|:------|:------|
| Physics core | Implemented (private) |
| UE 5.8 client | Implemented (private) |
| GPU PIC / spectacle path | Implemented (private; hardware-dependent) |
| This public repository | Coming-soon surface (manual, figures, brand) |
| Public source / demo build | Not yet published |

Star and watch [coldbricks/kaila](https://github.com/coldbricks/kaila) for release signals.

---

## 8. Honesty bar

| Claim | Status |
|:------|:------:|
| Training twin | Yes |
| Lab-certified metrology | No |
| On-air / remote transmitter control | No |
| Public-data station stubs | Yes (verify before operational use) |
| Facility-exact twin of a specific rack | No |

---

## 9. Legal

Copyright © 2026 **David Lombardo** ([coldbricks](https://github.com/coldbricks)) and contributors.  
License: [MIT](LICENSE).

---

<p align="center">
  <img src="assets/banner.jpg" alt="Kaila" width="100%" />
</p>

<p align="center">
  <strong>Kaila</strong> — The Flight Simulator for broadcast engineers.<br/>
  <sub>Created by David Lombardo · Coming soon.</sub>
</p>
