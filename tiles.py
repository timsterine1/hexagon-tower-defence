class Tile:
    def __init__(self,tile_type,rotation,):
        self.tile_type = tile_type
        self.rotation = rotation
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
            self.Lives = 100  