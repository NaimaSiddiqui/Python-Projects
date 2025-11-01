import pygame  
w = 500 
h=300 
screen = pygame.display.set_mode((w, h)) 
pygame.display.set_caption("Shoot IT") 
 
clock = pygame.time.Clock() 
 
bg = pygame.image.load('./image/space.jpg') 
bg = pygame.transform.scale(bg , (w, h)) 
 
class Player: 
    def __init__(self): 
        self.player_img = pygame.image.load('./image/car1.png') 
        self.player_img1 = pygame.transform.scale(self.player_img, (50, 50)) 
        self.player_rect = self.player_img1.get_rect(center = (w/2,h/2) ) 
    def handle_keys(self): 
        key = pygame.key.get_pressed() 
        if key[pygame.K_a]: 
           self.player_rect.move_ip(-2, 0) 
        if key[pygame.K_d]: 
           self.player_rect.move_ip(2, 0) 
        if key[pygame.K_w]: 
           self.player_rect.move_ip(0, -2) 
        if key[pygame.K_s]: 
           self.player_rect.move_ip(0, 2) 
        # Keep player on the screen 
        if self.player_rect.left < 0: 
           self.player_rect.left = 0 
        if self.player_rect.right > w: 
           self.player_rect.right =w 
        if self.player_rect.top <= 0: 
           self.player_rect.top = 0 
        if self.player_rect.bottom >= h : 
           self.player_rect.bottom = h 
    def draw(self, surface): 
        surface.blit(self.player_img1 , self.player_rect) 
 
class Bullet(object): 
    def __init__(self, x, y): 
        self.x = x 
        self.y = y  
        self.bullet_img = pygame.image.load('./image/bullet1.png') 
        self.bullet_img1 = pygame.transform.scale(self.bullet_img, (40, 60)) 
        self.mask = pygame.mask.from_surface(self.bullet_img1)  
 
    def draw(self , surface): 
        surface.blit(self.bullet_img1 ,(self.x , self.y)) 
pygame.init() 
player = Player() 
bullets= [] 
running = True 
while running: 
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            running = False 
            break 
        if event.type == pygame.MOUSEBUTTONDOWN: 
           bullets.append(Bullet(player.player_rect.left+5, player.player_rect.top-30)) 
 
    screen.blit(bg, (0,0)) 
    player.draw(screen) 
    for bullet in bullets : 
        bullet.y -=5 
        if bullet.y <0 : 
           bullets.remove(bullet) 
        else:   
           bullet.draw(screen) 
    player.handle_keys() 
    pygame.display.update() 
    clock.tick(40) 
 
pygame.quit() 