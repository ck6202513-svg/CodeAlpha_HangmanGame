import random

# List of 5 predefined words
words = ["python", "coding", "computer", "program", "developer"]

# Hangman drawings for each mistake
hangman_art = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]


def play_game():
    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong_guesses = 6

    print("\n================================")
    print("         HANGMAN GAME")
    print("================================")
    print("Welcome to Hangman!")
    print("Guess the word one letter at a time.\n")

    while wrong_guesses < max_wrong_guesses:

        # Display the word with guessed letters
        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print(hangman_art[wrong_guesses])
        print("Word:", display_word)
        print("Incorrect guesses left:",
              max_wrong_guesses - wrong_guesses)
        print("Guessed letters:", guessed_letters)

        # Check if the word has been guessed
        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You guessed the word:", word)
            return

        guess = input("\nEnter a letter: ").lower().strip()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!\n")
            continue

        # Check for repeated guesses
        if guess in guessed_letters:
            print("You already guessed that letter!\n")
            continue

        guessed_letters.append(guess)

        # Check the guess
        if guess in word:
            print("Correct guess!\n")
        else:
            wrong_guesses += 1
            print("Wrong guess!\n")

    # Game over
    print(hangman_art[wrong_guesses])
    print("Word:", word)
    print("\nGame Over! You ran out of guesses.")


# Replay option
while True:
    play_game()

    replay = input("\nDo you want to play again? (yes/no): ").lower()

    if replay != "yes":
        print("\nThank you for playing Hangman!")
        print("Goodbye!")
        break