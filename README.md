# Boid-Simulation

A Reynolds-style boids/flocking simulation, with a live parameter panel for
tweaking flocking behavior in real time. Two versions live side by side:
a Python/Pygame original and a dependency-free JS/Canvas port for sharing
in a browser.

**Live demo:** https://squidish.github.io/Boid-Simulation/

## Python (Pygame)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

Structure:
- `boid_sim/vector.py` — minimal 2D vector math (plain arithmetic, no
  pygame types) so the logic ports cleanly to another language.
- `boid_sim/boid.py` — a single agent: separation, alignment, cohesion.
- `boid_sim/flock.py` — owns all boids, naive O(n²) neighbor search.
- `boid_sim/renderer.py` — drawing only, decoupled from simulation state.
- `boid_sim/gui.py` — parameter panel bound to a shared `SimConfig`.
- `main.py` — wires everything together, runs the loop, handles window resize.

## JS (Canvas)

Live at https://squidish.github.io/Boid-Simulation/ (served via GitHub
Pages from the `docs/` folder). No build step, no dependencies — you can
also just open `docs/index.html` directly in a browser, or serve the
`docs/` folder with any static file server:

```bash
python3 -m http.server 8000 --directory docs
```

Structure mirrors the Python version 1:1, loaded as plain (non-module)
scripts in dependency order:
- `docs/js/vector.js` → `docs/js/config.js` → `docs/js/boid.js` →
  `docs/js/flock.js` → `docs/js/renderer.js` → `docs/js/gui.js` → `docs/js/main.js`
- `docs/index.html` — canvas + parameter panel markup
- `docs/css/style.css` — dark theme matching the Pygame version

(The folder is named `docs/` rather than `web/` because GitHub Pages'
"deploy from a branch" option only serves `/` or `/docs`.)

The canvas is a flex sibling of the panel and resizes via `ResizeObserver`
rather than manual window-resize math.

## Controls (both versions)

Separation/alignment/cohesion weights, perception and separation radii,
max speed/force, trail fade, boid count, an edge-behavior toggle (wrap vs.
bounce), and a reset button — all live-tweakable, taking effect on the
next frame.
