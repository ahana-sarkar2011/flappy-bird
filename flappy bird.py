import pygame
pygame.init()
clock = pygame.time.Clock()
fps = 60

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH,HEIGHT))
bg = pygame.image.load("lesson 7-flappy bird/images/bg.png")
screen.blit(bg,(0,0))
ground = pygame.image.load("lesson 7-flappy bird/images/ground.png")

ground_x = 0
while True:
    clock.tick(fps)
    ground_x-=3
    screen.blit(ground,(ground_x,500))
    if ground_x < -100:
        ground_x = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.display.update()