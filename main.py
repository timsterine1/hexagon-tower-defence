import pygame
import sys
import math
from hex_grid import*
import gamestate as gs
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

Tile_bought = False
while gs.game_running:
    screen.fill(WHITE)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gs.game_running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            gs.game_running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if gs.Money >= 100 and not Tile_bought:
                Tile_bought = True
                gs.Money -= 100
        if Tile_bought and event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            Tile_bought = False
            gs.Money += 100
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r: # reset game
            gs.Tiles_Open = [[0,0],[1,1]]
            gs.Tiles_Surrounding =  create_surrounding_tile_list(gs.Tiles_Open)
            gs.Money = 1000
            Tile_bought = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_m: # Add money
            gs.Money += 1000
        if Tile_bought and event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
            Tile_bought = False
            gs.Money += 100
        if event.type == pygame.MOUSEWHEEL:
            if event.y > 0:
                gs.Zoom += 0.1
            else:
                gs.Zoom -= 0.1
                if gs.Zoom < 0.1:
                    gs.Zoom = 0.1
        

    text_surface = MAIN_FONT.render(f"money: {gs.Money}", True, BLACK)
    screen.blit(text_surface, (10, 10))

    # Draw open tiles
    for i in gs.Tiles_Open:
        pos = tile_to_pixel(i[0],i[1],SCREEN_MID_X,SCREEN_MID_Y, gs.Zoom)
        pygame.draw.polygon(screen, BLACK, calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom),2)
        text_surface = MAIN_FONT.render(f"{i[0]},{i[1]}", True, BLACK)
        text_rect = text_surface.get_rect(center=(pos[0], pos[1]))
        screen.blit(text_surface, text_rect)
    if pygame.mouse.get_pressed()[0]:
        pass
    
    # Tile Snapping
    if Tile_bought:
        temp = get_exact_tile_pos(gs.Tiles_Surrounding, SCREEN_MID_X, SCREEN_MID_Y, pygame.mouse.get_pos(), gs.Zoom)
        if temp != None and temp in gs.Tiles_Surrounding and temp not in gs.Tiles_Open: 
            pos = tile_to_pixel(temp[0],temp[1],SCREEN_MID_X,SCREEN_MID_Y, gs.Zoom)
            pygame.draw.polygon(screen, RED, calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom),2)
            if pygame.mouse.get_pressed()[0] and Tile_bought:
                pygame.draw.polygon(screen, GREEN, calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom),2)
                gs.Tiles_Open.append(temp)
                gs.Tiles_Surrounding =  create_surrounding_tile_list(gs.Tiles_Open)
                Tile_bought = False
        else:
            if get_exact_tile_pos(gs.Tiles_Open, SCREEN_MID_X, SCREEN_MID_Y, pygame.mouse.get_pos(), gs.Zoom) == None:
                pygame.draw.polygon(screen, GRAY, calculate_hexagon_coordinates(pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1],gs.Zoom),2)
                
               
        
    
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()