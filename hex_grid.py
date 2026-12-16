import math

TILE_LENGTH = 90 



def calculate_hexagon_coordinates(x_pos: float, y_pos: float , zoom: float)-> list:
    coordinates = [] #x,y
    Tile_Lenghth = TILE_LENGTH * zoom
    mouse_x = x_pos
    mouse_y = y_pos
    First_Layer_Left    =   mouse_x - (0.5 *Tile_Lenghth) , mouse_y + math.sqrt((Tile_Lenghth**2)-(0.5 * Tile_Lenghth)**2)
    First_Layer_Right   =   mouse_x + (0.5 *Tile_Lenghth),First_Layer_Left[1]
    Second_Layer_Left   =   mouse_x - Tile_Lenghth,mouse_y
    Second_Layer_Right  =   mouse_x + Tile_Lenghth,mouse_y
    Last_Layer_Left     =   First_Layer_Left[0],mouse_y - math.sqrt((Tile_Lenghth**2)-(0.5 * Tile_Lenghth)**2)
    Last_Layer_Right    =   First_Layer_Right[0],Last_Layer_Left[1]
    
    temp = [Last_Layer_Left,Last_Layer_Right,
            Second_Layer_Right,First_Layer_Right,
            First_Layer_Left,Second_Layer_Left] # sieht zwar kake aus aber muss das so machen weil es sonnst falsch rum waere oben waere unten
    for i in temp:
        coordinates.append(i)
    return coordinates

def get_exact_tile_pos(tiles: list, midx: int ,midy: int ,mouse_pos: tuple[int,int], zoom: float)->list[int,int] | None:
    mouse_x = mouse_pos[0]
    mouse_y = mouse_pos[1]
    Tile_Lenghth = TILE_LENGTH * zoom
    smalest_tile_distance = 99999
    smalest_tile = None
    for tile in tiles:
        tile_x = tile[0]*Tile_Lenghth * 1.5 + midx
        tile_y = tile[1]*Tile_Lenghth * math.sqrt(3)*0.5 + midy 
        distance_x = (mouse_x - tile_x)**2
        distance_y = (mouse_y - tile_y)**2
        whole_distance = math.sqrt(distance_x + distance_y)
        if whole_distance < smalest_tile_distance:
            smalest_tile_distance = whole_distance
            smalest_tile = tile
    if smalest_tile_distance < Tile_Lenghth:
        return smalest_tile

def create_surrounding_tile_list(open_tile_list: list)-> list:
    surrounding_tile_list = []
    for tile in open_tile_list:
        for x in range(-1,2):
            for y in range(-2,3):
                if (tile[0] + x) % 2 == 0 and (tile[1] + y) % 2 == 0:
                    temp = (tile[0] + x, tile[1] + y)
                    if temp not in open_tile_list and temp not in surrounding_tile_list:
                        surrounding_tile_list.append(temp)
                if (tile[0] + x) % 2 == 1 and (tile[1] + y) % 2 == 1:
                    temp = (tile[0] + x, tile[1] + y)
                    if temp not in open_tile_list and temp not in surrounding_tile_list:
                        surrounding_tile_list.append(temp)
    return surrounding_tile_list

def tile_to_pixel(tilex,tiley,Screen_mid_x,Screen_mid_y, zoom: float)->tuple[float, float]:
    Tile_Lenghth = TILE_LENGTH * zoom
    return tilex * Tile_Lenghth * 1.5 + Screen_mid_x, tiley * Tile_Lenghth * math.sqrt(3) * 0.5 + Screen_mid_y

def create_Enemy_Spawn_List(open_tile_list):
    Enemy_spawn_list = []
    for pos in open_tile_list:
        Tile = open_tile_list[pos]
        x,y = pos
        if Tile.tile_type == "path":
            temp_aenderung = [(0,-2),(1,-1),(1,1),(0,2),(-1,1),(-1,-1)]
            aenderung = []
            index = 0
            for side in Tile.open_sides:
                if side == True:
                    aenderung.append(temp_aenderung[index])
                index += 1
            for dx, dy in aenderung:
                compared_object = (x+dx, y + dy)
                if compared_object not in open_tile_list and pos not in Enemy_spawn_list:
                    Enemy_spawn_list.append(pos)
    return Enemy_spawn_list