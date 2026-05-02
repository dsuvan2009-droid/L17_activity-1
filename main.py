import random
playing = True
number = str(random.randint(50,100))

print("I will generate a random number between 50 and 100.")
print("The game will end when you guess the number correctly.")
while playing:
    guess = input("Give me your best guess:")
    if number == guess:
        print("Congratulations! You guessed the number correctly!")
        print("The number was:", guess)
        break
    
    else:
        print("Wrong guess! Try again.")
        playing = False