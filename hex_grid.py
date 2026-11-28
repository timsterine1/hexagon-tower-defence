import math

TILE_LENGTH = 100

def calculate_hexagon_coordinates(x_pos, y_pos):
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

def get_exact_tile_pos(mouse_pos):
    pass