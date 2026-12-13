import tiles as t
from hex_grid import create_surrounding_tile_list

Lives = 100
Money = 1000
Stones = 0
Wood = 0

Elapsed_time = 0
Game_speed = 1
Zoom = 1
game_running = True

start_Tile = t.Tile("path",0)
start_Tile.open_sides = [True,False,False,False,False,False] 

Tiles_Open = {(0,0):start_Tile}
Tiles_Surrounding =  create_surrounding_tile_list(Tiles_Open)