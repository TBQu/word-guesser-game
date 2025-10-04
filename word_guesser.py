import random
name = input("Enter your name: ")
print("Welcome", name, "to the Number Guessing Game!")
words = ['rainbow', 'computer', 'science', 'programming', 'python', 'mathematics', 'player', 'condition','reverse', 'water', 'board', 'geeks']
word = random.choice(words)
print("Guess the characters")
guesses = ''
turns = 12
while turns > 0:
    failed =  0
    for charecter in word:
            if charecter in guesses:
                print(charecter, end=" ")
            else:
                print("_")
                failed += 1
    if failed == 0:
        print("You Win!")
        print("The word is:", word)
        break
    guess = input("guess a character:")
    guesses += guess
    if guess not in word:
     turns -= 1
     print ("wrong")
     print ("you have", turns, "more guesses")

    if turns == 0:
     print("You Lose!")
