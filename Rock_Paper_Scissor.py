import random

choices = ('r', 'p', 's')

emojis = {
    'r': '🪨',
    'p': '📃',
    's': '✂️'
}

while True:

    user_choice = input(
        "Choose one 😊 Rock, Paper, Scissor? (r/p/s): "
    ).lower()

    # Invalid input check
    if user_choice not in choices:
        print("Invalid choice!")
        continue

    # Computer random choice
    computer_choice = random.choice(choices)

    # Show choices
    print(f'You chose {emojis[user_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')

    # Game Logic
    if user_choice == computer_choice:
        print("Tie!")

    elif (
        (user_choice == 'r' and computer_choice == 's') or
        (user_choice == 's' and computer_choice == 'p') or
        (user_choice == 'p' and computer_choice == 'r')
    ):
        print("You 😎 win!") 

    else:
        print("You 😒 lose!")

    while True:

        want_continue = input(
            "Continue playing? (y/n): "
        ).lower()

        if want_continue == 'y' or 'y ':
            break

        elif want_continue == 'n' or 'n ':
            print("Thanks for playing!")
            exit()

        else:
            print("Invalid option!")