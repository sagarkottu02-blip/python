secret=25
while True:
    guess=int(input("Guess the number:"))
    if guess==secret:
        print("correct you gussed it.")
        break
    elif guess<secret:
        print("too low try again.")
    else:
        print("too high try again.")
        