from dataclasses import dataclass


@dataclass
class SimConfig:
    """Central set of tweakable parameters, shared by the simulation and the GUI."""

    width: int = 1280
    height: int = 800

    num_boids: int = 200

    max_speed: float = 4.0
    max_force: float = 0.15

    perception_radius: float = 60.0
    separation_radius: float = 24.0

    separation_weight: float = 1.6
    alignment_weight: float = 1.0
    cohesion_weight: float = 1.0

    wrap_edges: bool = True

    boid_size: float = 6.0
    trail_fade: int = 40  # alpha of per-frame fade overlay: low = long trails, 255 = hard clear
