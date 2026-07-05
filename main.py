import random
n = random.randint(1, 100)

a = -1
guesses = 0
while(a != n):
    
    a = int(input("Guessed the number: "))

    if(a > n):
        print("Lower the Guess!")
        guesses += 1
    elif(a < n):
        print("Higher the Guess!")
        guesses += 1

    else:
        print(f"You guessed correct number {n} in {guesses} attempt!")