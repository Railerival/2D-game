import pygame

pygame.init()
font = pygame.font.Font(None, 30)

def display_debug(info: str, y: int = 10, x: int = 10):
    surface = pygame.display.get_surface()
    if surface is not None:
        text = font.render(str(info), True, "white")
        rect = text.get_rect(topleft=(x, y))
        pygame.draw.rect(surface, "Black", rect)
        surface.blit(text, rect)
    # TODO: add logging on ERROR level for the case where `surface` is None
