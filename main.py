import random

def get_winner(user_choice, ai_choice):
    user = user_choice.lower()
    ai = ai_choice.lower()

    if user == ai:
        print(f"It's a tie! You both picked {user_choice}.")
    elif (user == "rock" and ai == "scissors") or \
         (user == "paper" and ai == "rock") or \
         (user == "scissors" and ai == "paper"):
        print("You Win!!")
    else:
        print(f"You lose. You picked {user_choice}, and your opponent picked {ai_choice}.")



choices = ["rock", "paper", "scissors"]

while True:
    print("\nRock Paper Scissors Game")
    user_choice = input("Choose Rock, Paper, or Scissors (or 'q' to quit): ").lower()

    if user_choice == "q":
        print("Thanks for playing!")
        break

    # Check if the input is valid before running the game logic
    if user_choice not in choices:
        print("You must choose between (Rock, Paper, Scissors)")
        continue

    ai_choice = random.choice(choices)
    get_winner(user_choice, ai_choice)
