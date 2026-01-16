# # Guess the number
import random
target = random.randint(1,100)

while True:
    userchoice = input("Guess the target or Quit : ")
    if(userchoice == "Quit"):
        break

    userchoice =int(userchoice)
    if(userchoice == target):
        print("Success : Correct Guess ! ")
        break

    elif(userchoice < target):
        print("your number was too small. Take a bigger guess....")
    else:
        print("your number was too big. Take a small guess.....")


print("------GAME OVER-----")

