import tiles as t
from hex_grid import create_surrounding_tile_list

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
Spawning_Tiles = create_surrounding_tile_list(Tiles_Open)
Enemy_list = []