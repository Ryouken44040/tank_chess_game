import pygame
import sys
import math
from enum import Enum
from dataclasses import dataclass
import my_environment

#ボタンの定数
RETURN_BUTTON = pygame.Rect(10, 10, 20, 20)
MAP1 = pygame.Rect(960/2-150, 720/2-25, 120, 50)
MAP2 = pygame.Rect(960/2+30, 720/2-25, 120, 50)

RETURN_BUTTON_TEXT = my_environment.font.render("<-",True,(255,255,255))
MAP1_TEXT = my_environment.font.render("Map1",True,(255,255,255))
MAP2_TEXT = my_environment.font.render("Map2",True,(255,255,255))

def view():
    my_environment.screen.fill((225,225,225))
    pygame.draw.rect(my_environment.screen, (0,0,0),RETURN_BUTTON)
    my_environment.screen.blit(RETURN_BUTTON_TEXT,(10+5,10+5))
    pygame.draw.rect(my_environment.screen, (0,0,0),MAP1)
    my_environment.screen.blit(MAP1_TEXT,(960/2-150+30,720/2-25+10))
    pygame.draw.rect(my_environment.screen, (0,0,0),MAP2)
    my_environment.screen.blit(MAP2_TEXT,(960/2+30+30,720/2-25+10))



