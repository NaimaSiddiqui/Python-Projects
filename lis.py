import random  
data= {'India':'new delhi' , 'USA':'washington dc' , 
'France' :'paris' , 'China':'beijing' ,                  
'Egypt':'cairo' , 
'Belgium':'brussels' , 'Germany':'berlin' , 'Ireland':'dublin' , 'Italy' :'rome', 
'poland': 'warsaw' , 'Russia' :'moscow' , 'Spain':'madrid' , 'UK':'london' 
} 
res = input('\nDo you want to start playing (y/n) : ') 
score = 0 
while res.lower() == 'y' : 
    cont = random.choice(list(data.keys())) 
    print(f'\nGuess the capital of {cont}:') 
    guess= input('Guess : ') 
    x = data[cont] 
    if guess.lower() == x : 
     score +=1 
     print(f'\nGuess was correct , score = {score}') 
    else : 
     print(f'\nYour guess was wrong! , \nCapital of {cont} is {x.capitalize()}') 
     res = input('\nDo you want to play more(y/n) : ') 
print(f'\nThankyou for playing ! \nYour score was {score}') 