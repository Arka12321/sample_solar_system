# 3D Solar System Simulation

> Animated 3D simulation of the inner and outer solar system using
> Matplotlib's 3D projection and `FuncAnimation`.

---

## Overview

This script simulates the orbital motion of **6 planets** (Mercury through
Saturn) around the Sun in three dimensions, accounting for each planet's
orbital inclination. It renders a 1200-frame MP4 animation with:

- Glowing Sun at the origin
- Inclined orbital paths for each planet
- Fading motion trails
- Saturn's rings
- Dark-space aesthetic

---

## Planets Included

| Planet  | Orbital Radius (AU) | Inclination | Color |
|---------|-------------------|-------------|-------|
| Mercury | 1.0 | 7.0° | Gray |
| Venus   | 1.8 | 3.4° | Pale gold |
| Earth   | 2.5 | 0.0° | Blue |
| Mars    | 3.5 | 1.9° | Red-orange |
| Jupiter | 5.5 | 1.3° | Brown-gold |
| Saturn  | 7.5 | 2.5° | Yellow (+ rings) |

> Note: orbital radii are scaled for visual clarity, not true AU distances.

---

## Requirements

```bash
pip install numpy matplotlib ffmpeg-python
```

You also need **FFmpeg** installed on your system:

- **Ubuntu/Debian:** `sudo apt install ffmpeg`
- **Mac:** `brew install ffmpeg`
- **Windows:** Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

---

## Usage

```bash
python solar_system.py
```

This renders all 1200 frames and saves the output as **`solar_system.mp4`**
in the current directory. Rendering progress is printed to the terminal.

### Customisation

| Variable | Location | Effect |
|----------|----------|--------|
| `TOTAL_FRAMES` | bottom of script | Longer value = longer video |
| `t = frame * 0.04` | inside `update()` | Increase to speed up planets |
| `TRAIL_LEN` | top of script | Number of trail points per planet |
| `fps=30` | `anim.save(...)` | Output frame rate |
| `dpi=100` | `anim.save(...)` | Output resolution |

---

## Output

- **File:** `solar_system.mp4`
- **Duration:** ~40 seconds at 30 fps (1200 frames)
- **Resolution:** depends on `dpi` setting (default 100 dpi → ~1000×800 px)

---

## File Structure

```
solar-system-3d/
├── README.md
├── solar_system.py   # Main simulation script
└── solar_system.mp4  # Generated animation (after running)
```


