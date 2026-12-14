import random

options = ("rock", "paper", "scissors")
running = True

while running:
    computer = random.choice(options)
    player = input("Choose rock, paper, or scissors: ").lower()

    while player not in options:
        print("Invalid choice. Please choose rock, paper, or scissors.")
        player = input("Choose rock, paper, or scissors: ").lower()

    print(f"You chose: {player}")
    print(f"The computer chose: {computer}")

    if player == computer:
        print("It's a tie!")
    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        print("You win!")
    else:
        print("You lose!")

    play_again = input("Play again? (yes/no): ").lower()
    running = play_again == "yes"
