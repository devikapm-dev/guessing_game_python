import random

print("--------Number Guessing Game--------")
lower_limit=int(input("Enter the lower limit number :"))
upper_limit=int(input("Enter the upper limit number :"))
isContinue=True

while isContinue==True:
    correct_number=random.randint(lower_limit,upper_limit)
    guess=int(input(f"Guess a number in the range ({lower_limit},{upper_limit}) :"))
    isRight=False
    while isRight==False:
        if(guess<correct_number):
            print("Too low!")
            guess=int(input(f"Guess a number in the range ({lower_limit},{upper_limit}) :"))
        elif(guess>correct_number):
            print("Too high!")
            guess=int(input(f"Guess a number in the range ({lower_limit},{upper_limit}) :"))
        else:
            print("Woah! You guessed it right!!!")
            isRight=True

    continue_game=input("Do you wanna continue the game? (Yes/No) :")
    if(continue_game=="No"):
        isContinue=False