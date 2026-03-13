import pygame
import my_maps
import my_tank

class GameSerch:

    def __init__(self):
        self.atttacked_direction = 0
        self.mortar_targets = []
            
    def win_move_front(self,tank):
        if tank.tank_type == 0:
            if tank.team == 0 and tank.y == my_maps.now_map_size and tank.direction in [3,4,5]:
                return 1,1
            elif tank.team == 1 and tank.y == 1 and tank.direction in [0,1,7]:
                return 1,0
        return 0,0
    
    def win_move_back(self,tank):
        if tank.tank_type == 0:
            if tank.team == 0 and tank.y == my_maps.now_map_size and tank.direction in [0,1,7]:
                return 1,1
            elif tank.team == 1 and tank.y == 1 and tank.direction in [3,4,5]:
                return 1,0
        return 0,0

    def win_check(self,tank):
        if tank.tank_type == 0:
            if tank.team == 0 and tank.life == 1:
                return 1,tank.team
            elif tank.team == 1 and tank.life == 1:
                return 1,tank.team
        return 0,0

    def check_fire(self,tank,selected_tank):
        if self.attack_point(selected_tank) <= self.armor_point(tank,self.atttacked_direction):
            return True
        return False
    
    def fire(self,selected_tank,mode,turn_point,tank):
        # Mortarの場合: 複数候補からクリックで選択
        if selected_tank != None and tank != None:
            if selected_tank.tank_type == 5:
                for target in self.mortar_targets:
                    if target.x == tank.x and target.y == tank.y:
                        target.life = 1
                        self.mortar_targets = []
                        selected_tank = None
                        mode = 0
                        turn_point += 1
                        return selected_tank,mode,turn_point
            # 通常のtankの場合: 従来通り1体のみ
            else:
                if self.able_fire(selected_tank,self.atttacked_direction) != None and self.able_fire(selected_tank,self.atttacked_direction).x == tank.x and self.able_fire(selected_tank,self.atttacked_direction).y == tank.y:
                    self.able_fire(selected_tank,self.atttacked_direction).life = 1
                    selected_tank = None
                    mode = 0
                    turn_point += 1
                    return selected_tank,mode,turn_point

    def attack_point(self,selected_tank):
        if selected_tank == None:
            return None
        if selected_tank.tank_type in [0,1]:
            return 1
        if selected_tank.tank_type == 2:
            return 2
        if selected_tank.tank_type == 3:
            return 3
        elif selected_tank.tank_type == 4:
            return 4
        elif selected_tank.tank_type == 5:
            return 5

    def armor_point(self,tank,atttacked_direction):
        if tank.tank_type in [0,1,5]:
            if (atttacked_direction + 4) % 8 == tank.direction:
                return 1
            else:
                return 0
        elif tank.tank_type in [2,4]:
            if atttacked_direction == tank.direction:
                return 0
            elif (atttacked_direction + 4) % 8 == tank.direction:
                return 2
            else:
                return 1
        elif tank.tank_type == 3:
            if atttacked_direction == tank.direction:
                return 1
            elif (atttacked_direction + 4) % 8 == tank.direction:
                return 3
            else:
                return 2

    def attack_direction(self,selected_tank):
        if selected_tank == None:
            return None
        if selected_tank.tank_type == 5:
            targets = self.check_mortar_line(selected_tank.direction,selected_tank)
            if len(targets) == 0:
                return None
            return targets
        elif selected_tank.tank_type in [0,1,2,3]:
            targets = []
            for i in range(-1,2,1):
                tank = self.check_line(selected_tank.direction+i,selected_tank)
                if tank != None:
                    targets.append((tank,selected_tank.direction+i))
            if len(targets) == 0:
                return None
            return targets
        else:
            tank = self.check_line(selected_tank.direction,selected_tank)
            if tank == None:
                return None
            return [(tank, selected_tank.direction)]

    def able_fire(self,selected_tank,attack_direction):
        if self.attack_direction(selected_tank) == None:
            return None
        # attack_directionは(tank, 射線方向)のタプルリストを返す
        for tank, direction in self.attack_direction(selected_tank):
            if tank == None:
                continue
            if self.check_team(tank,selected_tank):
                continue
            if tank.life == 1:
                continue
            # 射線方向を記録（攻撃元→目標の方向）
            self.atttacked_direction = direction
            if self.check_fire(tank,selected_tank):
                continue
            if self.check_distance(tank,selected_tank):
                return tank
        return None

    def able_fire_mortar(self,selected_tank,attack_direction):
        """Mortar用: 攻撃可能な全候補をリストで返す"""
        targets = []
        if self.attack_direction(selected_tank) == None:
            return targets
        # attack_directionは(tank, 射線方向)のタプルリストを返す
        for tank, direction in self.attack_direction(selected_tank):
            if tank == None:
                continue
            if self.check_team(tank,selected_tank):
                continue
            if tank.life == 1:
                continue
            # 射線方向を記録して攻撃力チェック
            self.atttacked_direction = direction
            if self.check_fire(tank,selected_tank):
                continue
            targets.append(tank)
        return targets
    
    def check_mortar_line(self,direction,selected_tank):
        """Mortar用: 正面方向の射線上で3～5マスの距離にいるタンクを探す（壁・タンクを飛び越える）"""
        # 方向からx,yの増分を算出
        if direction in [0,1,7]:
            iy = -1
        elif direction in [3,4,5]:
            iy = 1
        else:
            iy = 0
        if direction in [5,6,7]:
            ix = -1
        elif direction in [1,2,3]:
            ix = 1
        else:
            ix = 0
        tanks = []
        for i in range(1,my_maps.now_map_size):
            nx = selected_tank.x + ix*i
            ny = selected_tank.y + iy*i
            # マップ範囲外ならこれ以上先は探索しない
            if nx < 0 or nx >= my_maps.now_map_size or ny < 0 or ny >= my_maps.now_map_size:
                break
            # 壁はスキップ（飛び越える）
            # 距離が3～5マスの範囲内かチェック
            if i >= 3 and i <= 5:
                found_tank = self.check_tank(nx, ny)
                if found_tank != None:
                    tanks.append((found_tank, direction))
        return tanks

    def check_team(self,tank,selected_tank):
        if tank == None:
            return False
        if selected_tank.team == tank.team:
            return True
        return False

    def check_distance(self,tank,selected_tank):
        if tank == None:
            return False
        if selected_tank.x == tank.x:
            direction = selected_tank.y - tank.y
        else:
            direction = selected_tank.x - tank.x
        if direction < -1 or direction > 1:
            return True
        return False
    
    def check_line(self,direction,selected_tank):
        direction = direction % 8
        if direction in [0,1,7]:
            iy = -1
        elif direction in [3,4,5]:
            iy = 1
        else:
            iy = 0
        if direction in [5,6,7]:
            ix = -1
        elif direction in [1,2,3]:
            ix = 1
        else:
            ix = 0
        for i in range(1,my_maps.now_map_size):
            if selected_tank.x + ix*i < 0 or selected_tank.x + ix*i >= my_maps.now_map_size or selected_tank.y + iy*i < 0 or selected_tank.y + iy*i >= my_maps.now_map_size:
                return None
            if self.check_wall(selected_tank.x + ix*i, selected_tank.y + iy*i):
                return None
            if self.check_tank(selected_tank.x + ix*i, selected_tank.y + iy*i) != None:
                return self.check_tank(selected_tank.x + ix*i, selected_tank.y + iy*i)
        return None

    def check_wall(self,x,y):
        if my_maps.now_map[y-1][x-1] == 1:
            return True
        return False

    def check_tank(self,x,y):
        for now_tank in my_maps.now_tanks:
            if now_tank.x == x and now_tank.y == y:
                return now_tank
        return None

    def chose_tank(self,x,y):
        for tank in my_maps.now_tanks:
            if tank.x == x and tank.y == y:
                return tank
        return None