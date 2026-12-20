import pygame
import sys
import math
from hex_grid import*
import gamestate as gs
import tiles as t
import enemies as en
import random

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
LIGHT_RED = (255, 150, 150)
GREEN = (60, 180, 90)
BLUE = (70, 120, 230)
YELLOW = (245, 210, 60)
ORANGE = (240, 145, 50)
PURPLE = (150, 90, 200)
GRAY = (130, 130, 130)

FPS = 120

def draw_Tile(object,pos):
        all_poses = calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom * 0.985)
        variable_zoom = int(gs.Zoom * 4 )
        if variable_zoom < 1:
            variable_zoom = 1
        if object.tile_type == "Base":
            base_pos = calculate_hexagon_coordinates(pos[0],pos[1],gs.Zoom)
            pygame.draw.polygon(screen, LIGHT_RED, base_pos)
        if object.tile_type == "stone":
            pygame.draw.polygon(screen, BLUE, all_poses,variable_zoom)
        if object.tile_type == "grass":
            pygame.draw.polygon(screen, GREEN, all_poses,variable_zoom)
        if object.tile_type == "path":
            pygame.draw.polygon(screen, BLACK, all_poses,variable_zoom)
        for b in range(6):
            if object.open_sides[b] == True:
                marked_pos = all_poses[b],all_poses[(b+1)%6]
                pygame.draw.line(screen, YELLOW, marked_pos[0], marked_pos[1], variable_zoom)
def draw_enemy(enemy):
    pygame.draw.circle(screen, RED, tile_to_pixel(enemy.x_pos, enemy.y_pos, SCREEN_MID_X, SCREEN_MID_Y, gs.Zoom), enemy.size * gs.Zoom)

def can_place(object,object_pos):
    aenderung = [(0,-2),(1,-1),(1,1),(0,2),(-1,1),(-1,-1)]
    x, y = object_pos 
    richtung = 0
    for dx, dy in aenderung:
        compared_object = (x+dx, y + dy)
        if compared_object in gs.Tiles_Open:
            if gs.Tiles_Open[compared_object].open_sides[(richtung + 3) % 6] != object.open_sides[richtung]:
                return False
        richtung += 1
    return True    


clock = pygame.time.Clock()
dragging = False
bought_tile = None
rotate = False
spawn_enemy = False
while gs.game_running:                                      
    screen.fill(WHITE)
    for event in pygame.event.get():                                                                    # Basic Keyboard and mouse Functions
        if event.type == pygame.QUIT:                                                                   # Quit game
            gs.game_running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            gs.game_running = False
        if bought_tile != None and event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:               # Sell tile
            bought_tile = None
            gs.Money += 100
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:                                    # Reset game
            gs.Tiles_Open = {(0,0):t.Base()}
            gs.Tiles_Surrounding =  create_surrounding_tile_list(gs.Tiles_Open)
            gs.Money = 1000
            gs.Zoom = 1
            bought_tile = None
            SCREEN_MID_X = START_SCREEN_MID_X
            SCREEN_MID_Y = START_SCREEN_MID_Y
            gs.Enemy_list = []
            gs.Spawning_Tiles=  create_Enemy_Spawn_List(gs.Tiles_Open)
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
        if event.type == pygame.MOUSEBUTTONDOWN:                                                        # Move with right click
            if event.button == 3:               # right click
                dragging = True
                start_x = event.pos[0]          # current start point
                start_y = event.pos[1]
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 3:
                dragging = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:                                # Buy tile          
            if gs.Money >= 100:
                if bought_tile == None:
                    gs.Money -= 100
                bought_tile = t.Tile("path",0)
                bought_tile.open_sides = [True,False,False,True,False,False]
        if event.type == pygame.KEYDOWN and event.key == pygame.K_1:                                        
            if gs.Money >= 100:
                if bought_tile == None:
                    gs.Money -= 100
                bought_tile = t.Tile("path",0)
                bought_tile.open_sides = [True,False,True,False,False,False]
        if event.type == pygame.KEYDOWN and event.key == pygame.K_2:                                       
            if gs.Money >= 100:
                if bought_tile == None:
                    gs.Money -= 100
                bought_tile = t.Tile("path",0)
                bought_tile.open_sides = bought_tile.open_sides = [True,False,True,False,True,False]
        if event.type == pygame.KEYDOWN and event.key == pygame.K_3:                                       
            if gs.Money >= 100:
                if bought_tile == None:
                    gs.Money -= 100
                bought_tile = t.Tile("path",0)
                bought_tile.open_sides = bought_tile.open_sides = [True,True,False,True,False,False]
        if event.type == pygame.KEYDOWN and event.key == pygame.K_4:                                       
            if gs.Money >= 100:
                if bought_tile == None:
                    gs.Money -= 100
                bought_tile = t.Tile("path",0)
                bought_tile.open_sides = bought_tile.open_sides = [True,False,False,True,False,True]
        if event.type == pygame.KEYDOWN and event.key == pygame.K_g:                                       
            if gs.Money >= 100:
                if bought_tile == None:
                    gs.Money -= 100
                bought_tile = t.Tile("grass",0)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_q:                                    # Rotate tile
            if bought_tile != None:
                bought_tile.rotate(60)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_o:                                    # Open side of tile
            if bought_tile != None:                                        
                bought_tile.open_sides[0] = True

        if event.type == pygame.KEYDOWN and event.key == pygame.K_s:
            if gs.Spawning_Tiles:                                                          # Spawn enemy
                gs.Enemy_list.append(en.Basic_Enemy(gs.Spawning_Tiles[random.randint(0, len(gs.Spawning_Tiles) - 1)]))

        if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
            for enemy in gs.Enemy_list:
                print(enemy.next_tile)

        if event.type == pygame.KEYDOWN and event.key == pygame.K_w:
            for enemy in range(len(gs.Enemy_list)):
                en.move_enemy(gs.Tiles_Open,gs.Enemy_list[enemy])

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

    # Draw open tiles
    for i in gs.Tiles_Open:                                                                            # printing the tile position on screen
        pos = tile_to_pixel(i[0],i[1],SCREEN_MID_X,SCREEN_MID_Y, gs.Zoom)
        draw_Tile(gs.Tiles_Open[i],pos)
        #text_surface = MAIN_FONT.render(f"{i[0]},{i[1]}", True, BLACK)
        #text_rect = text_surface.get_rect(center=(pos[0], pos[1]))
        #screen.blit(text_surface, text_rect)

    # Tile Snapping
    if bought_tile != None:
        temp = get_exact_tile_pos(gs.Tiles_Surrounding, SCREEN_MID_X, SCREEN_MID_Y, pygame.mouse.get_pos(), gs.Zoom)
        if temp != None and temp in gs.Tiles_Surrounding and temp not in gs.Tiles_Open: 
            pos = tile_to_pixel(temp[0],temp[1],SCREEN_MID_X,SCREEN_MID_Y, gs.Zoom)
            draw_Tile(bought_tile,pos)
            if pygame.mouse.get_pressed()[0] and bought_tile != None and can_place(bought_tile,temp):
                gs.Tiles_Open[temp]= bought_tile
                gs.Tiles_Surrounding =  create_surrounding_tile_list(gs.Tiles_Open)
                bought_tile = None
                gs.Spawning_Tiles = create_Enemy_Spawn_List(gs.Tiles_Open)
        else:
            if get_exact_tile_pos(gs.Tiles_Open, SCREEN_MID_X, SCREEN_MID_Y, pygame.mouse.get_pos(), gs.Zoom) == None:
                draw_Tile(bought_tile,pygame.mouse.get_pos())

    for enemy in gs.Enemy_list:
        draw_enemy(enemy)    
    
    for enemy in gs.Enemy_list:
        en.calculate_next_tile(gs.Tiles_Open,enemy)
        en.move_enemy(enemy)
    text_surface = MAIN_FONT.render(f"money: {gs.Money}", True, BLACK)
    screen.blit(text_surface, (10, 10))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()