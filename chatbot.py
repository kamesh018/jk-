import random

word_list = ["apple", "tiger", "robot", "music", "beach"]

secret_word = random.choice(word_list)

guessed_letters = []
wrong_attempts = 0
max_attempts = 6

print("Welcome to Hangman Game")

while wrong_attempts < max_attempts:

    current_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            current_word += letter
        else:
            current_word += "_"

    print("\nWord:", current_word)

    if current_word == secret_word:
        print("Congratulations! You guessed the word correctly.")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct Guess!")
    else:
        wrong_attempts += 1
        print("Wrong Guess!")
        print("Attempts Left:", max_attempts - wrong_attempts)

if wrong_attempts == max_attempts:
    print("\nGame Over!")
    print("The word was:", secret_word)
