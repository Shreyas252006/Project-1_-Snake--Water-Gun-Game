import random
import time
import sys

# ANSI escape codes for colors
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
RESET = '\033[0m'
BLUE = '\033[34m'
# Game choices dictionary
youDict = {'s': 1, 'w': 0, 'g': -1}
reverseDict = {1: "🐍 Snake", 0: "🌊 Water", -1: "🔫 Gun"}

# Function to animate the snake biting
def snake_bite_animation():
    snake = "🐍"
    for _ in range(3):  # Snake animation for 3 cycles
        sys.stdout.write(f"\r{snake}   {snake}   {snake}   ")  # Snake biting effect
        sys.stdout.flush()
        time.sleep(0.5)
        sys.stdout.write("\r                ")  # Clear screen for next frame
        sys.stdout.flush()
        time.sleep(0.5)
    print(f"\n{RED}The Snake bites you! You lose!{RESET}")

# Function to animate the water splashing
def water_splash_animation():
    waves = ["~ ~ ~", "~ ~ ~ ~", "~ ~ ~ ~ ~", "~ ~ ~", "~ ~ ~ ~"]
    for i in range(5):  # Water splash effect
        sys.stdout.write(f"\r{waves[i % len(waves)]}")  # Splash waves
        sys.stdout.flush()
        time.sleep(0.3)
    print(f"\n{BLUE}The water washes over you! You lose!{RESET}")

# Function to animate the gun firing
def gun_shoot_animation():
    gun = "🔫"
    for _ in range(3):  # Gun shot animation
        sys.stdout.write(f"\r{gun}  BANG!  {gun}  BANG!")  # Shooting effect
        sys.stdout.flush()
        time.sleep(0.5)
        sys.stdout.write("\r              ")  # Clear screen for next shot
        sys.stdout.flush()
        time.sleep(0.5)
    print(f"\n{RED}The Gun shoots! You lose!{RESET}")

# Function to animate the choices using emojis
def animate_choices():
    choices = ["Snake", "Water", "Gun"]
    for _ in range(5):  # Animation cycles for 5 iterations
        for choice in choices:
            sys.stdout.write(f"\r{choice}")  # Overwrite the line
            sys.stdout.flush()
            time.sleep(0.3)  # Pause for 0.3 seconds
        sys.stdout.write("\r    ")  # Clear the line before the next cycle
        sys.stdout.flush()

# Function to simulate the game
def game():
    # Start animation for player
    print("Choosing your move...")
    animate_choices()

    # Computer randomly chooses
    computer = random.choice([1, 0, -1])

    # Take player input
    youstr = input("\nEnter your Choice (s for Snake, w for Water, g for Gun): ")
    you = youDict[youstr]  # Get the player's choice from dictionary

    print(f"Computer chose: {reverseDict[computer]}")
    print(f"You chose: {reverseDict[you]}\n")

    # Game logic - in "logic of else.txt"
    if computer == you:
        print(f"{YELLOW}It's a Draw!{RESET}")
    elif (computer - you) == 2 or (computer - you) == -1:
        if computer == 1:  # Computer chose Snake
            snake_bite_animation()
        elif computer == 0:  # Computer chose Water
            water_splash_animation()
        elif computer == -1:  # Computer chose Gun
            gun_shoot_animation()
    else:
        print(f"{GREEN}You Won Against the Computer! 😎{RESET}")

# Run the game
game()
