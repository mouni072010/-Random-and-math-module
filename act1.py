import random
playing =True
number =str(random.randint(10,20))

print(" i will generate a number from 10-20,and you have to guess the number one number at a time")

print("The game ends when you get 1 hero")

while playing:
    guess =input("Give me your guess: ")
    
    if number == guess:
        print("You won")
        print("The number was",number)
        break
    else:
        print("Your guess isn't right.Try again \n")