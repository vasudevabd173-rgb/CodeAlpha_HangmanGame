import random

words = ["python", "software", "code", "computer", "program"]
attempts = 6

selected_word = random.choice(words)

guessed_word = ["_"] * len(selected_word)

print("=============================")
print("     WELCOME TO HANGMAN      ")
print("=============================")

while attempts > 0 and "_" in guessed_word:
    
    print("\nGuess the word:", " ".join(guessed_word))
    print("Incorrect attempts remaining:", attempts)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter!")
        continue

    if guess in selected_word:

        print("Correct guess!")

        for index in range(len(selected_word)):

            if selected_word[index] == guess:
                guessed_word[index] = guess

    else:

        attempts -= 1
        print("Wrong Guess!")

if "_" not in guessed_word:

    print("\n Congragulations! You Guessed the Word", selected_word)
    print("You Win The Game")

else:

    print("\nGame Over")
    print("The correct word was:", selected_word)
    print("Better luck next time!")
