import tiles as t
from hex_grid import create_surrounding_tile_list

def gamestate_setup():
    global Game_over,Lives,Money,Stone,Wood,Elapsed_time,Game_speed,Zoom,game_running,Tiles_Open,Tiles_Surrounding,Spawning_Tiles,Enemy_list
    Game_over = False
    Lives = 100
    Money = 1000
    Stone = 0
    Wood = 0

    Elapsed_time = 0
    Game_speed = 1
    Zoom = 1
    game_running = True

    Tiles_Open = {(0,0):t.Base()}
    Tiles_Surrounding =  create_surrounding_tile_list(Tiles_Open)
    Spawning_Tiles = []
    Enemy_list = []
gamestate_setup()