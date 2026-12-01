import math

TILE_LENGTH = 100

def calculate_hexagon_coordinates(x_pos: float, y_pos: float)-> list:
    coordinates = [] #x,y
    mouse_x = x_pos
    mouse_y = y_pos
    First_Layer_Left    =   mouse_x - (0.5 *TILE_LENGTH) , mouse_y + math.sqrt((TILE_LENGTH**2)-(0.5 * TILE_LENGTH)**2)
    First_Layer_Right   =   mouse_x + (0.5 *TILE_LENGTH),First_Layer_Left[1]
    Second_Layer_Left   =   mouse_x - TILE_LENGTH,mouse_y
    Second_Layer_Right  =   mouse_x + TILE_LENGTH,mouse_y
    Last_Layer_Left     =   First_Layer_Left[0],mouse_y - math.sqrt((TILE_LENGTH**2)-(0.5 * TILE_LENGTH)**2)
    Last_Layer_Right    =   First_Layer_Right[0],Last_Layer_Left[1]
    
    temp = [First_Layer_Left,First_Layer_Right,
            Second_Layer_Right,Last_Layer_Right,
            Last_Layer_Left,Second_Layer_Left]
    for i in temp:
        coordinates.append(i)
    return coordinates

def get_exact_tile_pos(tiles: list, midx: int ,midy: int ,mouse_pos: tuple[int,int])->list[int,int] | None:
    mouse_x = mouse_pos[0]
    mouse_y = mouse_pos[1]
    smalest_tile_distance = 99999
    smalest_tile = None
    for tile in tiles:
        tile_x = tile[0]*TILE_LENGTH * 1.5 + midx
        tile_y = tile[1]*TILE_LENGTH * math.sqrt(3)*0.5 + midy 
        distance_x = (mouse_x - tile_x)**2
        distance_y = (mouse_y - tile_y)**2
        whole_distance = math.sqrt(distance_x + distance_y)
        if whole_distance < smalest_tile_distance:
            smalest_tile_distance = whole_distance
            smalest_tile = tile
    if smalest_tile_distance < TILE_LENGTH:
        return smalest_tile

def create_surrounding_tile_list(open_tile_list: list)-> list:
    surrounding_tile_list = []
    for tile in open_tile_list:
        for x in range(-1,2):
            for y in range(-2,3):
                if (tile[0] + x) % 2 == 0 and (tile[1] + y) % 2 == 0:
                    temp = [tile[0] + x, tile[1] + y]
                    if temp not in open_tile_list and temp not in surrounding_tile_list:
                        surrounding_tile_list.append(temp)
                if (tile[0] + x) % 2 == 1 and (tile[1] + y) % 2 == 1:
                    temp = [tile[0] + x, tile[1] + y]
                    if temp not in open_tile_list and temp not in surrounding_tile_list:
                        surrounding_tile_list.append(temp)
    return surrounding_tile_list

def tile_to_pixel(tilex,tiley,Screen_mid_x,Screen_mid_y)->tuple[float, float]:
    return tilex * TILE_LENGTH * 1.5 + Screen_mid_x, tiley * TILE_LENGTH * math.sqrt(3) * 0.5 + Screen_mid_y
