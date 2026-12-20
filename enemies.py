import gamestate as gs
import hex_grid as he
import random
class Basic_Enemy:
    def __init__(self,spawn_point):
        self.health = 100
        self.speed = 0.01
        self.random_x_offset = random.uniform(-0.2, 0.2)
        self.random_y_offset = random.uniform(-0.3, 0.3)
        self.x_pos = spawn_point[0]  + self.random_x_offset
        self.y_pos = spawn_point[1]  + self.random_y_offset
        self.size = 10 * random.uniform(0.8, 1.2)
        self.current_tile = spawn_point
        self.previous_tile = None
        self.next_tile = None
def spawn_enemy(spawn_tile):
    gs.Enemy_list.append(Basic_Enemy(spawn_tile))

def calculate_next_tile(open_tile_list,enemy):
    pass
    aenderung = [(0,-2),(1,-1),(1,1),(0,2),(-1,1),(-1,-1)]
    index = 0
    for side in open_tile_list[enemy.current_tile].open_sides:
        if side == True:
            temp_next_tile = (enemy.current_tile[0]+aenderung[index][0],enemy.current_tile[1]+aenderung[index][1])
            if temp_next_tile != enemy.previous_tile and temp_next_tile in open_tile_list:
                enemy.next_tile = temp_next_tile 
        index += 1

def move_enemy(enemy):
    pass

    end_x_pos = enemy.next_tile[0] + enemy.random_x_offset
    end_y_pos = enemy.next_tile[1] + enemy.random_y_offset

    if end_x_pos > enemy.x_pos:
        enemy.x_pos += enemy.speed         
    elif end_x_pos < enemy.x_pos:
        enemy.x_pos -= enemy.speed

    if end_y_pos > enemy.y_pos:
        enemy.y_pos += enemy.speed         
    elif end_y_pos < enemy.y_pos:
        enemy.y_pos -= enemy.speed
