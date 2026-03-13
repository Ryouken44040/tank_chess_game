import pygame
import sys
import math
from enum import Enum
from dataclasses import dataclass
import my_environment

#ボタンの定数
START_BUTTON1 = pygame.Rect(960/2-60, 720/2-50, 120, 50)

START_BUTTON1_TEXT = my_environment.font.render("Start",True,(255,255,255))

def view():
    my_environment.screen.fill((225,225,225))
    pygame.draw.rect(my_environment.screen, (0,0,0),START_BUTTON1)
    my_environment.screen.blit(START_BUTTON1_TEXT,(960/2-60+30,720/2-50+10))




