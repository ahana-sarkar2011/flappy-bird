import pygame
import random
pygame.init()
clock = pygame.time.Clock()
fps = 60

WIDTH = 800
HEIGHT = 600

font = pygame.font.SysFont("ariel",50)
score = -1
gameover = False
flying = False
pipe_frequency = 1500
last_pipe = pygame.time.get_ticks()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
bg = pygame.image.load("lesson 7-flappy bird/images/bg.png")

ground = pygame.image.load("lesson 7-flappy bird/images/ground.png")

restart = pygame.image.load("lesson 7-flappy bird/images/restart.png")

class Bird(pygame.sprite.Sprite):
    def __init__(self,xpos,ypos):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        for i in range(1,4,1):
            img = pygame.image.load(f"lesson 7-flappy bird/images/bird{i}.png")
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [xpos,ypos]
        self.counter = 0
        self.velocity = 0
        self.click = False
    def update(self):
        global flying, gameover
        self.counter += 1
        if gameover == False:
            if self.counter > 5:
                self.counter = 0   
                self.index += 1
                if self.index > 2:
                    self.index = 0
                self.image = self.images[self.index]
        if flying == True:
            self.velocity += 1
            if gameover == False:
                self.rect.y += self.velocity
                if self.rect.y > 500:
                    self.rect.y = 500
                    flying = False
                    gameover = True
                if pygame.mouse.get_pressed()[0] == 1 and self.click == False:
                    self.velocity = -10
                    self.click = True
                if pygame.mouse.get_pressed()[0] == 0:
                    self.click = False
                self.image = pygame.transform.rotate(self.images[self.index],self.velocity*-2)
class pipe(pygame.sprite.Sprite):
    def __init__(self,x,y,position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("lesson 7-flappy bird/images/pipe.png")
        self.rect = self.image.get_rect()
        if position == 1:
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect.bottomleft = [x,y]
        if position == -1:
            self.rect.topleft = [x,y]
    def update(self):
        self.rect.x -= 10
        if self.rect.right < 0:
            self.kill()

pipe_group = pygame.sprite.Group()
bird_group = pygame.sprite.Group()
bird = Bird(50,300)
bird_group.add(bird)

ground_x = 0
while True:
    clock.tick(fps)
    screen.blit(bg,(0,0))
    screen.blit(ground,(ground_x,500))
    score_text = font.render("Score:"+str(score),True,"black")
    screen.blit(score_text,(40,20))

    if gameover == True:
        restart_rect = restart.get_rect(topleft = (300,300))
        screen.blit(restart,restart_rect)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if restart_rect.collidepoint(pygame.mouse.get_pos()):
                gameover = False
                score = -1
                flying = False
                pipe_group.empty()
                bird.rect.center = [50,300]
                bird.velocity = 0

    if gameover == False:
        ground_x-=3
        if ground_x < -100:
            ground_x = 0
    bird_group.draw(screen) 
    bird_group.update()
    if flying and gameover == False:
        time_now = pygame.time.get_ticks()
        if time_now - last_pipe > pipe_frequency:
            
            rand = random.randint(1,3)
            if rand == 1:
                pipe_gap = 70
                top_pipe = pipe(700,300-pipe_gap,1)
                bottom_pipe = pipe(700,300+pipe_gap,-1)
                pipe_group.add(top_pipe)
                pipe_group.add(bottom_pipe)
                last_pipe = time_now
                score+=1
            if rand == 2:
                pipe_gap = 70
                top_pipe = pipe(700,120-pipe_gap,1)
                bottom_pipe = pipe(700,120+pipe_gap,-1)
                pipe_group.add(top_pipe)
                pipe_group.add(bottom_pipe)
                last_pipe = time_now
                score+=1
            if rand == 3:
                pipe_gap = 70
                top_pipe = pipe(700,400-pipe_gap,1)
                bottom_pipe = pipe(700,400+pipe_gap,-1)
                pipe_group.add(top_pipe)
                pipe_group.add(bottom_pipe)
                last_pipe = time_now
                score+=1
            
    if pygame.sprite.groupcollide(bird_group,pipe_group,False,False):
        bird.rect.y = 500
        gameover = True
    pipe_group.update()
    pipe_group.draw(screen)
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            flying = True
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.display.update()