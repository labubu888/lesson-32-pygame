import math
import random
import pygame


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 180
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
BULLET_SPEED_Y = 10
COLLISION_DISTANCE = 27


pygame.init()


screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))


background = pygame.image.load('bg.png')


pygame.display.set_caption("Space Invater")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)


playerImg = pygame.image.load('playr.png')
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerx_change = 0


enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for _I in range(num_of_enemies):
    enemyImg.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0, SCREEN_WIDTH - 64))
enemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
enemyX_change.append(ENEMY_SPEED_X)
enemyY_change.append(ENEMY_SPEED_Y)


bulletImg = pygame.image.load('bullet.png')
bulletX = 0

