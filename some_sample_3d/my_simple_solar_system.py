import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['animation.embed_limit'] = 100
from matplotlib.animation import FuncAnimation
from matplotlib import rc

fig = plt.figure(figsize=(10, 8))
ax  = fig.add_subplot(111, projection='3d')

PLANETS = [
    {"r": 1.0, "speed": 4.7, "size": 40,  "color": "#b5b5b5", "label": "Mercury", "inc": 7.0},
    {"r": 1.8, "speed": 3.5, "size": 80,  "color": "#e8cda0", "label": "Venus",   "inc": 3.4},
    {"r": 2.5, "speed": 2.9, "size": 90,  "color": "#4fa3e0", "label": "Earth",   "inc": 0.0},
    {"r": 3.5, "speed": 2.4, "size": 60,  "color": "#c1440e", "label": "Mars",    "inc": 1.9},
    {"r": 5.5, "speed": 1.3, "size": 250, "color": "#c88b3a", "label": "Jupiter", "inc": 1.3},
    {"r": 7.5, "speed": 0.9, "size": 200, "color": "#e4d191", "label": "Saturn",  "inc": 2.5},
]

TRAIL_LEN = 80
trails = [{"x": [], "y": [], "z": []} for _ in PLANETS]

def setup_axes():
    ax.set_facecolor("#020010")
    fig.patch.set_facecolor("#020010")
    ax.set_xlim(-9, 9);  ax.set_ylim(-9, 9);  ax.set_zlim(-3, 3)
    ax.set_xlabel("X (AU)", color="#aaaaaa", labelpad=6)
    ax.set_ylabel("Y (AU)", color="#aaaaaa", labelpad=6)
    ax.set_zlabel("Z (AU)", color="#aaaaaa", labelpad=6)
    ax.tick_params(colors="#555555", labelsize=7)
    for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
        pane.fill = False
        pane.set_edgecolor("#111111")
    ax.grid(True, color="#111111", linewidth=0.4)

def draw_orbit(r, inc_deg):
    inc   = np.radians(inc_deg)
    theta = np.linspace(0, 2 * np.pi, 200)
    ax.plot(r * np.cos(theta),
            r * np.sin(theta) * np.cos(inc),
            r * np.sin(theta) * np.sin(inc),
            color="#333344", linewidth=0.6, alpha=0.7)

def update(frame):
    ax.cla()
    setup_axes()
    t = frame * 0.04  # increase 0.04 to make planets move faster

    ax.scatter(0, 0, 0, s=700, color="#FDB813", alpha=0.15, zorder=9,  depthshade=False)
    ax.scatter(0, 0, 0, s=400, color="#FDB813",              zorder=10, depthshade=False)

    for p in PLANETS:
        draw_orbit(p["r"], p["inc"])

    for i, p in enumerate(PLANETS):
        inc   = np.radians(p["inc"])
        angle = t * p["speed"]
        x = p["r"] * np.cos(angle)
        y = p["r"] * np.sin(angle) * np.cos(inc)
        z = p["r"] * np.sin(angle) * np.sin(inc)

        trails[i]["x"].append(x)
        trails[i]["y"].append(y)
        trails[i]["z"].append(z)
        if len(trails[i]["x"]) > TRAIL_LEN:
            for k in ("x", "y", "z"):
                trails[i][k].pop(0)

        n = len(trails[i]["x"])
        for j in range(1, n):
            alpha = (j / n) * 0.7
            ax.plot(trails[i]["x"][j-1:j+1],
                    trails[i]["y"][j-1:j+1],
                    trails[i]["z"][j-1:j+1],
                    color=p["color"], alpha=alpha, linewidth=1.2)

        ax.scatter(x, y, z, s=p["size"], color=p["color"], zorder=5, depthshade=True)
        ax.text(x, y, z + 0.25, p["label"],
                color=p["color"], fontsize=7, ha="center", va="bottom")

    # saturn rings
    sp    = PLANETS[5]
    inc   = np.radians(sp["inc"])
    angle = t * sp["speed"]
    sx    = sp["r"] * np.cos(angle)
    sy    = sp["r"] * np.sin(angle) * np.cos(inc)
    sz    = sp["r"] * np.sin(angle) * np.sin(inc)
    rt    = np.linspace(0, 2 * np.pi, 100)
    for rr in [0.35, 0.45, 0.55]:
        ax.plot(sx + rr * np.cos(rt),
                sy + rr * np.sin(rt) * 0.3,
                np.full_like(rt, sz),
                color="#c8b97a", alpha=0.35, linewidth=0.8)

    ax.set_title("3D Solar System Simulation",
                 color="white", fontsize=13, pad=12, fontweight="bold")
    print(f"Rendering frame {frame+1}/{TOTAL_FRAMES}", end="\r")

# ── run forever by saving to mp4 ──────────────────────────────
TOTAL_FRAMES = 1200  # ← increase this for longer animation (1200 = 10x original)

anim = FuncAnimation(fig, update, frames=TOTAL_FRAMES, interval=30, blit=False)
anim.save("solar_system.mp4", writer="ffmpeg", fps=30, dpi=100)
print("\nSaved as solar_system.mp4")