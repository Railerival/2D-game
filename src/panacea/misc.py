import pygame
import logging

pygame.init()
font = pygame.font.Font(None, 30)

logging.basicConfig(
    level = logging.DEBUG,
    filename = "main_log.log",
    filemode = "w", 
    format = "[%(asctime)s] %(levelname)s [%(name)s.%(funcName)s:%(lineno)d] %(message)s",
    datefmt = "%d/%b/%Y %H:%M:%S",
    stream = sys.stdout)
    
def display_debug(info: str, y: int = 10, x: int = 10):
    surface = pygame.display.get_surface()
    if surface is not None:
        text = font.render(str(info), True, "white")
        rect = text.get_rect(topleft=(x, y))
        pygame.draw.rect(surface, "Black", rect)
        surface.blit(text, rect)
    else:
        logging.error("surface is None")
