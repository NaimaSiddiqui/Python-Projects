import pygame
pygame.init()
print(pygame.init())
canvas=pygame.display.set_mode((500,500))
pygame.display.set_caption("My Pygame")
x,y=canvas.get_size()
print(x,y)
color=(255,0,0)
print("Red:",color)

color=(0,255,0)
print("Grenn",color)

color=(0,0,255)
print("Blue",color)

canvas.fill(color)
# canvas.fill("white")
pygame.display.flip()

running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False