import pygame
import sys
import math
from hex_grid import calculate_hexagon_coordinates
from hex_grid import TILE_LENGTH
from hex_grid import get_exact_tile_pos
from hex_grid import create_surrounding_tile_list
from hex_grid import tile_to_pixel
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

Tiles_open = [[0,0],[1,1]]
Tiles_Surrounding =  create_surrounding_tile_list(Tiles_open)

has_placed = False
while game_running:
    screen.fill(WHITE)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            game_running = False
    for i in Tiles_open:
        pygame.draw.polygon(screen, BLACK, calculate_hexagon_coordinates(SCREEN_MID_X + (i[0]*1.5*TILE_LENGTH),SCREEN_MID_Y + (i[1]* math.sqrt((TILE_LENGTH**2)-(0.5 * TILE_LENGTH)**2))),2)
        text_surface = MAIN_FONT.render(f"{i[0]},{i[1]}", True, BLACK)
        text_rect = text_surface.get_rect(center=(SCREEN_MID_X + (i[0]*1.5*TILE_LENGTH),SCREEN_MID_Y + (i[1]* math.sqrt((TILE_LENGTH**2)-(0.5 * TILE_LENGTH)**2))))
        screen.blit(text_surface, text_rect)
    if pygame.mouse.get_pressed()[0]:
        pass
    
    # wenn meine masu auf ein tile ist das in sourunfing tiles ist soll diese position an de rich bin dort gemalt werden 
    temp = get_exact_tile_pos(Tiles_Surrounding, SCREEN_MID_X, SCREEN_MID_Y, pygame.mouse.get_pos())
    if temp != None and temp in Tiles_Surrounding:
        pos = tile_to_pixel(temp[0],temp[1],SCREEN_MID_X,SCREEN_MID_Y)
        pygame.draw.polygon(screen, RED, calculate_hexagon_coordinates(pos[0],pos[1]),2)
        if pygame.mouse.get_pressed()[0]:
            Tiles_open.append(temp)
            Tiles_Surrounding =  create_surrounding_tile_list(Tiles_open)
    
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()