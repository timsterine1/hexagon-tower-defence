import gamestate as gs
import hex_grid as he
import random
import math
class Basic_Enemy:
    def __init__(self,spawn_point):
        self.health = 100
        self.speed = 0.01
        self.damage = 5
        self.reward = 5

        self.size = 10 * random.uniform(0.8, 1.2)
        self.reached_base = False

        self.random_x_offset = random.uniform(-0.2, 0.2)
        self.random_y_offset = random.uniform(-0.3, 0.3)
        self.x_pos = spawn_point[0]  + self.random_x_offset
        self.y_pos = spawn_point[1]  + self.random_y_offset
        self.current_tile = spawn_point
        self.previous_tile = None
        
        self.next_tile = None

def spawn_enemy(spawn_tile):
    gs.Enemy_list.append(Basic_Enemy(spawn_tile))

def calculate_next_tile(open_tile_list,enemy):
    aenderung = [(0,-2),(1,-1),(1,1),(0,2),(-1,1),(-1,-1)]
    index = 0
    for side in open_tile_list[enemy.current_tile].open_sides:
        if side == True:
            temp_next_tile = (enemy.current_tile[0]+aenderung[index][0],enemy.current_tile[1]+aenderung[index][1])
            if temp_next_tile != enemy.previous_tile and temp_next_tile in open_tile_list:
                enemy.next_tile = temp_next_tile 
        index += 1

def move_enemy(enemy):
    if abs(enemy.x_pos) < 1 and abs(enemy.y_pos) < 1:
        enemy.reached_base = True
    else:
        end_x_pos = enemy.next_tile[0] + enemy.random_x_offset
        end_y_pos = enemy.next_tile[1] + enemy.random_y_offset
        x_right = False
        y_right = False
        dx = abs(end_x_pos - enemy.x_pos)
        dy = abs(end_y_pos - enemy.y_pos)
        distance = math.sqrt(dx**2 + dy**2)                              
        if dx > enemy.speed:
            if end_x_pos > enemy.x_pos:
                enemy.x_pos += enemy.speed * (dx / distance)       
            elif end_x_pos < enemy.x_pos:
                enemy.x_pos -= enemy.speed * (dx / distance)
        else:
            enemy.x_pos = end_x_pos
            x_right = True

        if dy > enemy.speed:   
            if end_y_pos > enemy.y_pos:
                enemy.y_pos += enemy.speed  * (dy / distance)       
            elif end_y_pos < enemy.y_pos:
                enemy.y_pos -= enemy.speed * (dy / distance)
        else:
            enemy.y_pos = end_y_pos
            y_right = True

        if x_right == True and y_right == True:
            enemy.previous_tile = enemy.current_tile
            enemy.current_tile = enemy.next_tile
            calculate_next_tile(gs.Tiles_Open,enemy)

def clean_up(enemy):
    if enemy.reached_base == True:
        gs.Lives -= enemy.damage
        if gs.Lives < 0:
            gs.Game_over = True
    if enemy.health <= 0:
        gs.Money += enemy.reward
        gs.Enemy_list.remove(enemy)

def kill_enemy_with_mouse(mouse_pos,enemy_list,screen_mid_x,screen_mid_y,zoom):
    for enemy in enemy_list:
        enemy_x = he.tile_to_pixel(enemy.x_pos, enemy.x_pos, screen_mid_x, screen_mid_y, zoom)[0]
        enemy_y = he.tile_to_pixel(enemy.y_pos, enemy.y_pos, screen_mid_x, screen_mid_y, zoom)[1]
        if abs(mouse_pos[0] - enemy_x) <= 30*zoom and abs(mouse_pos[1] - enemy_y) <= 30*zoom:
            enemy.health -= 200
    