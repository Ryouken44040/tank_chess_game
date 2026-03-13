import view_main
import pygame
import sys
import game_controller
import shose_controller

class MainController():

    def __init__(self):
        self.running = True
        self.run()

    def run(self):
        while self.running:
            view_main.view()
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if view_main.START_BUTTON1.collidepoint(event.pos):
                        self.game_run()

    def game_run(self):
        # GameControllerのインスタンスを生成して実行する
        shose_controller.ChoseController()


