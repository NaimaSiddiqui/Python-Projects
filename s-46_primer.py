import pygame 
pygame.init() 
import random 
from pygame.locals import *



start_time = 0 
test_font = pygame.font.Font(None , 25) 

w, h = 500 , 400 
screen = pygame.display.set_mode((w,h)) 
pygame.display.set_caption('Road rage') 
clock = pygame.time.Clock() 
 
def display_score(): 
    curr_time = pygame.time.get_ticks() - start_time 
    time = int(curr_time/100)  
    actual_score_surface = test_font.render(f'Score : {time}' , False , 'White') 
    actual_score_rect = actual_score_surface.get_rect(midtop= (w-80,20)) 
    screen.blit(actual_score_surface , actual_score_rect ) 
    return time 

def collisions(): 
        if pygame.sprite.spritecollide(player.sprite , obstacle , False ): 
           obstacle.empty() 
           return False  
        else : 
           return True 
 
 
class Car(pygame.sprite.Sprite): 
    def __init__(self): 
        super().__init__() 
        self.vel = 3 
        self.image= pygame.transform.scale(pygame.image.load('image/car1.png'),(35 ,65 ) )   
        self.rect= self.image.get_rect(midbottom =(w/2 , h-80) ) 
    def handlekeys(self): 
        key = pygame.key.get_pressed() 
        if key[pygame.K_UP] and self.rect.top >0: 
           self.rect.centery -= self.vel 
        if key[pygame.K_DOWN] and self.rect.bottom < h: 
           self.rect.centery += self.vel 
        if key[pygame.K_RIGHT] and self.rect.right < 420: 
           self.rect.centerx += self.vel 
        if key[pygame.K_LEFT] and self.rect.left >80: 
           self.rect.centerx -= self.vel 
 
class Obstacle(pygame.sprite.Sprite): 
    def __init__(self): 
        super().__init__() 
        self.image = pygame.transform.rotozoom((pygame.image.load('image/car2.png')).convert_alpha() , 270 , 0.25 ) 
        self.vel = random.randint(3 , 5) 
        self.rect = self.image.get_rect(midbottom = (random.randint(90 , 415 ) , random.randint(-200 , -50))) 
    def update(self): 
        if self.rect.centery > h+50 :  
           self.kill() 
        else :  
           self.rect.centery +=self.vel 
    def remove_from_screen(self):  
        self.kill() 



 
#background , road 
bg = pygame.image.load('image/bg.jpg') 
road = pygame.transform.rotozoom(pygame.image.load('image/road.png') , 90 , 2) 
road_rect = road.get_rect(midtop=(w/2 , 0 )) 
#player 
player = pygame.sprite.GroupSingle() 
player.add(Car()) 
 
obstacle = pygame.sprite.Group() 
obstacle_timer = pygame.USEREVENT +1 
pygame.time.set_timer(obstacle_timer , 4000) 
 
instruction_text = test_font.render('Hit <SPACE> to Play' , False , 'Black') 
instruction_rect = instruction_text.get_rect(center = (w/2, 250)) 
gameover_text = test_font.render('GAME OVER' , False,'Red') 
gameover_rect =gameover_text.get_rect( center = (w/2 , 50)) 
 
run = True  
game_active = False 
score = 0 
while run : 
    for event in pygame.event.get(): 
       if event.type == pygame.QUIT : 
          run = False  
       if event.type == obstacle_timer and game_active : 
          obstacle.add(Obstacle()) 
       if game_active== False: 
          if event.type == pygame.KEYDOWN : 
             if event.key == pygame.K_SPACE : 
                game_active = True 
                start_time = pygame.time.get_ticks()  
       if game_active: 
          screen.blit(bg , (0 , 0)) 
          screen.blit(road , road_rect ) 
          player.draw(screen) 
          player.sprite.handlekeys() 
          obstacle.draw(screen) 
          obstacle.update() 
          score = display_score() 
          display_score() 
          game_active = collisions() 
       else :  
          screen.fill('Grey') 
          player.sprite.rect.bottom = 250 
     
          if score== 0 : 
             screen.blit(instruction_text , instruction_rect) 
          else: 
             score_disp = test_font.render(f'Your Score:{score} ! '+' Hit <SPACE> to play again', False,'Black') 
             score_disp_rect = score_disp.get_rect( center= (w/2 , 250)) 
             screen.blit(score_disp , score_disp_rect) 
             screen.blit(gameover_text , gameover_rect) 
       
    pygame.display.update() 
    clock.tick(60) 
pygame.quit()
 
 