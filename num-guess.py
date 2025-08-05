import random
import sys

def get_int(prompt):    #This function is used to take integral inputs
    while True:
        val = input(prompt)
        if val.isdigit():
            return int(val)
        print("Invalid input. Enter an integer.")

def rules():        #This function states the simple rules of the game
    return ("1. Guess a number between 1 and 100.\n"
            "2. +5 points for correct guess.\n"
            "3. -2 points for wrong guess.\n"
            "4. Score resets when you quit.")

def game():         #This is the main game function
    correct = incorrect = total = 0     #Resets Score
    while True:
        num = random.randint(1, 100)        #Generates Random Number
        print("A random number is generated in the range 1 to 100.")
        
        guess = get_int("Your guess: ")
        total += 1
        
        if guess == num:
            print("Correct!")
            correct += 1        #Increases score on correct guess
        else:
            incorrect += 1      #decreases score on incorrect guess
            diff = abs(num - guess)
            if diff < 10:
                print("Very close!")
            elif diff < 30:
                print("Close!")
            else:
                print("Far off!")
        
        print(f"Score: {(correct*5)-(incorrect*2)}")
        
        choice = input("Play again? (y/n): ").lower()
        if choice != 'y':
            break

def menu():             #This function serves as the main menu of the program
    while True:
        print("\nWelcome to the Number Guessing Game")
        print("1. Start Game\n2. Rules\n3. Quit")
        #Getting input from user
        cmd = get_int("Choose: ")
        
        if cmd == 1:
            game()
        elif cmd == 2:
            print(rules())
        elif cmd == 3:
            print("Thanks for playing!")
            sys.exit()
        else:
            print("Invalid choice.")

menu()
