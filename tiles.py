import hex_grid as he
class Tile:
    def __init__(self,tile_type,rotation,shape=None):
        self.tile_type = tile_type
        self.rotation = rotation
        self.is_placed = False
        self.shape = shape
        Path_types = {"edge_path": [False,True,False,True,False,False], "x_path": [False,True,True,False,True,True], 
                    "t_path": [True,True,False,True,False,True], "l_path": [True,False,False,True,False,True], 
                    "straight_path": [True,False,False,True,False,False], "y_path": [False,True,False,True,False,True]} 
        if shape:
            self.open_sides = Path_types[shape]
        else:
            self.open_sides = [False,False,False,False,False,False] 
                    
    def rotate(self,rotation):
        self.rotation += rotation
        if self.rotation >= 360:
            self.rotation -= 360
        for spin in range (rotation // 60):
            last_State = self.open_sides[-1]
            self.open_sides.pop()
            self.open_sides.insert(0,last_State)     # inser(index,content)   

class Base():
    def __init__(self):
        self.tile_type = "Base"
        self.open_sides = [True,False,False,False,False,False]
        self.range = 5
        self.damage = 200
        self.is_shooting = False
    def calculate_slingshot_end_point(mouse_pos,mid_x,mid_y,zoom):
        base_pos = he.tile_to_pixel(0,0,mid_x,mid_y,zoom)
        if mouse_pos[0] > base_pos[0]:
            end_x = base_pos[0] - (mouse_pos[0] - base_pos[0])
        else:
            end_x = base_pos[0] - (mouse_pos[0] - base_pos[0])

        if mouse_pos[1] > base_pos[1]:
            end_y = base_pos[1] - (mouse_pos[1] - base_pos[1])
        else:
            end_y = base_pos[1] - (mouse_pos[1] - base_pos[1])
        return end_x,end_y    