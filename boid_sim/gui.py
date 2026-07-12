from __future__ import annotations

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UIHorizontalSlider, UILabel, UIPanel

from .config import SimConfig
from .flock import Flock

PANEL_WIDTH = 260


class ParamPanel:
    """Live parameter panel bound directly to a SimConfig instance.
    Sliders write straight into config attributes each frame, so the
    simulation always reads the latest values."""

    def __init__(self, manager: pygame_gui.UIManager, config: SimConfig, flock: Flock):
        self.manager = manager
        self.config = config
        self.flock = flock
        self.sliders: dict[str, UIHorizontalSlider] = {}
        self.value_labels: dict[str, UILabel] = {}

        # Anchored at x = config.width so widgets land in the reserved strip
        # to the right of the simulation area, not on top of it.
        self.container = UIPanel(
            relative_rect=pygame.Rect(config.width, 0, PANEL_WIDTH, config.height),
            manager=manager,
        )

        y = 10
        y = self._add_slider("separation_weight", "Separation", 0.0, 4.0, y)
        y = self._add_slider("alignment_weight", "Alignment", 0.0, 4.0, y)
        y = self._add_slider("cohesion_weight", "Cohesion", 0.0, 4.0, y)
        y = self._add_slider("perception_radius", "Perception radius", 10.0, 150.0, y)
        y = self._add_slider("separation_radius", "Separation radius", 5.0, 80.0, y)
        y = self._add_slider("max_speed", "Max speed", 1.0, 10.0, y)
        y = self._add_slider("max_force", "Max force", 0.01, 1.0, y)
        y = self._add_slider("trail_fade", "Trail fade", 5, 255, y)
        y = self._add_slider("num_boids", "Boid count", 10, 800, y)

        y += 10
        self.wrap_button = UIButton(
            relative_rect=pygame.Rect(10, y, PANEL_WIDTH - 20, 30),
            text=self._wrap_label(),
            manager=manager,
            container=self.container,
        )
        y += 40
        self.reset_button = UIButton(
            relative_rect=pygame.Rect(10, y, PANEL_WIDTH - 20, 30),
            text="Reset flock",
            manager=manager,
            container=self.container,
        )

    def _wrap_label(self) -> str:
        return f"Edges: {'Wrap' if self.config.wrap_edges else 'Bounce'}"

    def _add_slider(self, attr: str, label: str, lo: float, hi: float, y: int) -> int:
        UILabel(
            relative_rect=pygame.Rect(10, y, PANEL_WIDTH - 20, 20),
            text=label,
            manager=self.manager,
            container=self.container,
        )
        y += 20
        slider = UIHorizontalSlider(
            relative_rect=pygame.Rect(10, y, PANEL_WIDTH - 20, 20),
            start_value=getattr(self.config, attr),
            value_range=(lo, hi),
            manager=self.manager,
            container=self.container,
        )
        self.sliders[attr] = slider
        return y + 30

    def reposition(self) -> None:
        """Call after config.width/config.height change (e.g. window resize)
        to keep the panel docked to the right edge at full height."""
        self.container.set_relative_position((self.config.width, 0))
        self.container.set_dimensions((PANEL_WIDTH, self.config.height))

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.wrap_button:
                self.config.wrap_edges = not self.config.wrap_edges
                self.wrap_button.set_text(self._wrap_label())
            elif event.ui_element == self.reset_button:
                self.flock.repopulate()

    def sync(self) -> None:
        """Pull current slider values into the config. Call once per frame."""
        for attr, slider in self.sliders.items():
            value = slider.get_current_value()
            if attr == "num_boids":
                value = int(value)
            setattr(self.config, attr, value)
        if len(self.flock.boids) != self.config.num_boids:
            self.flock.sync_count()
