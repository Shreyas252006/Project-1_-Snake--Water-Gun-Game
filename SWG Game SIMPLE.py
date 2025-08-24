import random
'''

 1 :  for snake             1 : w X  (-1)           c=1 & y=0   - win
-1 : for water             -1 : g X  ( 0)          c=-1 & y=1   - win
 0 :  for gun               0 : s X  ( 1)           c=0 & y= -1 - win
 
 '''

computer = random.choice[(-1, 0, 1)]
youstr = input("Enter your choice: ")
youDict = {"s": 1, "w" : -1, "g" : 0}
you = youDict[youstr]

print(f"Computer Choice: {computer}")
print(f"Your Choice: {youstr}")

if(computer==you):
    print("Its a draw!")

else: 
    # Comp = Snake (1)
    if(computer==1 and you==0):
        print("You Win!")
    elif(computer==1 and you==-1):
        print("You Lose.")
    
    # Comp = Water (-1)
    if(computer==-1 and you==1):
        print("You Win!")
    elif(computer==-1 and you==0):
        print("You Lose.")
    
    
    # Comp = Gun (0)
    elif(computer==0 and you==-1):
        print("You Win!")
    elif(computer==0 and you==1):
        print("You Lose.")
    
    else:
        print("Something went wrong!")