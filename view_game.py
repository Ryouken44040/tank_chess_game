import pygame
import sys
import math
from enum import Enum
from dataclasses import dataclass
import my_environment
import my_maps
import my_tank
from game_serch import GameSerch

#ボタンの定数
x = 0
y = 0
TURNEND_BUTTON = pygame.Rect(960-100-70, 720/2-50-10, 100, 100)
TERNEND_BUTTON_TEXT = "turn end"
RETURN_BUTTON = pygame.Rect(10, 10, 20, 20)
RETURN_BUTTON_TEXT = my_environment.font.render("<-",True,(255,255,255))

def win_button(tank,game_serch):
    # タプルの最初の値が1なら勝利移動可能（チーム番号は関係なく表示する）
    if game_serch.win_move_front(tank)[0] == 1:
        pygame.draw.rect(my_environment.screen,(255,0,0),tank.BUTTON_FRONT)
    if game_serch.win_move_back(tank)[0] == 1:
        pygame.draw.rect(my_environment.screen,(255,0,0),tank.BUTTON_BACK)

def win_view(game_serch):
    for tank in my_maps.now_tanks:
        if game_serch.win_check(tank) == (1,0):
            text = my_environment.font.render("White Win!",True,(127,0,0))
            my_environment.screen.blit(text,(960/2-50,720/2-25))
        elif game_serch.win_check(tank) == (1,1):
            text = my_environment.font.render("Black Win!",True,(127,0,0))
            my_environment.screen.blit(text,(960/2-50,720/2-25))

def return_button():
    pygame.draw.rect(my_environment.screen, (0,0,0),RETURN_BUTTON)
    my_environment.screen.blit(RETURN_BUTTON_TEXT, (RETURN_BUTTON.x+5, RETURN_BUTTON.y+5))
  
def move_button(tank):
    if tank == None:
        return
    able_front = tank.able_front()
    able_back = tank.able_back()
    view_button(tank,able_front,able_back)

def move_button_2(tank):
    if tank == None:
        return
    able_front = tank.able_front()
    able_back = tank.able_back()
    view_button_2(tank,able_front)

def draw_attack(game_serch,selected_tank):
    # Mortarの場合: 全候補にターゲットマーカーを描画
    if selected_tank != None and selected_tank.tank_type == 5:
        game_serch.mortar_targets = game_serch.able_fire_mortar(selected_tank,game_serch.atttacked_direction)
        for t in game_serch.mortar_targets:
            target(t)
    # 通常のtankの場合: 1体のみ描画
    else:
        able_tank = game_serch.able_fire(selected_tank,game_serch.atttacked_direction)
        if able_tank != None:
            target(able_tank)

def view_smoke(tank):
    if tank.life == 1:
        pygame.draw.ellipse(my_environment.screen, (50,50,10), (tank.px-720/(my_maps.now_map_size+2)+2,tank.py-720/(my_maps.now_map_size+2)+2,720/(my_maps.now_map_size+2)-2,720/(my_maps.now_map_size+2)-2))

def target(tank):
    pygame.draw.circle(my_environment.screen, (255,0,0), (tank.px-720/(my_maps.now_map_size+2)/2,tank.py-720/(my_maps.now_map_size+2)/2), 720/(my_maps.now_map_size+2)/2-2, 2)
    pygame.draw.line(my_environment.screen,(255,0,0),(tank.px-720/(my_maps.now_map_size+2)/2,tank.py-720/(my_maps.now_map_size+2)),(tank.px-720/(my_maps.now_map_size+2)/2,tank.py),2)
    pygame.draw.line(my_environment.screen,(255,0,0),(tank.px-720/(my_maps.now_map_size+2),tank.py-720/(my_maps.now_map_size+2)/2),(tank.px,tank.py-720/(my_maps.now_map_size+2)/2),2)

def view_turnend_button(a):
    if a:
        pygame.draw.rect(my_environment.screen, (50,50,50), TURNEND_BUTTON)
    else:
        pygame.draw.rect(my_environment.screen, (225,0,0), TURNEND_BUTTON)
    turnend_button_text = my_environment.font.render(TERNEND_BUTTON_TEXT, True, (255,255,255))
    my_environment.screen.blit(turnend_button_text, (TURNEND_BUTTON.x+10, TURNEND_BUTTON.y+40))

def view():
    my_environment.screen.fill((225,225,225))
    make_board(my_environment,my_maps.now_map_size)
    draw_wall(my_maps.now_map_size,my_maps.now_map)
    draw_tanks(my_maps.now_tanks)

def view_button(tank,able_front,able_back):
    pygame.draw.rect(my_environment.screen, (255,255,255), tank.BUTTON_RIGHT)
    pygame.draw.rect(my_environment.screen, (255,255,255), tank.BUTTON_LEFT)
    if able_front:
        pygame.draw.rect(my_environment.screen, (255,255,255), tank.BUTTON_FRONT)
    if able_back:
        pygame.draw.rect(my_environment.screen, (255,255,255), tank.BUTTON_BACK)

def view_button_2(tank,able_front):
    pygame.draw.rect(my_environment.screen, (255,255,255), tank.BUTTON_RIGHT)
    pygame.draw.rect(my_environment.screen, (255,255,255), tank.BUTTON_LEFT)
    if able_front:
        pygame.draw.rect(my_environment.screen, (255,255,255), tank.BUTTON_FRONT)

def bored_line(my_environment,a):
    for i in range(a+2):
        for j in range(a+1):
            pygame.draw.line(my_environment.screen, (0, 0, 0), ((720/(a+2))*(i+1),0), ((720/(a+2))*(i+1),720))
            pygame.draw.line(my_environment.screen, (0, 0, 0), (0,(720/(a+2))*(j+1)), (720,(720/(a+2))*(j+1)))

alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
def bored_num(my_environment,a):
    for i in range(a):
        bored_num = my_environment.font.render(str(i+1), True, (0, 0, 0))
        bored_alphabet = my_environment.font.render(str(alphabet[i]),True,(0, 0, 0))
        my_environment.screen.blit(bored_num, ((720/(a+2))*(i+1)+7, 7))
        my_environment.screen.blit(bored_num, ((720/(a+2))*(i+1)+7, 720-7-20))
        my_environment.screen.blit(bored_alphabet,(7,(720/(a+2))*(i+1)+7))
        my_environment.screen.blit(bored_alphabet,(720-7-20,(720/(a+2))*(i+1)+7))

def bored_paint(my_environment,a):
    for i in range(a):
        for j in range(a):
            if (i + j) % 2 == 1:
                pygame.draw.rect(my_environment.screen,(100,100,100),pygame.Rect(720/(a+2)*(i+1)+1,(720/(a+2))*(j+1)+1,720/(a+2),720/(a+2)))
            elif (i + j) % 2 == 0:
                pygame.draw.rect(my_environment.screen,(125,125,125),pygame.Rect(720/(a+2)*(i+1)+1,(720/(a+2))*(j+1)+1,720/(a+2),720/(a+2)))

def make_board(my_environment,a):
    bored_paint(my_environment,a)
    bored_line(my_environment,a)
    bored_num(my_environment,a)

def draw_wall(a,b):
    for i in range(a):
        for j in range(a):
            if b[i][j] == 1:
                pygame.draw.rect(my_environment.screen,(150,150,100),pygame.Rect(720/(a+2)*(j+1)+1,(720/(a+2))*(i+1)+1,720/(a+2)-1,720/(a+2)-1))

def draw_tanks(map_tanks:list):
    for tank in map_tanks:
        if tank.team == 0:
            my_tank.Tank.draw_tank(tank)
        elif tank.team == 1:
            my_tank.Tank.draw_tank(tank)