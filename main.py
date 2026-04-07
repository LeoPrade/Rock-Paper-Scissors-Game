import random
import time

choices: list[str] = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0 

def main(): 
    rounds = round_choice()
    
    quitted = False
    for i in range(rounds):
        game_result = game()
        if game_result == "quitted":
            quitted = True
            break

    if not quitted:
        try: 
            play_again: str = str(input("Do you want to play again? Type either y (yes) or n (no): ")).lower()
        except ValueError: 
            print("Please provide a valid character.")
        
        if play_again == "y":
            main()
        else:
            print("Thank you for playing. Goodbye")
            return None
    return "played"

def round_choice():
    try:
        play_rounds: int = int(input("How many rounds do you want to play? Choose a number: "))
        return play_rounds
    except ValueError:
        print("Type in a number: ")
        return round_choice()
    
    
def game():
    global computer_choice
    global computer_score, user_score
    computer_choice = random.choice(choices)
    user_select()
    if user_choice == "q":
        print("Thanks for playing.")
        return "quitted"
    choice_animation()
    output = choice_evaluation()
    if output == "Computer won!":
        computer_score = computer_score + 1
    elif output == "User won!":
        user_score = user_score + 1
    print(f"Computer score: {computer_score}")
    print(f"User score: {user_score}")

def user_select():
    while True:  
        global user_choice
        user_choice = input("Type in your choice (Rock, Paper or Scissors) or Q to quit: ").lower()
        
        if user_choice == "q":
            break
        elif user_choice not in choices:
            print("Choose a valid option.")
            continue
        else: 
            break
    
def choice_animation():
    print("Get ready!")
    time.sleep(1)
    print("1")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("3")
    time.sleep(1)
    print(f"User's choice: {user_choice}")
    print(f"Computer's choice: {computer_choice}")

def choice_evaluation():
    if user_choice == "scissors" and computer_choice == "rock":
        return "Computer won!"
    elif user_choice == "rock" and computer_choice == "paper":
        return "Computer won!"
    elif user_choice == "paper" and computer_choice == "scissors":
        return "Computer won!"
    elif user_choice == "scissors" and computer_choice == "paper":
        return "User won!"
    elif user_choice == "rock" and computer_choice == "scissors":
        return "User won!"
    elif user_choice == "paper" and computer_choice == "rock":
        return "User won!"
    elif user_choice == "paper" and computer_choice == "paper":
        return "Tie"
    elif user_choice == "rock" and computer_choice == "rock":
        return "Tie"
    elif user_choice == "scissors" and computer_choice == "scissors":
        return "Tie"



if __name__ == "__main__":
    main()