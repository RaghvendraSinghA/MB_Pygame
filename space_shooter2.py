import random

import pygame
from pygame.locals import *

pygame.init()       # for score.




# sounds
shoot_sound = pygame.mixer.Sound("./audio/1786540423962.mp3")
game_over = pygame.mixer.Sound("./audio/game_over.mpeg")



#defining fps

clock = pygame.time.Clock()             #This creates a clock object from Pygame's time module.
fps = 60  


#defining screen size
screen_width = 600
screen_height = 800


screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Space Shooter")         #sets window title_name


#define colours
red = (255,0,0)
green = (0,255,0)


#setting background image and scaling it to fit.
bg = pygame.image.load("./images/space_bg.jpg")
bg =pygame.transform.scale(bg,(screen_width,screen_height))         #scaling background image with background
                                                                                #  size

def draw_bg():
    screen.blit(bg,(0,0))       #copy and shows image in above another,even window is image too.



#crete spaceship using pygame sprite class.

class SpaceShip(pygame.sprite.Sprite): #sprite class provide inbuilt methods

    def __init__(self,x,y,health):
        pygame.sprite.Sprite.__init__(self) #initializing Sprite class for this class objects.Now this
                                            # class objets will have all features of Sprite class.
        self.image = pygame.image.load("./images/spaceShip.png")
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]        #center co-ordinate of rec whenrec is drawn
        self.health_start = health
        self.health_remaining = health
        self.last_shot = pygame.time.get_ticks()


    def update(self):

        speed = 13  #movement speed of spaceship


        #things to do when event happens

        key = pygame.key.get_pressed()
        if key[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= speed
        if key[pygame.K_RIGHT] and self.rect.right < screen_width:
            self.rect.x += speed


        #record current time
        time_now = pygame.time.get_ticks()
        #shooting

        if key[pygame.K_SPACE] and time_now - self.last_shot > 400:
            bullet = Bullets(self.rect.centerx,self.rect.top)
            bullet_group.add(bullet)
            shoot_sound.play()
            self.last_shot = time_now

        #draw healthbar
        pygame.draw.rect(screen, red, (self.rect.x,(self.rect.bottom+10),self.rect.width,15))

        if self.health_remaining > 0:   #green overlaps on red and get shorter on losing health
            pygame.draw.rect(screen, green, (self.rect.x, (self.rect.bottom + 10), int(self.rect.width * (self.health_remaining/self.health_start)), 15))




#crete bullets using pygame sprite class.

class Bullets(pygame.sprite.Sprite): #sprite class provide inbuilt methods

    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("./images/bullet.png")
        self.image = pygame.transform.scale(self.image, (70, 70))
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]

    def update(self):
        self.rect.y -=5

        if self.rect.bottom < 0:
            self.kill()


class Asteroid(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("images/asteroid.png")
        self.image = pygame.transform.scale(self.image, (90, 90))
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]

    def update(self):
        self.rect.y +=5
        if self.rect.top > screen_height:

            self.kill()



#create sprite groups
spaceShip_group = pygame.sprite.Group()
bullet_group = pygame.sprite.Group()
asteroid_group = pygame.sprite.Group()


#create spaceShip
spaceShip = SpaceShip(int(screen_width/2),screen_height - 100,3)     #Initial spaceship position
spaceShip_group.add(spaceShip)


#It creates asetroids.
def asteroid_add(x,y):
    asteroid_group.add(Asteroid(x,y))   #direct created object and added to group.



ast_timer = pygame.time.get_ticks()     #it returns time in milliseconds since game started.

run = True

score = 0
font = pygame.font.Font(None, 40)

while run:

    if spaceShip.health_remaining <= 0:
        run = False

    clock.tick(fps)             #It slows speed of game and screen,frame rate. it says run while loop at 60 frames
                                        # per second

    #draw background
    draw_bg()

    #score
    score_text = font.render(f"SCORE: {score}", True, (255,95,21 ))
    screen.blit(score_text, (10, 10))


    #event handlers

    for event in pygame.event.get():        # we search in all events
        if event.type == QUIT:
            run = False         # This will end the game.

    #update ship position on keypress
    spaceShip.update()

    #update sprit group
    bullet_group.update()

    #update asteroid
    asteroid_group.update()

    #draw sprite group
    spaceShip_group.draw(screen)
    bullet_group.draw(screen)
    asteroid_group.draw(screen)


    # new asteroids adding
    time_now = pygame.time.get_ticks()

    if time_now - ast_timer > 1100:
        fps += 2        #increase game speed.
        # asteroid_add(400,0)
        n = random.randint(1,3)

        for i in range(0,n):
            x = random.randint(0,screen_width-100)
            y = random.randint(0,0)

            asteroid_add(x,y)
        ast_timer = time_now


    #collision of spacehip and asteroid.

    collision_ast = pygame.sprite.groupcollide(asteroid_group,spaceShip_group
                                               ,True,False)

                #groupcollide calls kill internally on each asteroid.

    spaceShip.health_remaining -= len(collision_ast)


    # collision of bullets and aseteroid.

    coll_bull = pygame.sprite.groupcollide(bullet_group, asteroid_group, True, True)

    score = score + (10*len(coll_bull))


    #if any asteroid reached bottom then also reduce heatlt.

    for asteroid in asteroid_group.sprites():
        if asteroid.rect.top > spaceShip.rect.top:
            spaceShip.health_remaining -= 1
            asteroid.kill()



    pygame.display.update()     #this shows updated frame each second on display of device.
                                # it shows game objects to display of device each second.
                                # simillar to renderer.




game_over.play()
pygame.time.wait(2500)  # wait 2 and half seconds.

pygame.quit()                   #removes pygame modules from system not the python program file.





