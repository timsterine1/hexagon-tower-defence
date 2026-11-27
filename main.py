import pygame
import sys

pygame.init()
pygame.font.init()
pygame.display.set_caption("Hexagon Tower Defence")
screen = pygame.display.set_mode((800, 800))

MAIN_FONT_SIZE = 20
MAIN_FONT = pygame.font.SysFont("Arial", MAIN_FONT_SIZE)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (230, 60, 60)
GREEN = (60, 180, 90)
BLUE = (70, 120, 230)
YELLOW = (245, 210, 60)
ORANGE = (240, 145, 50)
PURPLE = (150, 90, 200)
GRAY = (130, 130, 130)

FPS = 60

clock = pygame.time.Clock()
game_running = True

while game_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            game_running = False

    screen.fill(BLACK)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()