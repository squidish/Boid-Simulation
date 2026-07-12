import pygame
import pygame_gui

from boid_sim.config import SimConfig
from boid_sim.flock import Flock
from boid_sim.gui import PANEL_WIDTH, ParamPanel
from boid_sim.renderer import Renderer

MIN_SIM_WIDTH = 400
MIN_SIM_HEIGHT = 300


def main() -> None:
    config = SimConfig()

    pygame.init()
    pygame.display.set_caption("Boid Simulation")
    screen = pygame.display.set_mode(
        (config.width + PANEL_WIDTH, config.height), pygame.RESIZABLE
    )
    sim_surface = screen.subsurface(pygame.Rect(0, 0, config.width, config.height))
    clock = pygame.time.Clock()

    manager = pygame_gui.UIManager((config.width + PANEL_WIDTH, config.height))

    flock = Flock(config)
    renderer = Renderer(sim_surface, config)
    panel = ParamPanel(manager, config, flock)

    running = True
    while running:
        time_delta = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.VIDEORESIZE:
                config.width = max(MIN_SIM_WIDTH, event.w - PANEL_WIDTH)
                config.height = max(MIN_SIM_HEIGHT, event.h)
                screen = pygame.display.set_mode(
                    (config.width + PANEL_WIDTH, config.height), pygame.RESIZABLE
                )
                sim_surface = screen.subsurface(
                    pygame.Rect(0, 0, config.width, config.height)
                )
                renderer.resize(sim_surface)
                panel.reposition()
                manager.set_window_resolution((config.width + PANEL_WIDTH, config.height))
            panel.handle_event(event)
            manager.process_events(event)

        panel.sync()
        manager.update(time_delta)

        flock.update()
        renderer.draw(flock)

        manager.draw_ui(screen)

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()
