import random

CurrentTry=1
TotalTry=3
CorrectAnswer=random.randint(1,9)
# CorrectAnswer = 5

while CurrentTry <= TotalTry:
    UserAnswer = input("Enter your Guessing Number (Between 1 To 9): ").strip()

    if UserAnswer.isdigit():
        UserAnswer = int(UserAnswer)

        if UserAnswer != CorrectAnswer:
            print("Wrong Answer !")
            print("Try Again !")
            print(f"Left {TotalTry - CurrentTry} of {TotalTry}")

        if UserAnswer == CorrectAnswer:
            print("Valid answer Congrats, You Win")
            print(f"Your Answer {UserAnswer} and the Guessing Number {CorrectAnswer}")
            break

    CurrentTry+=1
else:

    print(f"\nYou Lost The Correct Number is {CorrectAnswer}")
