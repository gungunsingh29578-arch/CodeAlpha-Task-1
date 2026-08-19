import random

words = ["python", "computer", "programming", "developer", "coding"]

word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

display_word = ["_"] * len(word)

print("Welcome to Hangman!")
print("Guess the word:")
print(" ".join(display_word))

guess = input("Enter a letter: ").lower()

guess = input("Enter a letter: ").lower()

if guess in word:
    print("Correct guess!")
else:
    print("Wrong guess!")
    wrong_guesses += 1

print("Wrong guesses:", wrong_guesses)

while wrong_guesses < max_wrong_guesses and "_" in display_word:

    print("\n" + " ".join(display_word))
    print("Wrong guesses:", wrong_guesses)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    else:
        print("Wrong guess!")
        wrong_guesses += 1

if "_" not in display_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)