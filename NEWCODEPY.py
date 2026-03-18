import random
com_number = random.randint(1,101)

while True:
    user_number = int(input("Enter Your Number And Let Guess What I Choose--- "))

    if user_number<com_number:
        print("Try Guessing Higher Kiddy")
    elif user_number>com_number:
        print("Try Guessing Lower KIdddo")
    elif user_number==com_number:
        print("AHHHHH, YOU CAUGHT ME YOU WON")
    else:
        print("unfortunately youve selected something WRONG")
        break         
    