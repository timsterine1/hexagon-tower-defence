import pygame
import sys
import math
from hex_grid import*
import gamestate as gs
import tiles as t
pygame.init()
pygame.font.init()
pygame.display.set_caption("Hexagon Tower Defence")
screen = pygame.display.set_mode((800, 800))

MAIN_FONT_SIZE = 20 
MAIN_FONT = pygame.font.SysFont("Arial", MAIN_FONT_SIZE)
SCREEN_MID_X = screen.get_width() // 2
SCREEN_MID_Y = screen.get_height() // 2
START_SCREEN_MID_X = SCREEN_MID_X
START_SCREEN_MID_Y = SCREEN_MID_Y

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
testTile = t.Tile("test",0)
print(testTile.rotation, testTile.tile_type)
dragging = False
bought_tile = None
while gs.game_running:                                      
    screen.fill(WHITE)
    for event in pygame.event.get():                                                                    # Basic Keyboard and mouse Functions
        if event.type == pygame.QUIT:                                                                   # Quit game
            gs.game_running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            gs.game_running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:                                # Buy tile          
            if gs.Money >= 100 and not bought_tile:
                bought_tile = t.Tile("path",0)
                gs.Money -= 100
        if bought_tile != None and event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:               # Sell tile
            bought_tile = None
            gs.Money += 100
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:                                    # Reset game
            gs.Tiles_Open = [[0,0],[1,1]]
            gs.Tiles_Surrounding =  create_surrounding_tile_list(gs.Tiles_Open)
            gs.Money = 1000
            gs.Zoom = 1
            Tile_bought = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_m:                                    # Add money
            gs.Money += 1000
        if bought_tile != None and event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:            # Sell tile
            bought_tile = None
            gs.Money += 100
        if event.type == pygame.MOUSEWHEEL:                                                             # Zoom in/out
            if event.y > 0:
                gs.Zoom += 0.1
            else:
                gs.Zoom -= 0.1
                if gs.Zoom < 0.1:
                    gs.Zoom = 0.1
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:                                    # Reset game
            gs.Tiles_Open = [[0,0],[1,1]]
            gs.Tiles_Surrounding =  create_surrounding_tile_list(gs.Tiles_Open)
            gs.Money = 1000
            Tile_bought = False
            SCREEN_MID_X = START_SCREEN_MID_X
            SCREEN_MID_Y = START_SCREEN_MID_Y
        if event.type == pygame.MOUSEBUTTONDOWN:                                                        # Move with right click
            if event.button == 3:               # right click
                dragging = True
                start_x = event.pos[0]          # current start point
                start_y = event.pos[1]
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 3:
                dragging = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_1:                                        # Save game
             if gs.Money >= 100 and not bought_tile:
                            bought_tile = t.Tile("grass",0)
                            gs.Money -= 100
        if event.type == pygame.KEYDOWN and event.key == pygame.K_2:                                        # Save game
                     if gs.Money >= 100 and not bought_tile:
                                    bought_tile = t.Tile("stone",0)
                                    gs.Money -= 100
                                    
    keys = pygame.key.get_pressed()                                                                     # Move screen with arrow keys
    if keys[pygame.K_UP]:
        SCREEN_MID_Y += 5
    if keys[pygame.K_DOWN]:
        SCREEN_MID_Y -= 5
    if keys[pygame.K_LEFT]:
        SCREEN_MID_X += 5
    if keys[pygame.K_RIGHT]:
        SCREEN_MID_X -= 5

    if dragging == True:                                                                                # Move screen with right click
        aktuelle_x = pygame.mouse.get_pos()[0]
        aktuelle_y = pygame.mouse.get_pos()[1]
        SCREEN_MID_X += aktuelle_x - start_x
        SCREEN_MID_Y += aktuelle_y - start_y
        start_x = aktuelle_x  # Start fuer den nachsten Durchlauf setzen weil es sonnst immer schneller wird
        start_y = aktuelle_y


    def draw_Tile(object):
        pos = tile_to_pixel(i[0],i[1],SCREEN_MID_X,SCREEN_MID_Y, gs.Zoom)
        all_poses = calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom)
        for b in range(6):
            if gs.Tiles_Open[i].open_sides[b] == True:
                marked_pos = all_poses[b],all_poses[(b+1)%6] # gleich noch vorher priuefen ob es in range ist und wenn nichty ist das dan am anfang
                pygame.draw.line(screen, YELLOW, marked_pos[0], marked_pos[1], 5)
        if gs.Tiles_Open[i].tile_type == "stone":
            pygame.draw.polygon(screen, BLUE, calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom),3)
        if gs.Tiles_Open[i].tile_type == "grass":
            pygame.draw.polygon(screen, GREEN, calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom),3)
        if gs.Tiles_Open[i].tile_type == "path":
            pygame.draw.polygon(screen, BLACK, calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom),3)

    # Draw open tiles
    for i in gs.Tiles_Open:                                                                            # printing the tile position on screen
        draw_Tile(gs.Tiles_Open[i])
        pos = tile_to_pixel(i[0],i[1],SCREEN_MID_X,SCREEN_MID_Y, gs.Zoom)
        text_surface = MAIN_FONT.render(f"{i[0]},{i[1]}", True, BLACK)
        text_rect = text_surface.get_rect(center=(pos[0], pos[1]))
        screen.blit(text_surface, text_rect)

    # Tile Snapping
    if bought_tile != None:
        temp = get_exact_tile_pos(gs.Tiles_Surrounding, SCREEN_MID_X, SCREEN_MID_Y, pygame.mouse.get_pos(), gs.Zoom)
        if temp != None and temp in gs.Tiles_Surrounding and temp not in gs.Tiles_Open: 
            pos = tile_to_pixel(temp[0],temp[1],SCREEN_MID_X,SCREEN_MID_Y, gs.Zoom)
            pygame.draw.polygon(screen, RED, calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom),2)
            if pygame.mouse.get_pressed()[0] and bought_tile != None:
                pygame.draw.polygon(screen, GREEN, calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom),2)
                gs.Tiles_Open[temp]= bought_tile
                gs.Tiles_Surrounding =  create_surrounding_tile_list(gs.Tiles_Open)
                bought_tile = None
        else:
            if get_exact_tile_pos(gs.Tiles_Open, SCREEN_MID_X, SCREEN_MID_Y, pygame.mouse.get_pos(), gs.Zoom) == None:
                pygame.draw.polygon(screen, GRAY, calculate_hexagon_coordinates(pygame.mouse.get_pos()[0],pygame.mouse.get_pos()[1],gs.Zoom),2)

    text_surface = MAIN_FONT.render(f"money: {gs.Money}", True, BLACK)
    screen.blit(text_surface, (10, 10))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()