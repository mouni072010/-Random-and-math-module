import random

options =["Rock","Paper","Scissor"]

user_choice =input("Choose Rock,Paper or Scissor: ")
com_choice =random.choice(options)

print("Your choice :",user_choice)
print("Computer's choice :",com_choice)

if user_choice == com_choice:
    print("It's a tie!")

elif user_choice =="Rock" and com_choice == "Scissor":
    print("You won")
    
elif user_choice =="Scissor" and com_choice == "Paper":
    print("You won")
    
elif user_choice =="Paper" and com_choice == "Rock":
    print("You won")
    
else:
    print("You lose")