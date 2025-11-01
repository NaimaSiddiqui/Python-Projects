import pygame 
import random 
from pygame import mixer 
 
w, h = 600 , 400  
 
start_time = 0 
def display_score(): 
    curr_time = pygame.time.get_ticks() - start_time 
    time = int(curr_time/100)  
    actual_score_surface = test_font.render(f'Score : {time}' , False , 'Black') 
    actual_score_rect = actual_score_surface.get_rect(midtop = (w/2,20)) 
    screen.blit(actual_score_surface , actual_score_rect ) 
    return time 
 
#player class 
class Player(pygame.sprite.Sprite): 
 
    def __init__(self): 
        super().__init__() 
        player_w1 = pygame.image.load('image/walking_1.png').convert_alpha() 
        player_w2 = pygame.image.load('image/walking_2.png').convert_alpha() 
        self.player_walk = [player_w1 , player_w2] 
        self.player_index = 0  
        self.player_jump = pygame.image.load('image/jump.png').convert_alpha() 
        self.image = self.player_walk[self.player_index] 
        self.rect = self.image.get_rect(midbottom = (w/6,250)) 
        self.gravity = 0  
        self.jump = mixer.Sound('image/jump.mp3') 
        self.jump.set_volume(0.5) 
    def player_input(self): 
        keys = pygame.key.get_pressed() 
        if keys[pygame.K_SPACE] and self.rect.bottom == 250 : 
           self.gravity = -18 
           self.jump.play() 
    def apply_gravity(self): 
        self.gravity +=1  
        self.rect.y += self.gravity  
        if self.rect.bottom > 250 : 
           self.rect.bottom = 250 
    def player_animation(self): 
        if self.rect.bottom <250 : 
           self.image = self.player_jump 
        else :  
           self.jump.stop() 
           self.player_index+=0.6 
           if self.player_index >= len(self.player_walk): 
              self.player_index = 0  
              self.image = self.player_walk[int(self.player_index)] 
    def update(self): 
        self.player_input() 
        self.apply_gravity() 
        self.player_animation() 
 
class Obstacle(pygame.sprite.Sprite): 
    def __init__(self , type): 
        super().__init__() 
        self.type = type 
        if self.type == 'fly': 
           fly1= pygame.transform.rotozoom( pygame.image.load('image/fly1.png').convert_alpha(), 0, 0.4 ) 
           fly2 = pygame.transform.rotozoom( pygame.image.load('image/fly2.png').convert_alpha(), 0, 0.4 ) 
           self.obstacle = [fly1 , fly2] 
           y = 130 
        else:  
           snail1= pygame.transform.rotozoom(pygame.image.load('image/car1.png').convert_alpha(), 0, 0.6 ) 
           snail2 = pygame.transform.rotozoom(pygame.image.load('image/car2.png').convert_alpha(), 0, 0.6 
) 
           self.obstacle = [snail1 , snail2] 
           y = 250 
        self.index = 0  
        self.image = self.obstacle[self.index] 
        self.rect = self.image.get_rect(midbottom =(random.randint(700, 800), y)) 
    def animation(self): 
        self.index+=0.6 
        if self.index >= len(self.obstacle): 
           self.index = 0  
           self.image = self.obstacle[int(self.index)] 
    def update(self): 
        self.animation() 
        self.rect.x -= 8 
        self.remove() 
    def remove(self): 
        if self.rect.x <=-50 :  
           self.kill() 
     
    def collisions(): 
        if pygame.sprite.spritecollide(player.sprite, obstacle, False ): 
           obstacle.empty() 
           return False 
        else: 
           return True 
pygame.init() 
#setup window 
screen = pygame.display.set_mode((w, h)) 
pygame.display.set_caption('Runner Game') 
clock = pygame.time.Clock() 
 
#adding ground / background 
ground = pygame.image.load('./image/ground.jpg') 
sky = pygame.image.load('./image/Sky.png') 
player = pygame.sprite.GroupSingle() 
player.add(Player()) 
 
#Obstacle 
obstacle = pygame.sprite.Group() 
#timer 
obstacle_timer = pygame.USEREVENT +1 
pygame.time.set_timer(obstacle_timer , 1100) 
 
#font 
test_font = pygame.font.Font(None , 25) 
gameover_text = test_font.render('GAME OVER' , False,'Red')  
gameover_rect =gameover_text.get_rect( center = (w/2 , 50)) 
text_surface = test_font.render('Unsuper Mario' , False, 'Red') 
text_rect = text_surface.get_rect(center= (400,20)) 
score_text = test_font.render('score' , False,'Black') 
instruction_text = test_font.render('Hit <SPACE> to Play' , False , 'Black') 
instruction_rect = instruction_text.get_rect(center = (w/2, 250)) 
player_jump = pygame.image.load('image/jump.png').convert_alpha() 
player_jump1 = pygame.transform.rotozoom( player_jump , 180 , 1.5) 
playerjump1_rect = player_jump1.get_rect( center = (w/2 ,150)) 
playerjump_rect = player_jump.get_rect( center = (w/2 ,150)) 
 
#music 
mixer.init() 
mixer.music.load("image/bgm.mp3") 
mixer.music.set_volume(0.5) 
mixer.music.play(-1) 
gameovermusic = mixer.Sound('image/move.mp3') 
gameovermusic.set_volume(0.3) 
 
score = 0  
#game loop: 
run = True 
game_active = False 
while run: 
   for event in pygame.event.get(): 
      if event.type == pygame.QUIT: 
         run = False  
      if event.type == obstacle_timer and game_active : 
         obstacle.add(Obstacle(random.choice(['fly' , 'snail' , 'snail', 'snail']))) 
      if game_active== False: 
         if event.type == pygame.KEYDOWN : 
            if event.key == pygame.K_SPACE : 
               game_active = True 
               start_time = pygame.time.get_ticks() 
      if game_active : 
        gameovermusic.stop() 
        screen.blit(sky , (0 , 0)) 
        screen.blit(ground , (0 , 250)) 
        score = display_score() 
#playersprite 
        player.draw(screen) 
        player.update()  
        #obstacle sprite 
        obstacle.draw(screen) 
        obstacle.update()  
        display_score() 
        game_active =Obstacle.collisions() 
      else:  
        screen.fill('Grey') 
        player.sprite.rect.bottom = 250 
        player.sprite.gravity = 0   
      if score== 0 : 
         screen.blit(instruction_text , instruction_rect) 
         screen.blit(player_jump , playerjump_rect)  
      else: 
         mixer.music.stop() 
         gameovermusic.play() 
         score_disp = test_font.render(f'Your Score : {score} ! '+' Hit <SPACE> to play again' , False , 
'Black' ) 
         score_disp_rect = score_disp.get_rect( center= (w/2 , 250)) 
         screen.blit(score_disp , score_disp_rect) 
         screen.blit(gameover_text , gameover_rect) 
         screen.blit(player_jump1 , playerjump1_rect) 
   pygame.display.update() 
   clock.tick(60) 
pygame.quit() 
mixer.quit()            