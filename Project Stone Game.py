# Project Name: Stone Game
# Description: Two players (Human vs CPU) take turns removing stones from a pile.
#              Player who removes the last stone wins.
# Author: Learner Nitish Kumar KC
# Date: January 13, 2026
import random  # Importing the random module to allow CPU to pick random numbers

# Step 1: Initialize game variables
stones = 30  # Total number of stones at start
print("Welcome to the Stone Game!")
player_name = input("Enter your name: ")

# Step 2: Player's turn function
def player_turn(stones):
    print("\nYour turn!")
    
    # Loop keeps asking until the player enters a valid number
    while True:
        try:
            remove = int(input(f"{player_name}, how many stones do you want to remove (1-6)? "))
            
            # Check if number is within valid range
            if remove < 1 or remove > 6:
                print("Invalid input. Enter a number between 1 and 6.")
            elif remove > stones:
                # Player cannot remove more stones than are left
                print(f"There are only {stones} stones left. Choose a smaller number.")
            else:
                break  # Input is valid, exit the loop
        except ValueError:
            # This handles the case where the player types something that is not a number
            # Without this, the program would crash if letters or symbols are typed
            print("Invalid input. Enter a number between 1 and 6.")
    
    stones -= remove  # Subtract the number of stones taken by player
    print(f"{player_name} removed {remove} stones. Stones left: {stones}")
    return stones

# Step 3: CPU's turn function
def computer_turn(stones):
    print("\nComputer's turn!")
    
    # CPU strategy:
    # The idea is to leave the player with a multiple of 7 stones
    # If the number of stones left is a multiple of 7, CPU cannot force a win
    # So it picks a random number (1-6)
    if stones % 7 == 0:
        remove = random.randint(1, 6)  # randint(a,b) picks a random integer between a and b
    else:
        remove = stones % 7  # Smart move to leave a multiple of 7 stones
    
    stones -= remove
    print(f"Computer removed {remove} stones. Stones left: {stones}")
    return stones

# Step 4: Main game loop
while stones > 0:
    # Player's turn
    stones = player_turn(stones)
    if stones == 0:
        print(f"\nCongratulations {player_name}, you win!")
        break

    # CPU's turn
    stones = computer_turn(stones)
    if stones == 0:
        print("\nComputer wins! Better luck next time.")
        break

# Step 5: Game over message
print("\nGame Over. Thank you for playing the Stone Game!")
