import random
play = True
print("Welcome to guess the number game!")
name  = input("Enter your Name: ")
while play:
    attempts = 0
    print(f"Hello,{name},I am thinking of a number from 1 to 20")
    print("Can you guess it!")
    print("Lets start!")
    comp_guess = random.randint(1,20)
    while True:
        user_guess = int(input("Enter Your Guess: "))
        attempts = attempts+1
        if user_guess == comp_guess:
            print(f"Congratulations,{name},You guessed the number correctly!")
            print(f"The number is {comp_guess}")
            print(f"You Guess it in {attempts} attempts!")
            break
        elif user_guess < comp_guess:
            print("Your guess is too low")
            print("Guess a higher Number")
            
        elif user_guess > comp_guess:
            print("Your Guess is Too High")
            print("Guess a lower Number")
        else:
            print("Plese enter a valid input")
    ch = input("Do You Want To Continue(Yes/no)").lower()
    if ch == "no":
        play = False
    