import random

computer = random.choice([-1, 0, 1])
youstr = input("Enter your choice: ")
youDict = {"s" : 1, "w" : -1, "g" : 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

you = youDict[youstr]

print(f"Computer Choice: {reverseDict[computer]}")
print(f"Your Choice: {reverseDict[you]}")

if(computer==you):
    print("Its a draw!")

else:
    if((computer-you)==2 or (computer-you)==-1 ):
        print("You are Defeated")
    else: 
        print("You Won !")

# if-else logic in "logic of if-else.txt" file.
