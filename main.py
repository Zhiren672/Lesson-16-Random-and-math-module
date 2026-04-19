import random
playing = True
number = str(random.randint(0,20))

print("I will generate a number from 0 to 203 , and you have to guess the number on digit at the time")
print("The games ends when you press 1")

while playing:
    guess = input("Give me your best guess!")
    if number == guess:
        print("You win the game")
        print("The number was", number)
        break
    else:
        print("You guess isn't quite right, try again!")