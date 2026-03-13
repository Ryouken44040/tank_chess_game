import pygame

# pygameの初期化（フォントやディスプレイを使う前に必要）
pygame.init()

screen = pygame.display.set_mode((960,720))
font = pygame.font.Font(None, 30)

leader_black = pygame.image.load("Image/leader_black.png").convert_alpha()
light_black = pygame.image.load("Image/light_black.png").convert_alpha()
midle_black = pygame.image.load("Image/midle_black.png").convert_alpha()
heavy_black = pygame.image.load("Image/heavy_black.png").convert_alpha()
destroyer_black = pygame.image.load("Image/destroyer_black.png").convert_alpha()
mortar_black = pygame.image.load("Image/mortar_black.png").convert_alpha()

leader_white = pygame.image.load("Image/leader_white.png").convert_alpha()
light_white = pygame.image.load("Image/light_white.png").convert_alpha()
midle_white = pygame.image.load("Image/midle_white.png").convert_alpha()
heavy_white = pygame.image.load("Image/heavy_white.png").convert_alpha()
destroyer_white = pygame.image.load("Image/destroyer_white.png").convert_alpha()
mortar_white = pygame.image.load("Image/mortar_white.png").convert_alpha()