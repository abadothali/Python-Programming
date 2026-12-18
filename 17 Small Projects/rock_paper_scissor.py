# Project Description:
"""
1) 1) What is this project??
-> It's a rock, paper, scissor game.

2) Games Rules -
- For Rock - 
-> Rock - Rock = Tie (Becuse Both Are Same)
-> Rock - Paper = Paper Win (Paper Cover The Rock)
-> Rock - Scissor = Rock Win (Rock Brek The Scissor)

- For Paper -
-> Paper - Paper = Tie (Becuse Both Are Same)
-> Paper - Rock = Paper Win (Paper Cover The Rock)
-> Paper - Scissor = Scissor Win (Scissor Cut The Paper)

- For Scissor -
-> Scissor - Scissor = Tie (Becuse Both Are Same)
-> Scissor - Rock = Rock Win (Rock Brek The Scissor)
-> Scissor - Paper = Scissor Win (Scissor Cut The Paper)
"""

# Project Workfollow:
"""
1) Inputs -
-> Take inputs from the user: (Rock | Paper | Scissor)
-> Computer choice randomly: (Rock | Paper | Scissor)

2) Outputs -
-> Show Outputs: Who win
"""


# Rock Paper Scissor Games Code:
import random
items = ["Rock", "Paper", "Scissor"]

# User Choice -
print("Rock, Paper, Scissor - Let Start..")
print("Enter Your Move:")
user_choice = input(": ").strip().capitalize()

# Computer Choice -
computer_choice = random.choice(items)

# Print Both Choices -
print("Your Choice:",user_choice)
print("Computer Choice:",computer_choice)

# Rock, Paper, Scissor Games Logic -
if user_choice == computer_choice:
    print("Tie! Same Choice..")

else:
    # Rock And Paper Logic -
    if (user_choice == "Rock" and computer_choice == "Paper"):
        print(f"You lost Becuse {user_choice} coverd by {computer_choice}" )
    elif (user_choice == "Paper" and computer_choice == "Rock"):
        print(f"You won Becuse {user_choice} coverd the {computer_choice}" )

    # Rock And Scissor Logic -
    elif (user_choice == "Rock" and computer_choice == "Scissor"):
        print(f"You won Becuse {user_choice} brek the {computer_choice}" )
    elif (user_choice == "Scissor" and computer_choice == "Rock"):
        print(f"You lost Becuse {user_choice} brek by {computer_choice}" )

    # Paper And Scissor Logic -
    elif (user_choice == "Paper" and computer_choice == "Scissor"):
        print(f"You lost Becuse {user_choice} cut by {computer_choice}" )
    elif (user_choice == "Scissor" and computer_choice == "Paper"):
        print(f"You won Becuse {user_choice} cut the {computer_choice}" )
    
    else: print("Invalid Input! Choose Right Input..")

print("Code Execuition Complete...")

