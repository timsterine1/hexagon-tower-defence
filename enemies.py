import gamestate as gs
import random
class Basic_Enemy:
    def __init__(self,spawn_point):
        self.health = 100
        self.speed = 0.1
        self.x_pos = spawn_point[0]  + random.uniform(-0.2, 0.2)
        self.y_pos = spawn_point[1]  + random.uniform(-0.3, 0.3)
        self.size = 10 * random.uniform(0.8, 1.2)
        

def spawn_enemy(spawn_tile):
    gs.Enemy_list.append(Basic_Enemy(spawn_tile))
def move_enemy(open_tile_list,enemy):
    enemy.x_pos += enemy.speed                