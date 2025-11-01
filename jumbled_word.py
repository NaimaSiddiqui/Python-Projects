import random 
word_list = ['apple' , 'tree' , 'vehicle' , 'paint' , 'couch' , 'cactus' , 'tomato' , 
'rose' , 'house' , 'aeroplane' , 'cartoons' , 'teacher' , 'python' , 'computer' , 'genius'] 
 
score = 0 
print('Guess the jumbled word ! \n') 
opt = input('Do u want to play (y/n) :') 
#if opt.lower() == 'y' : 
while opt.lower() == 'y' : 
  word = random.choice(word_list) 
  jumble = random.sample(word , len(word)) 
  jumble = ''.join(jumble) 
  print(f'THE JUMBLED WORD IS : {jumble}') 
  guess = input('ENTER YOUR GUESS : ') 
  if guess.lower() == word : 
    print(f'\nYOUR GUESS WAS CORRECT , THE WORD WAS :{word}') 
    score +=1 
    opt = input('\nDo u want to play more (y/n) :') 
  else: 
    print(f'\nYOUR GUESS WAS WRONG, THE WORD WAS {word}') 
    opt = input('\nDo u want to play more (y/n) :') 
  if opt.lower()=='n': 
    break 
 
print() 
print('Thankyou for playing !') 
print(f'YOU WON {score} TIMES') 