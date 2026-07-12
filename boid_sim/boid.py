from __future__ import annotations

import random

from .config import SimConfig
from .vector import Vector2


class Boid:
    """A single flocking agent. Steering forces are computed from the three
    classic Reynolds rules: separation, alignment, cohesion."""

    def __init__(self, x: float, y: float):
        self.position = Vector2(x, y)
        angle = random.uniform(0, 2 * 3.14159265)
        speed = random.uniform(1.0, 3.0)
        self.velocity = Vector2(speed, 0).rotated(angle)
        self.acceleration = Vector2(0, 0)

    def update(self, neighbors: list["Boid"], config: SimConfig) -> None:
        separation = self._separation(neighbors, config) * config.separation_weight
        alignment = self._alignment(neighbors, config) * config.alignment_weight
        cohesion = self._cohesion(neighbors, config) * config.cohesion_weight

        self.acceleration = separation + alignment + cohesion

        self.velocity = (self.velocity + self.acceleration).limited(config.max_speed)
        self.position = self.position + self.velocity

        self._handle_edges(config)

    def _separation(self, neighbors: list["Boid"], config: SimConfig) -> Vector2:
        steer = Vector2(0, 0)
        count = 0
        for other in neighbors:
            offset = self.position - other.position
            distance = offset.length()
            if 0 < distance < config.separation_radius:
                steer = steer + (offset.normalized() / distance)
                count += 1
        if count > 0:
            steer = steer / count
        if steer.length() > 0:
            steer = steer.normalized() * config.max_speed - self.velocity
            steer = steer.limited(config.max_force)
        return steer

    def _alignment(self, neighbors: list["Boid"], config: SimConfig) -> Vector2:
        if not neighbors:
            return Vector2(0, 0)
        average_velocity = Vector2(0, 0)
        for other in neighbors:
            average_velocity = average_velocity + other.velocity
        average_velocity = average_velocity / len(neighbors)
        steer = average_velocity.normalized() * config.max_speed - self.velocity
        return steer.limited(config.max_force)

    def _cohesion(self, neighbors: list["Boid"], config: SimConfig) -> Vector2:
        if not neighbors:
            return Vector2(0, 0)
        center_of_mass = Vector2(0, 0)
        for other in neighbors:
            center_of_mass = center_of_mass + other.position
        center_of_mass = center_of_mass / len(neighbors)
        desired = center_of_mass - self.position
        if desired.length() == 0:
            return Vector2(0, 0)
        steer = desired.normalized() * config.max_speed - self.velocity
        return steer.limited(config.max_force)

    def _handle_edges(self, config: SimConfig) -> None:
        if config.wrap_edges:
            if self.position.x < 0:
                self.position.x += config.width
            elif self.position.x > config.width:
                self.position.x -= config.width
            if self.position.y < 0:
                self.position.y += config.height
            elif self.position.y > config.height:
                self.position.y -= config.height
        else:
            if self.position.x < 0:
                self.position.x = 0
                self.velocity.x *= -1
            elif self.position.x > config.width:
                self.position.x = config.width
                self.velocity.x *= -1
            if self.position.y < 0:
                self.position.y = 0
                self.velocity.y *= -1
            elif self.position.y > config.height:
                self.position.y = config.height
                self.velocity.y *= -1

