import pygame
import pygame_gui

from boid_sim.config import SimConfig
from boid_sim.flock import Flock
from boid_sim.gui import PANEL_WIDTH, ParamPanel
from boid_sim.renderer import Renderer


def main() -> None:
    config = SimConfig()

    pygame.init()
    pygame.display.set_caption("Boid Simulation")
    screen = pygame.display.set_mode((config.width + PANEL_WIDTH, config.height))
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
            panel.handle_event(event)
            manager.process_events(event)

        panel.sync()
        manager.update(time_delta)

        flock.update()
        renderer.draw(flock)

        panel_rect = pygame.Rect(config.width, 0, PANEL_WIDTH, config.height)
        screen.fill((30, 30, 36), panel_rect)
        manager.draw_ui(screen)

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()
