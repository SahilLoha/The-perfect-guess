import random
n=random.randint(1,100)
a=-1
guesses=0
while(a !=n):
    guesses+=1
    a=int(input("Guess the number between 1 and 100: "))
    if a>n:
        print("guess lower please!")
    else:
        print("guess higher please!!")

print(f"You have guessed the number correctly in {guesses} attempt")
print("Thanks for playing game")