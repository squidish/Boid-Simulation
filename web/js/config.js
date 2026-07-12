// Central set of tweakable parameters, mirroring boid_sim/config.py.
// Shared by the simulation and the GUI panel — the panel writes straight
// into this object, and Boid/Flock read it fresh every frame.
const CONFIG = {
  width: 1280,
  height: 800,

  numBoids: 200,

  maxSpeed: 4.0,
  maxForce: 0.15,

  perceptionRadius: 60.0,
  separationRadius: 24.0,

  separationWeight: 1.6,
  alignmentWeight: 1.0,
  cohesionWeight: 1.0,

  wrapEdges: true,

  boidSize: 6.0,
  trailFade: 40, // 0-255, alpha of per-frame fade overlay (matches the Python slider range)
};
