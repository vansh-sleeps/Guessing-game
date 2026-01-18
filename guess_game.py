import random
print("Welcome to the guessing game. \n You'll get three tries to guess a number picked up randomly by the system. \n ")
a=input("Want to play? (y/n) :")
while a=='y':
    p=int(input("Enter the range (1-?):"))
    n=random.randint(1,p)
    for i in range(1,4):
        o=int(input("Enter your guess: "))
        if o==n:
            print("You guessed it correct in",i,"attempts.")
            break
        else:
            print("You guessed it wrong. You have",3-i,"tries left")
            if i==3:
                print("You lost.")

    a=input("Wanna play again?(y/n) ")
    if a=='n':
        break
print("Thank you.")
