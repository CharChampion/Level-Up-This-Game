import pygame
import random
import math

width = 800
height = 500
player_start_x = 370
player_start_y = 380
enemy_start_y_min = 50
enemy_start_y_max = 150
enemyxspeed = 4
enemyyspeed = 40
bulletyspeed = 10
collisiondistance = 27

pygame.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode((width, height))
background = pygame.image.load('https://media.istockphoto.com/id/1403514917/vector/planets-and-nebula-background-in-pixel-art-style.jpg?s=612x612&w=0&k=20&c=deM3kIYe6eT9xlL-6eUgNvnqvSyPDjJfg7vQLHQ394w=')
background = pygame.transform.scale(background, (width, height))
pygame.display.set_caption("Space Game 2")
icon = pygame.image.load("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSUXMwRt5xDbQx7ZMZKZJuFN1Uuk3j4QJ6PYg&s")
pygame.display.set_icon(icon)

playerimg = pygame.image.load('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRmj3t0ScwxTV4Vol12mEg8V6iNdmqGn-gURPlVyBwc1FO5XrjaZBU9suJKG7TK5926Ek0&usqp=CAU')
playerimg = pygame.transform.scale(playerimg, (55,55))
playerx = player_start_x
playery = player_start_y
playerx_change = 0


enemyimg = []
enemyx = []
enemyy = []
enemyx_change = []
enemyy_change = []
num_enemies = 7

for i in range(num_enemies):
    image = pygame.image.load('enemy.png')
    image = pygame.transform.scale(image, (55,55))
    enemyimg.append(image)
    enemyx.append(random.randint(0, width-64))
    enemyy.append(random.randint(enemy_start_y_min, enemy_start_y_max))
    enemyx_change.append(enemyxspeed)
    enemyy_change.append(enemyyspeed)

bullet = pygame.image.load("bullet.png")
bullet = pygame.transform.scale(bullet, (15,25))
bulletx = 0
bullety = player_start_y
bulletxchange = 0
bulletychange = bulletyspeed
bullet_state = "ready"

scoreValue = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textx = 10
texty = 10

overfont = pygame.font.Font('freesansbold.ttf', 64)

def show_score(x,y):
    score = font.render("Score: " + str(scoreValue), True, (255,255,255))
    screen.blit(score(x,y))

def gameovertext():
    overtext = overfont.render("Game Over", True, (255,255,255))
    screen.blit(overtext, (200,250))

def player(x,y):
    screen.blit(playerimg, (x,y))

def enemy(x,y,i):
    screen.blit(enemyimg[i], (x,y))

def firebullet(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet, (x+16, y+10))

def collision(enemyx, enemyy, bulletx, bullety):
    distance = math.sqrt((enemyx-bulletx)**2 + (enemyy-bullety)**2)
    return distance<collisiondistance

running = True

while running:
    screen.fill((0,0,0))
    screen.blit((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerx_change = -5
            if event.key == pygame.K_RIGHT:
                playerx_change = 5
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletx = playerx
                firebullet(bulletx, bullety)
        if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
            playerx_change = 0
    playerx += playerx_change
    playerx = max(0, min(playerx, width-64))

    for i in range(num_enemies):
        if enemyy[i]>340:
            for j in range(num_enemies):
                enemyy[j] = 2000
            gameovertext()
            break
        enemyx[i] += enemyx_change[i]
        if enemyx[i] <=0 or enemyx[i] >= width-64:
            enemyx_change[i] *= -1
            enemyy[i] += enemyy_change[i]
        if collision(enemyx[i], enemyy[i], bulletx, bullety):
            bullety = player_start_y
            bullet_state = "ready"
            scoreValue += 1
            enemyx[i] = random.randint(0, width-64)
            enemyy[i] = random.randint(enemy_start_y_min, enemy_start_y_max)
        enemy(enemyx[i], enemyy[i], i)
    if bullety <= 0:
        bullety = player_start_y
        bullet_state = "ready"
    elif bullet_state == "fire":
        firebullet(bulletx, bullety)
        bullety -= bulletychange
    player(playerx, playery)
    show_score(textx, texty)
    clock.tick(60)
    pygame.display.update()