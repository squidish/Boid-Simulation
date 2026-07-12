from __future__ import annotations

import colorsys
import math

import pygame

from .config import SimConfig
from .flock import Flock

BACKGROUND_COLOR = (10, 12, 20)


class Renderer:
    """Draws the flock. Kept separate from simulation state so the drawing
    layer can be swapped (e.g. for a JS/Canvas port) without touching Boid
    or Flock."""

    def __init__(self, screen: pygame.Surface, config: SimConfig):
        self.screen = screen
        self.config = config
        self.fade_overlay = pygame.Surface((config.width, config.height)).convert()
        self.fade_overlay.fill(BACKGROUND_COLOR)
        self.screen.fill(BACKGROUND_COLOR)

    def draw(self, flock: Flock) -> None:
        self.fade_overlay.set_alpha(self.config.trail_fade)
        self.screen.blit(self.fade_overlay, (0, 0))

        for boid in flock.boids:
            self._draw_boid(boid)

    def _draw_boid(self, boid) -> None:
        heading = boid.velocity.heading()
        size = self.config.boid_size

        tip = (boid.position.x + math.cos(heading) * size,
               boid.position.y + math.sin(heading) * size)
        left = (boid.position.x + math.cos(heading + 2.6) * size,
                boid.position.y + math.sin(heading + 2.6) * size)
        right = (boid.position.x + math.cos(heading - 2.6) * size,
                 boid.position.y + math.sin(heading - 2.6) * size)

        speed_ratio = min(boid.velocity.length() / max(self.config.max_speed, 0.001), 1.0)
        hue = 0.55 - 0.45 * speed_ratio  # slow = blue, fast = warm orange
        r, g, b = colorsys.hsv_to_rgb(hue, 0.75, 1.0)
        color = (int(r * 255), int(g * 255), int(b * 255))

        pygame.draw.polygon(self.screen, color, (tip, left, right))
