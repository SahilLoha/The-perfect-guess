import random
n=random.randint(1,100)
a=-1
guesses=1
while(a !=n):
    
    a=int(input("Guess the number between 1 and 100: "))
    if a>n:
        print("guess lower please!")
    elif (a<n):
        print("guess higher please!!")
    guesses+=1

print(f"You have guessed the number correctly in {guesses} attempt")
print("Thanks for playing game")