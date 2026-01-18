# token: Randall-Graida-1234
import random

def get_valid_number(prompt, min_val, max_val):
    """Prompts user for a number within a range and validates input."""
    while True:
        user_input = input(prompt)
        if user_input.isdigit():
            value = int(user_input)
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Please enter a number between {min_val} and {max_val}.")
        else:
            print("Invalid input. Please enter a digit.")

def get_yes_no(prompt):
    """Prompts user for 'y' or 'n' and validates input."""
    while True:
        user_input = input(prompt).lower().strip()
        if user_input in ['y', 'n']:
            return user_input
        print("Invalid input. Please enter 'y' or 'n'.")

def play_round():
    """Runs a single round of the guessing game and returns the attempt count."""
    target = random.randint(1, 50)
    attempts = 0
    max_attempts = 5
    print(f"\nI have picked a number between 1 and 50. You have {max_attempts} tries.")
    
    while attempts < max_attempts:
        guess = get_valid_number(f"Enter your guess ({attempts + 1}/{max_attempts}): ", 1, 50)
        attempts += 1
        
        if guess < target:
            print("Too low!")
        elif guess > target:
            print("Too high!")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            return attempts
            
    print(f"Sorry, you've used all {max_attempts} tries. The number was {target}.")
    return attempts

def main():
    """Main function to control the game loop and track history."""
    print("Welcome to the Multi-Round Number Guessing Game!")
    history = []
    
    while True:
        attempts = play_round()
        history.append(attempts)
        
        play_again = get_yes_no("Do you want to play again? (y/n): ")
        if play_again == 'n':
            break
            
    print("\n--- Game Summary ---")
    print(f"Total rounds played: {len(history)}")
    if history:
        print(f"Attempts per round: {history}")
        print(f"Best round (fewest attempts): {min(history)}")
    print("Thanks for playing!")

if __name__ == "__main__":
    main()

# --- Test Cases ---
# Test Case 1:
# Input:
#   Guess: 25 (Too low)
#   Guess: 40 (Too high)
#   Guess: 30 (Correct)
#   Play again: 'n'
# Expected Output:
#   "Correct! You guessed it in 3 attempts."
#   Total rounds played: 1
#   Best round: 3

# Test Case 2:
# Input:
#   Guess: 10 (Correct immediately)
#   Play again: 'y'
#   Guess: 50 (Too high)
#   Guess: 1 (Too low)
#   Guess: 25 (Correct)
#   Play again: 'n'
# Expected Output:
#   Round 1 attempts: 1
#   Round 2 attempts: 3
#   Total rounds played: 2
#   Best round: 1
