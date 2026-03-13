import pygame
import my_environment
import my_maps
import math

class Tank:

    def __init__(self,x,y,team:bool,tank_type,direction,life:bool):# number,x,y,0:black 1:white,leader:0 light:1 midle:2 heavy:3 destroyer:4 mortar:5 direction 0~7
        self.x = int(x)
        self.px = 720/(my_maps.now_map_size+2) * (self.x+1)
        self.y = int(y)
        self.py = 720/(my_maps.now_map_size+2) * (self.y+1)
        self.team = team  # "black" or "white"
        self.tank_type = tank_type  # "leader", "light", "midle", "heavy", "destroyer", "mortar"
        self.direction = direction #0~7
        self.life = life
        self.BUTTON_FRONT = 0
        self.BUTTON_RIGHT = 0
        self.BUTTON_LEFT = 0
        self.BUTTON_BACK = 0
        self.smoke = 0

        self.images = [[my_environment.leader_black,my_environment.light_black,my_environment.midle_black,my_environment.heavy_black,my_environment.destroyer_black,my_environment.mortar_black],
                  [my_environment.leader_white,my_environment.light_white,my_environment.midle_white,my_environment.heavy_white,my_environment.destroyer_white,my_environment.mortar_white]]
    
    def front(self):
        if self.direction % 8 in [1,0,7]:
            y = self.y - 1
        elif self.direction % 8 in [5,4,3]:
            y = self.y + 1
        else:
            y = self.y
        if self.direction % 8 in [7,6,5]:
            x = self.x - 1
        elif self.direction % 8 in [1,2,3]:
            x = self.x + 1
        else:
            x = self.x
        return x,y

    def back(self):
        if self.direction % 8 in [1,0,7]:
            y = self.y + 1
        elif self.direction % 8 in [5,4,3]:
            y = self.y - 1
        else:
            y = self.y
        if self.direction % 8 in [7,6,5]:
            x = self.x + 1
        elif self.direction % 8 in [1,2,3]:
            x = self.x - 1
        else:
            x = self.x
        return x,y

    def able_front(self):
        x,y = self.front()
        if x < 1 or y < 1 or x >= my_maps.now_map_size+1 or y >= my_maps.now_map_size+1:
            return False
        for tank in my_maps.now_tanks:
            if tank.x == x and tank.y == y:
                return False
        if my_maps.now_map[y-1][x-1] == 0:
            return True
        return False
    
    def able_back(self):
        x,y = self.back()
        if x < 1 or y < 1 or x >= my_maps.now_map_size+1 or y >= my_maps.now_map_size+1:
            return False
        for tank in my_maps.now_tanks:
            if tank.x == x and tank.y == y:
                return False
        if my_maps.now_map[y-1][x-1] == 0:
            return True
        return False
    
    def move_point(self):
        if self.tank_type in [0,1]:
            return int(5)
        elif self.tank_type in [2,4]:
            return int(4)
        elif self.tank_type in [3,5]:
            return int(3)

    def update_button(self):
        self.px = 720/(my_maps.now_map_size+2) * (self.x+1)
        self.py = 720/(my_maps.now_map_size+2) * (self.y+1)
        self.BUTTON_FRONT = pygame.Rect(self.px-720/(my_maps.now_map_size+2)/2-math.cos((self.direction+2)*math.pi/4)*60-15,self.py-720/(my_maps.now_map_size+2)/2-math.sin((self.direction+2)*math.pi/4)*60-15,30,30)
        self.BUTTON_RIGHT = pygame.Rect(self.px-720/(my_maps.now_map_size+2)/2-math.cos((self.direction+3)*math.pi/4)*60-15,self.py-720/(my_maps.now_map_size+2)/2-math.sin((self.direction+3)*math.pi/4)*60-15,30,30)
        self.BUTTON_LEFT = pygame.Rect(self.px-720/(my_maps.now_map_size+2)/2-math.cos((self.direction+1)*math.pi/4)*60-15,self.py-720/(my_maps.now_map_size+2)/2-math.sin((self.direction+1)*math.pi/4)*60-15,30,30)
        self.BUTTON_BACK = pygame.Rect(self.px-720/(my_maps.now_map_size+2)/2-math.cos((self.direction+6)*math.pi/4)*60-15,self.py-720/(my_maps.now_map_size+2)/2-math.sin((self.direction+6)*math.pi/4)*60-15,30,30)
        
    def draw_tank(self):
        img = pygame.transform.scale(self.images[self.team][self.tank_type],(720/(my_maps.now_map_size+2),720/(my_maps.now_map_size+2)))
        img = pygame.transform.rotate(img,self.direction*-45)
        my_environment.screen.blit(img,img.get_rect(center=(720/(my_maps.now_map_size+2)*(self.x)+720/(my_maps.now_map_size+2)/2,720/(my_maps.now_map_size+2)*(self.y)+720/(my_maps.now_map_size+2)/2)))

    def move_front(self):
        if self.direction % 8 in [1,0,7]:
            self.y -= 1
        elif self.direction % 8 in [5,4,3]:
            self.y += 1
        if self.direction % 8 in [7,6,5]:
            self.x -= 1
        elif self.direction % 8 in [1,2,3]:
            self.x += 1
        self.update_button()
    
    def move_right(self):
        self.direction += 1
        if self.direction == 8:
            self.direction = 0
        self.update_button()
    
    def move_left(self):
        self.direction -= 1
        if self.direction == -1:
            self.direction = 7
        self.update_button()

    def move_back(self):
        if self.direction % 8 in [1,0,7]:
            self.y += 1
        elif self.direction % 8 in [5,4,3]:
            self.y -= 1
        if self.direction % 8 in [7,6,5]:
            self.x += 1
        elif self.direction % 8 in [1,2,3]:
            self.x -= 1
        self.update_button()
    
    def fire(self):
        print("fire")

    def turn_end(self):
        print("turn_end")