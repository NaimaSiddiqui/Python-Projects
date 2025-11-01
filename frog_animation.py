# Assets:https://github.com/clear-code-projects/animation.git

import pygame
pygame.init()
clock=pygame.time.Clock()

screen=pygame.display.set_mode((500,500))
pygame.display.set_caption("Frog Animation")

class Player(pygame.sprite.Sprite):
    def __init__(self,posx,posy):
        super().__init__()
        self.sprites=[]
        self.sprites.append(pygame.image.load("animation/attack_1.png"))
        self.sprites.append(pygame.image.load("animation/attack_2.png"))
        self.sprites.append(pygame.image.load("animation/attack_3.png"))
        self.sprites.append(pygame.image.load("animation/attack_4.png"))
        self.sprites.append(pygame.image.load("animation/attack_5.png"))
        self.sprites.append(pygame.image.load("animation/attack_6.png"))
        self.sprites.append(pygame.image.load("animation/attack_7.png"))
        self.sprites.append(pygame.image.load("animation/attack_8.png"))
        self.sprites.append(pygame.image.load("animation/attack_9.png"))
        self.sprites.append(pygame.image.load("animation/attack_10.png"))
        self.current_sprite=0
        self.image=self.sprites[self.current_sprite]
        
        self.rect=self.image.get_rect()
        self.rect.topleft=[posx,posy]
        self.is_animating=False
    def update(self):
        print(player.current_sprite)
        if self.is_animating:
            self.current_sprite+=0.01
            self.image=self.sprites[int(self.current_sprite)]
            if self.current_sprite >= len(self.sprites)-1:
                self.current_sprite=0
                self.is_animating=False
    def animate(self):
        self.is_animating=True


moving_sprites=pygame.sprite.Group()
player=Player(50,250)
moving_sprites.add(player)

run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            print("down")
            player.animate()
    screen.fill((0,0,0))
    moving_sprites.draw(screen)
    moving_sprites.update()
    
    pygame.display.flip()