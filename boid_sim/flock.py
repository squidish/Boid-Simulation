from __future__ import annotations

import random

from .boid import Boid
from .config import SimConfig


class Flock:
    """Owns the collection of boids and drives the per-frame update.

    Neighbor lookup is naive O(n^2), which is fine up to a few hundred boids.
    If higher counts are needed later, swap _find_neighbors for a spatial
    grid/quadtree without touching Boid or the renderer.
    """

    def __init__(self, config: SimConfig):
        self.config = config
        self.boids: list[Boid] = []
        self.repopulate()

    def repopulate(self) -> None:
        self.boids = [
            Boid(
                random.uniform(0, self.config.width),
                random.uniform(0, self.config.height),
            )
            for _ in range(self.config.num_boids)
        ]

    def sync_count(self) -> None:
        """Grow or shrink the boid list to match config.num_boids without
        resetting boids that already exist."""
        current = len(self.boids)
        target = self.config.num_boids
        if target > current:
            for _ in range(target - current):
                self.boids.append(
                    Boid(
                        random.uniform(0, self.config.width),
                        random.uniform(0, self.config.height),
                    )
                )
        elif target < current:
            del self.boids[target:]

    def update(self) -> None:
        for boid in self.boids:
            neighbors = self._find_neighbors(boid)
            boid.update(neighbors, self.config)

    def _find_neighbors(self, boid: Boid) -> list[Boid]:
        radius_sq = self.config.perception_radius**2
        neighbors = []
        for other in self.boids:
            if other is boid:
                continue
            if (other.position - boid.position).length_sq() <= radius_sq:
                neighbors.append(other)
        return neighbors
