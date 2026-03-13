import view_chose
import pygame
import sys
import game_controller
import my_maps

class ChoseController():

    def __init__(self):
        self.running = True
        self.run()

    def run(self):
        while self.running:
            view_chose.view()
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if view_chose.MAP1.collidepoint(event.pos):
                        self.shose1_run()
                    elif view_chose.MAP2.collidepoint(event.pos):
                        self.shose2_run()
                    elif view_chose.RETURN_BUTTON.collidepoint(event.pos):
                        self.return_run()

    def shose1_run(self):
        # map_1インスタンスからgenelate_mapで2次元リストを生成
        my_maps.now_map_size = my_maps.map_1_size
        my_maps.now_map = my_maps.map_1.genelate_map()
        my_maps.now_map_taple = my_maps.map_1
        my_maps.now_tanks = my_maps.map_1_tanks
        for tank in my_maps.now_tanks:
            tank.update_button()
        game_controller.GameController()

    def shose2_run(self):
        # map_2インスタンスからgenelate_mapで2次元リストを生成
        my_maps.now_map_size = my_maps.map_2_size
        my_maps.now_map = my_maps.map_2.genelate_map()
        my_maps.now_map_taple = my_maps.map_2
        my_maps.now_tanks = my_maps.map_2_tanks
        for tank in my_maps.now_tanks:
            tank.update_button()
        game_controller.GameController()

    def return_run(self):
        # GameControllerのインスタンスを生成して実行する
        self.running = False

