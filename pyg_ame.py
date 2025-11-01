import pygame  
import random  
import math  
 
pygame.init() 
 
w = 500 
h= 300 
 
screen = pygame.display.set_mode((600 , 600)) 
pygame.display.set_caption('Dodge It') 
 
clock = pygame.time.Clock() 
 
class Player: 
    def __init__(self): 
        self.rect = pygame.rect.Rect((w/2,h-70) , (25 , 25)) 
    def handle_keys(self): 
        key = pygame.key.get_pressed() 
        if key[pygame.K_LEFT]: 
           self.rect.move_ip(-2, 0) 
        if key[pygame.K_RIGHT]: 
           self.rect.move_ip(2, 0) 
        # Keep player on the screen 
        if self.rect.left < 0: 
           self.rect.left = 0 
        if self.rect.right > w: 
           self.rect.right =w 
    def draw(self, surface): 
        pygame.draw.rect(surface, (0, 0, 255), self.rect) 
 
class Obstacle(object): 
    def __init__(self , x, y , radius , color): 
        self.x = x 
        self.y = y  
        self.radius = radius  
        self.color = color 
    def draw(self , surface): 
        pygame.draw.circle(surface , self.color , (self.x , self.y ) , self.radius) 

 
def display_score_lives(): 
      global w , h  , start_time  , lives 
      curr_time = pygame.time.get_ticks() - start_time 
      time = int(curr_time/100)  
      actual_score_surface = test_font.render(f'Score : {time}' , False , 'Black') 
      actual_score_rect = actual_score_surface.get_rect(midtop = (w-80 , h - 60 )) 
      lives_surface = test_font.render(f'Lives:{lives}' , False , 'Black') 
      lives_rect = lives_surface.get_rect(midtop = (60 , h-60)) 
      screen.blit(actual_score_surface , actual_score_rect ) 
      screen.blit(lives_surface , lives_rect) 
      return time 
  
player = Player() 
obstacles = [] 
lives = 10  
score = 0  
start_time = 0  
test_font = pygame.font.Font(None , 30) 
gameover_text = test_font.render('GAME OVER' , False,'Red') 
gameover_rect =gameover_text.get_rect( center = (w/2 , h/2)) 
run = True 
game_active = True 
 
while run : 
    print(len(obstacles))
    for event in pygame.event.get(): 
       if event.type == pygame.QUIT : 
          run = False  
    if game_active :  
       if len(obstacles) < 5  : 
          for i in range(10): 
              obstacles.append(Obstacle(random.randint(10 , w-10) , random.randint(-300 , 0 ) , 10 , 'Lime'  ))     
       screen.fill('White') 
       player.draw(screen) 
       player.handle_keys() 
       for obstacle in obstacles :  
          obstacle.y += random.randint(0 , 3) 
          obstacle.draw(screen) 
          if obstacle.y > h :  
             obstacles.remove(obstacle) 
          if math.sqrt((player.rect.centery-obstacle.y)**2+(player.rect.centerx-obstacle.x)**2) < 20 : 
             obstacles.remove(obstacle) 
          lives -= 1  
       if lives == 0 : 
          x = display_score_lives() 
          score_disp = test_font.render(f'Your Score : {x}' , False , 'Black' ) 
          score_disp_rect = score_disp.get_rect( center= (w/2 , h/2+50)) 
          screen.blit(score_disp , score_disp_rect) 
          screen.blit(gameover_text , gameover_rect) 
          game_active = False 
       else :    
          display_score_lives() 
       
    pygame.display.update() 
    clock.tick(60) 
   
pygame.quit() 