import pygame
import sys
import math
from hex_grid import calculate_hexagon_coordinates
from hex_grid import TILE_LENGTH
from hex_grid import get_exact_tile_pos
pygame.init()
pygame.font.init()
pygame.display.set_caption("Hexagon Tower Defence")
screen = pygame.display.set_mode((800, 800))

MAIN_FONT_SIZE = 20
MAIN_FONT = pygame.font.SysFont("Arial", MAIN_FONT_SIZE)
SCREEN_MID_X = screen.get_width() // 2
SCREEN_MID_Y = screen.get_height() // 2

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (230, 60, 60)
GREEN = (60, 180, 90)
BLUE = (70, 120, 230)
YELLOW = (245, 210, 60)
ORANGE = (240, 145, 50)
PURPLE = (150, 90, 200)
GRAY = (130, 130, 130)

FPS = 120

clock = pygame.time.Clock()
game_running = True

Tiles = [[0,0],[2,2],[4,4],[1,1],[1,-1],[-1,1],[-1,-1],[2,0],[0,2],[-2,0],[0,-2],[3,1],[1,3],[-1,-3],[-2,-2],[1,-3],[2,-2],[-1,3]]

while game_running:
    screen.fill(WHITE)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            game_running = False
    for i in Tiles:
        pygame.draw.polygon(screen, BLACK, calculate_hexagon_coordinates(SCREEN_MID_X + (i[0]*1.5*TILE_LENGTH),SCREEN_MID_Y + (i[1]* math.sqrt((TILE_LENGTH**2)-(0.5 * TILE_LENGTH)**2))),2)
        text_surface = MAIN_FONT.render(f"{i[0]},{i[1]}", True, BLACK)
        text_rect = text_surface.get_rect(center=(SCREEN_MID_X + (i[0]*150),SCREEN_MID_Y + (i[1]* math.sqrt((TILE_LENGTH**2)-(0.5 * TILE_LENGTH)**2))))
        screen.blit(text_surface, text_rect)
    print(get_exact_tile_pos(Tiles,SCREEN_MID_X,SCREEN_MID_Y,pygame.mouse.get_pos()))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()