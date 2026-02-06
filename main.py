import random

computer=random.choice([-1,0,1])
youstr=input("Enter your choice: ")

youdist={"s":-1,
         "w":0,
         "g":1}
revdist={-1:"Snake",
         0: "Water",
         1:"Gun"}

you=youdist[youstr]

print(f"You chose {revdist[you]}\nThe computer chose {revdist[computer]}")

if(computer == you):
    print("It's a draw!")

elif(computer == -1 and you == 0):
    print("You lose!")

elif(computer == 0 and you == 1):
    print("You lose!")

elif(computer == 1 and you == -1):
    print("You lose!")

elif(computer == 0 and you == -1):
    print("You win!")

elif(computer == 1 and you == 0):
    print("You win!")

elif(computer == -1 and you == 1):
    print("You win!")
    