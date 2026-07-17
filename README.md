<p align="center">
  <img src="assets/hero_montage.gif" alt="Kaila spectacle montage — beam, coverage, tower farm" width="720" />
</p>

<p align="center">
  <img src="assets/icon.jpg" alt="Kaila mark" width="88" height="88" />
</p>

<h1 align="center">KAILA</h1>

<p align="center">
  <strong>K</strong>lystron-<strong>A</strong>ware <strong>I</strong>mmersive <strong>L</strong>earning <strong>A</strong>pparatus
</p>

<p align="center">
  <strong>The Flight Simulator for broadcast engineers.</strong><br/>
  <sub>Walk into the transmitter plant. Sit at the console. Own the beam.</sub>
</p>

<p align="center">
  <img alt="Status" src="https://img.shields.io/badge/status-COMING%20SOON-f0a030?style=for-the-badge&labelColor=0b0e14" />
  <img alt="Stack" src="https://img.shields.io/badge/stack-Python%20·%20Unreal%205.8%20·%20CUDA-3ec8e8?style=for-the-badge&labelColor=0b0e14" />
  <img alt="Mode" src="https://img.shields.io/badge/modes-Analog%20%2B%20Digital-3ecf8e?style=for-the-badge&labelColor=0b0e14" />
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-d8e2f0?style=for-the-badge&labelColor=0b0e14" /></a>
</p>

<p align="center">
  <a href="https://coldbricks.github.io/kaila/"><b>★ Open the launch page →</b></a>
  &nbsp;·&nbsp;
  <a href="#the-name">The name</a>
  &nbsp;·&nbsp;
  <a href="#what-is-kaila">What is it</a>
  &nbsp;·&nbsp;
  <a href="#spectacle">Spectacle</a>
  &nbsp;·&nbsp;
  <a href="#status">Status</a>
  &nbsp;·&nbsp;
  <a href="#star-for-launch">Star for launch</a>
</p>

---

> **TRAINING DIGITAL TWIN — NOT FOR ON-AIR.**  
> Kaila is a training-plausible simulator. It is **not** lab metrology and **not** operational transmitter control.

---

## The name

**KAILA** is not a random cool string. It is a machine you can say out loud:

| | | |
|:---:|:---|:---|
| **K** | **Klystron-aware** | Tube-world physics is first-class — cavities, bunching, filament discipline |
| **A** | **Aware** | The plant *understands* behavior; it is not a black-box RF slider |
| **I** | **Immersive** | Unreal presence — you are in the bay |
| **L** | **Learning** | Training twin. Scenarios. Knowledge that does not retire |
| **A** | **Apparatus** | Hardware-honest language: a plant you operate |

> **Klystron-Aware Immersive Learning Apparatus**

*(Other backronyms live in [docs/BRAND.md](docs/BRAND.md) if you want the alternate flavors.)*

---

## What is Kaila

**Kaila** is a production-grade **UHF television transmitter training simulator**.

You enter a photoreal (or greybox-first) recreation of a mountain-top transmitter facility. You sit at the control console. You bring up **analog** and **digital** plants the way a real engineer would — filament warm-up, cavity tune, VSWR discipline, MER / constellation, coverage over real terrain.

Built for people who care how the air gets made:

- Broadcast engineers learning (or re-learning) the plant  
- Schools teaching the analog → digital transition  
- Operators preserving institutional knowledge before it walks out the door  
- Anyone who always wanted a *transmitter* sim, not another flight deck  

Think **Microsoft Flight Simulator energy**, aimed at **UHF TV transmitters**.

---

## Dual-mode plant

| World | What you operate |
|:------|:-----------------|
| **Analog** | NTSC / PAL-class chains, klystron / IOT-style amp models, filament → HV → RF discipline |
| **Digital** | 8VSB / ATSC-class chains, constellation & MER instruments, solid-state PA stubs |
| **Sites** | Multi-tower mountain farm + supporting sites (training-parameterized from public filings) |
| **Terrain** | Capital-district-scale coverage and multipath spectacle over DEM-driven ridgelines |

Station parameters are **training-plausible** stubs derived from **public** data. Always verify operational numbers from primary sources.

---

## Architecture (the honest split)

```text
┌─────────────────────────────────────┐
│   Unreal Engine 5.8  —  Kaila UI    │
│   building · console · HUD · world  │
└─────────────────┬───────────────────┘
                  │  telemetry / controls
┌─────────────────▼───────────────────┐
│   Python  —  physics authority      │
│   RF chains · amps · instruments    │
│   GPU PIC · coverage · scenarios    │
└─────────────────────────────────────┘
```

- **Python owns the physics.** No RF math in Blueprints.  
- **Unreal owns presence.** You are *in* the plant.  
- **Schema-versioned control bus.** Controls down, meters & spectrum up.  
- **GPU optional, spectacular when present.** Particle-in-cell beam cutaways, terrain rays, mission-control dashboards.  

---

## Spectacle

<p align="center">
  <img src="assets/beam_bunching.gif" alt="Live electron bunching cutaway" width="48%" />
  <img src="assets/particle_beam.gif" alt="Particle beam spectacle" width="48%" />
</p>
<p align="center">
  <sub>Electron bunching & particle beam — GPU PIC energy, animated</sub>
</p>

<p align="center">
  <img src="assets/coverage_fly.gif" alt="Coverage flyover" width="72%" />
</p>
<p align="center">
  <sub>Coverage over terrain — the airwaves, made visible</sub>
</p>

<p align="center">
  <img src="assets/tower_farm.gif" alt="Tower farm Ken Burns" width="48%" />
  <img src="assets/control_room.gif" alt="Control room Ken Burns" width="48%" />
</p>
<p align="center">
  <sub>Tower farm · control room — the site and the glass</sub>
</p>

<p align="center">
  <img src="assets/rays_multipath.png" alt="Multipath rays" width="48%" />
  <img src="assets/instruments.png" alt="Instrument panel" width="48%" />
</p>
<p align="center">
  <sub>Multipath rays · instruments — MER, spectrum, meters</sub>
</p>

<p align="center">
  <img src="assets/mission_control.png" alt="Mission control dashboard" width="72%" />
</p>
<p align="center">
  <sub>Mission-control dashboard — the big picture</sub>
</p>

Still frames and loop sources also live under [`assets/`](assets/) (PNG + MP4).

---

## What you will do (launch day)

1. **Boot the plant** — warm the tube world, or bring up the solid-state digital chain  
2. **Tune for real consequences** — cavities, drive, reflection, efficiency  
3. **Read the glass** — spectrum, power meters, VSWR, MER, constellation  
4. **Walk scenarios** — safe startup, ice loading / VSWR, arc recovery, multi-tower balance  
5. **See the beam** — cutaways and coverage that make RF *visible*  

Training scenarios ship as data. The plant is the teacher.

---

## Status

| Track | State |
|:------|:------|
| Python physics core | **Live in private** — chains, instruments, GPU PIC, scenarios |
| Unreal client (UE 5.8) | **Live in private** — greybox bay → photoreal site pipeline |
| Public source drop | **Coming soon** — this repo is the launch surface |
| Docs & training packs | **In progress** |
| First public demo build | **Not yet** — star below to get notified when it drops |

This public repository is the **coming-soon surface** for Kaila: brand, vision, spectacle loops, and launch signals. The full sim codebase is not published here yet.

---

## Star for launch

If this should exist in the world:

**→ [Star this repo](https://github.com/coldbricks/kaila)**  
**→ Watch releases** when the first public build ships  

No mailing list. No dark patterns. Just a star and a watch if you want the signal when the doors open.

<p align="center">
  <a href="https://coldbricks.github.io/kaila/"><img alt="Launch page" src="https://img.shields.io/badge/OPEN-launch%20page-f0a030?style=for-the-badge&labelColor=0b0e14" /></a>
  <a href="https://github.com/coldbricks/kaila/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/coldbricks/kaila?style=for-the-badge&labelColor=0b0e14&color=3ec8e8" /></a>
</p>

---

## Stack (public facts)

| Layer | Tech |
|:------|:-----|
| Presentation | Unreal Engine 5.8 |
| Physics authority | Python |
| GPU spectacle | CUDA-class PIC / coverage kernels (when hardware allows) |
| Control bus | Schema-versioned JSON over local IPC |
| Data | YAML stations / sites · DEM terrain · training scenarios |
| License (this surface) | MIT |

---

## Honesty bar

| Claim | Reality |
|:------|:--------|
| Training twin | **Yes** — built to teach plant behavior |
| Lab-certified metrology | **No** |
| On-air / remote transmitter control | **No — never the point** |
| Station numbers | **Public-data stubs for training** — verify before any operational use |
| “Works on my mountain” | Your facility differs. Treat Kaila as a trainer, not a twin of your exact rack |

---

## Legal

Copyright © 2026 [coldbricks](https://github.com/coldbricks) and Kaila contributors.  
Released under the [MIT License](LICENSE).

Product name **Kaila** — *Klystron-Aware Immersive Learning Apparatus*.

---

<p align="center">
  <img src="assets/banner.jpg" alt="Kaila atmospheric banner" width="100%" />
</p>

<p align="center">
  <sub>Built for people who still care when the filament light comes up.</sub><br/>
  <strong>Kaila — coming soon.</strong>
</p>
