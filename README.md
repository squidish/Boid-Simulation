# Boid-Simulation

A Reynolds-style boids/flocking simulation in Python + Pygame, with a live
parameter panel for tweaking flocking behavior in real time.

## Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## Controls

The panel on the right exposes: separation/alignment/cohesion weights,
perception and separation radii, max speed/force, trail fade, boid count,
an edge-behavior toggle (wrap vs. bounce), and a reset button.

## Structure

- `boid_sim/vector.py` — minimal 2D vector math (plain arithmetic, no
  pygame types) so the logic ports cleanly to another language later.
- `boid_sim/boid.py` — a single agent: separation, alignment, cohesion.
- `boid_sim/flock.py` — owns all boids, naive O(n²) neighbor search.
- `boid_sim/renderer.py` — drawing only, decoupled from simulation state.
- `boid_sim/gui.py` — parameter panel bound to a shared `SimConfig`.
- `main.py` — wires everything together and runs the loop.

Planned: a JS/Canvas port of the same simulation once the Python version's
behavior feels right.
