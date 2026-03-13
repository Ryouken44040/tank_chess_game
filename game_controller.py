import view_game
import pygame
import sys
import my_maps
import my_tank
import game_serch

class GameController():

    def __init__(self):
        pygame.init()
        self.game_serch = game_serch.GameSerch()
        self.running = True
        self.mode = 0
        self.selected_tank = None
        self.selecting_tank_point = 0
        self.turn_point = 0
        self.atttacked_direction = 0
        self.mortar_targets = []  # Mortar用の攻撃候補リスト
        self.win_team = None
        self.run()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.mode == 4:
                        self.win(event)
                    else:
                        result = self.game_serch.fire(self.selected_tank,self.mode,self.turn_point,self.game_serch.chose_tank(*self.click(event)))                    
                        if result != None:
                            self.selected_tank, self.mode, self.turn_point = result
                        else:
                            self.turn(event)
                    if view_game.RETURN_BUTTON.collidepoint(event.pos):
                        self.return_run()

            view_game.view()
            view_game.return_button()
            if self.selected_tank != None:
                view_game.draw_attack(self.game_serch,self.selected_tank)
                if self.mode == 1:
                    view_game.move_button(self.selected_tank)
                    view_game.win_button(self.selected_tank,self.game_serch)
                if self.mode == 2:
                    view_game.move_button_2(self.selected_tank)
                    view_game.win_button(self.selected_tank,self.game_serch)
            if self.mode == 0 or self.mode == 1:
                view_game.view_turnend_button(True)
            elif self.mode == 2 or self.mode == 3:
                view_game.view_turnend_button(False)
            for tank in my_maps.now_tanks:
                view_game.view_smoke(tank)
                # リーダーが撃破されたか毎フレームチェック
                win_result = self.game_serch.win_check(tank)
                if win_result[0] == 1:
                    # 撃破されたリーダーのチームの「逆のチーム」が勝利
                    self.win_team = 1 - win_result[1]
                    self.mode = 4
            if self.mode == 4:
                view_game.win_view(self.game_serch)
            pygame.display.update()
    
    def return_run(self):
        self.running = False

    def turn(self,event):
        if self.mode == 0:
            self.selected_tank = self.selecting_tank(event)
            if self.selected_tank != None and self.turn_point % 2 == self.selected_tank.team and self.selected_tank.life == 0:
                self.selecting_tank_point = int(self.selected_tank.move_point())
                self.mode = 1
            else:
                self.selected_tank = None
        elif self.mode == 1:
            self.wait_click(event)
        elif self.mode == 2:
            self.turn_move(event)
            if self.selecting_tank_point == 0:
                self.mode = 3
        elif self.mode == 3:
            self.turn_end(event)

    def win(self,event):
        if view_game.RETURN_BUTTON.collidepoint(event.pos):
            self.return_run()

    def turn_end(self,event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if view_game.TURNEND_BUTTON.collidepoint(event.pos):
                self.mode = 0
                self.selected_tank = None
                self.turn_point += 1

    def turn_move(self,event):
        view_game.move_button(self.selected_tank)
        view_game.move_button_2(self.selected_tank)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.selected_tank.BUTTON_FRONT.collidepoint(event.pos):
                result = self.game_serch.win_move_front(self.selected_tank)
                if result[0] == 1:
                    self.win_team = result[1]
                    self.mode = 4
                    return
                if self.selected_tank.able_front():
                    self.selected_tank.move_front()
                    self.mode = 2
                    self.selecting_tank_point -= 1
            elif self.selected_tank.BUTTON_RIGHT.collidepoint(event.pos):
                self.selected_tank.move_right()
                self.mode = 2
                self.selecting_tank_point -= 1
            elif self.selected_tank.BUTTON_LEFT.collidepoint(event.pos):
                self.selected_tank.move_left()
                self.mode = 2
                self.selecting_tank_point -= 1
            elif view_game.TURNEND_BUTTON.collidepoint(event.pos):
                self.selected_tank.turn_end()
                self.selected_tank = None
                self.mode = 0
                self.turn_point += 1
            elif self.game_serch.win_move_front(self.selected_tank) == (1,0) or self.game_serch.win_move_back(self.selected_tank) == (1,0):
                self.mode = 4

    def wait_click(self,event):
        view_game.move_button(self.selected_tank)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.selected_tank.BUTTON_FRONT.collidepoint(event.pos):
                result = self.game_serch.win_move_front(self.selected_tank)
                if result[0] == 1:
                    self.win_team = result[1]
                    self.mode = 4
                    return
                if self.selected_tank.able_front():
                    self.selected_tank.move_front()
                    self.mode = 2
                    self.selecting_tank_point -= 1
            elif self.selected_tank.BUTTON_RIGHT.collidepoint(event.pos):
                self.selected_tank.move_right()
                self.mode = 2
                self.selecting_tank_point -= 1
            elif self.selected_tank.BUTTON_LEFT.collidepoint(event.pos):
                self.selected_tank.move_left()
                self.mode = 2
                self.selecting_tank_point -= 1
            elif self.selected_tank.BUTTON_BACK.collidepoint(event.pos):
                result = self.game_serch.win_move_back(self.selected_tank)
                if result[0] == 1:
                    self.win_team = result[1]
                    self.mode = 4
                    return
                if self.selected_tank.able_back():
                    self.selected_tank.move_back()
                    self.selected_tank = None
                    self.mode = 0
                    self.turn_point += 1
            elif self.game_serch.win_move_front(self.selected_tank) == (1,0) or self.game_serch.win_move_back(self.selected_tank) == (1,0):
                self.mode = 4
            else:
                self.mode = 0
                self.selected_tank = None
    
    def selecting_tank(self,event):
        x,y = self.click(event)
        return self.game_serch.chose_tank(x,y)

    def click(self,event):
        x,y = event.pos
        x,y = self.coordinate_change(x,y)
        return x,y

    def coordinate_change(self,x,y):
        x = x - 720/(my_maps.now_map_size+2)
        y = y - 720/(my_maps.now_map_size+2)
        x = x // (720/(my_maps.now_map_size+2))
        y = y // (720/(my_maps.now_map_size+2))
        return int(x+1),int(y+1)