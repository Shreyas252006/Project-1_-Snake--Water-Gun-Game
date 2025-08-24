# This is KIND OF SELF MADE ENHANCED SNAKE, WATER, GUN GAME WITH COLORS, DEVELOPED BY ME.

import random

# LOGIC
'''
s:1         w:0         g:-1

snake = 1       kills       water = 0
water = 0       kills       gun = -1
gun = -1        kills       snake = 1

'''
# Colors Code
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BOLD = '\033[1m'
RESET = '\033[0m'
BLUE = '\033[34m'
GREY = '\033[90m'

# Computer Selection
computer = random.choice([1,0,-1])

youstr = input("Enter your Choice: ")
youDict = {'s':1 , 'w':0 , 'g':-1}
reverseDict = {1: f"{GREEN}Snake{RESET}", 0:f"{BLUE}Water{RESET}", -1: f"{GREY}Gun{RESET}"}

# Your selection
you = youDict[youstr]

# Computer and Your Choice
print(f"Computer Choose: {reverseDict[computer]} \n You Choose: {reverseDict[you]} \n \n")

# Game
if(computer==you):
    print(f"{YELLOW}{BOLD}It's a Draw ! {RESET}")

else:
    if((computer-you)==2 or (computer-you)==-1):
        print(f"{RED} {BOLD}You Lost against the Computer, LOL {RESET}")
    else:
        print(f"{GREEN}{BOLD}You Won Against the Computer. {RESET}")

# END