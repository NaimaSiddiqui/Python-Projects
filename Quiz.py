import random

data={"India":"new delhi","usa":"washington dc","France":"paris","China":"Beijing"}
res=input("\n Do u want to start Playing (y/n): ")
score =0

while res.lower()=="y":
    country=random.choice(list(data.keys()))
    print(f"\nGuess the capital of {country}")
    guess=input("Guess: ")
    ans=data[country]
    if guess.lower()==ans:
        score+=1
        print(f"Guess was correct, Score={score}")
    else:
        print(f"Guess was wrong,\n Capital of {country} is {ans}")
    res=input("\n Do u want to Play more (y/n): ")
print(f"Thank you for playing!\n Your Score is {score}")

