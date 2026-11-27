import pygame
import math
import random

player_position_x=370
player_position_y=380
screen_width=500
screen_height=500
enmy_start_min_y=50
enmy_start_max_y=150
enmy_spd_x=4
enmy_spd_y=50
bullet_spd_y=40
collide_distance=27

pygame.init()

screen=pygame.display.set_mode((screen_height,screen_width))

background_img=pygame.image.load('')

pygame.display.set_caption('Space Invader')

icon=pygame.image.load('')
pygame.display.set_icon(icon)

player_img=pygame.image.load('')

player_x=player_position_x
player_y=player_position_y

playerx_chng=0

enmy_img=[]
enmy_x=[]
enmy_y=[]
enmyx_chng=[]
enmy_y_chng=[]
num_enmy=6

for i in range(num_enmy):
    enmy_img.append(pygame.image.load(''))
    enmy_x.append(random.randint(0,screen_width-64))
    enmy_y.append(random.randint(enmy_start_min_y,enmy_start_max_y))
    enmy_x.append(enmy_spd_x)
    enmy_y.append(enmy_spd_y)


bllt_img=pygame.image.load('')

bllt_x=0
bllt_start_y=player_position_y

bllt_x_chng=0
bllt_y_chng=bullet_spd_y
bllt_state='ready'

scr=0

fnt=pygame.font.Font('freesansbold.ttf',64)

txt_x=10
txt_y=10

def show_score(x,y):
    score=fnt.render('Score :', +str(score),True,255,255,255)
    screen.blit(score,(x,y))

def game_over():
    over_txt=fnt.render('Game Over',True,(255,255,255))
    screen.blit(over_txt,(250,200))

def playerimg(x,y):
    screen.blit(player_img,(x,y))

def show_enemy(x,y,i):
    screen.blit(enmy_img[i],(x,y))

def fire_bullet(x,y):
    global bllt_state

    bllt_state='fire'
    screen.blit(bllt_img,(x+10,y+16))

def collision(enemyx,enemyY,blltx,bllty):

    distance=math.sqrt((enemyx,blltx)**2 +(enemyY,bllty)**2)
    return distance < collide_distance

run=True

while run:

    screen.fill((0,0,0))
    screen.blit(background_img)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False


        if event.type==pygame.KEYDOWN:
            if event.left==pygame.K_LEFT:
                player_position_x-=5
            if event.right==pygame.K_RIGHT:
                player_position_x+=5
            if event.type==pygame.K_SPACE and bllt_state=='fire':
                blltx=player_position_x

                bllt_img(bllt_x,bllt_start_y)

        if event.type==pygame.KEYUP and event.type in [pygame.K_LEFT,pygame.K_RIGHT]:
            playerx_chng=0


            player_position_x+=playerx_chng

            player_position_x=max(0,min(screen_height-64)) 

            for i in range(num_enmy):
                if enmy_y[i]> 340:
                    for j in range(num_enmy):
                        enmy_y[j] >2000
                        game_over()

                        break


                enmy_x[i]+=enmyx_chng[i]

                if enmy_x[i] <0 or enmy_x[i] >= screen_width-64:
                    enmyx_chng[i] *=-1
                    enmy_x[i]+=enmyx_chng[i]

                if collision(enmy_x[i],enmy_y[i],bllt_x,bllt_start_y):
                    bllt_start_y=player_position_y
                    bllt_state='ready'

                    score+=1
                    enmy_x[i]=random.randint(0, screen_width-64)
                    enmy_y[i]=random.randint(enmy_start_min_y,enmy_start_max_y)

                    enmy=enmy(enmy_y[i],enmy_x[i],i)

                if bllt_start_y<=0:
                    bllt_start_y=player_position_y
                    bllt_state='ready'
                elif bllt_state=='fire':
                    fire_bullet(bllt_start_y,bllt_x)
                    bllt_start_y-=bllt_y_chng


                    playerimg(player_position_y,player_position_x)
                    show_score(txt_x,txt_y)

                    pygame.display.update()