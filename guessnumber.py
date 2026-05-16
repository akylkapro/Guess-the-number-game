import random

def number_guessing_game():
    """Plays a game of Number Guessing"""
    print(logo)
    attempts = 0
    random_number = random.randint(1, 100)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if difficulty == 'easy':
        attempts = 10
    elif difficulty == 'hard':
        attempts = 5
    else:
        print("Incorrect input. You get 0 attempts!")
        attempts = 0
    while attempts > 0:
        print(f"You have {attempts} attempts remaining to guess the number.")
        user_guess = int(input("Make a guess: "))
        if user_guess == random_number:
            print("You guessed the number!")
            return
        elif user_guess >= random_number:
            print("Too high.")
        elif user_guess <= random_number:
            print("Too low.")
        else:
            print("Incorrect guess.")
        attempts -= 1
    if attempts == 0:
        print("You ran out of attempts.")
        print(f"The number was {random_number}.")


number_guessing_game()