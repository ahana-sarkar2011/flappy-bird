import pygame
pygame.init()
clock = pygame.time.Clock()
fps = 60

WIDTH = 800
HEIGHT = 600

gameover = False
flying = False
screen = pygame.display.set_mode((WIDTH,HEIGHT))
bg = pygame.image.load("lesson 7-flappy bird/images/bg.png")

ground = pygame.image.load("lesson 7-flappy bird/images/ground.png")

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

pipe_group = pygame.sprite.Group()
bird_group = pygame.sprite.Group()
bird = Bird(50,300)
bird_group.add(bird)

ground_x = 0
while True:
    clock.tick(fps)
    screen.blit(bg,(0,0))
    ground_x-=3
    screen.blit(ground,(ground_x,500))
    if ground_x < -100:
        ground_x = 0
    bird_group.draw(screen) 
    bird_group.update()
    if flying:
        top_pipe = pipe(700,300,1)
        bottom_pipe = pipe(700,300,-1)
        pipe_group.add(top_pipe)
        pipe_group.add(bottom_pipe)
    pipe_group.draw(screen)
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            flying = True
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.display.update()