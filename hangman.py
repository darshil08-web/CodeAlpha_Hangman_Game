import random

WORDS = ["python", "coding", "binary", "debug", "logic"]
MAX_INCORRECT_GUESSES = 6

# The index matches the number of incorrect guesses, from zero to six.
HANGMAN_STAGES = (
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
)


def display_welcome():
    """Show the project title and explain the game rules."""
    print("=" * 54)
    print("HANGMAN GAME - CODEALPHA INTERNSHIP PROJECT")
    print("CodeAlpha Python Programming Internship")
    print("=" * 54)
    print("Guess the hidden word, one English letter (a-z) at a time.")
    print("Correct guesses reveal every matching position.")
    print("You can make up to six incorrect guesses.")
    print("Invalid and repeated guesses do not use an attempt.")
    print("Uppercase and lowercase letters are treated the same.")
    print("Progress bar: # = an attempt left; - = an attempt used.")
    print("Press Ctrl+C at any time to exit.")


def choose_word():
    """Return a random word from the five-word list."""
    return random.choice(WORDS)


def display_hangman(incorrect_guesses):
    """Print the drawing for the current number of incorrect guesses."""
    print(HANGMAN_STAGES[incorrect_guesses])


def display_word_progress(word, guessed_letters):
    """Show guessed letters and use underscores for hidden letters."""
    visible_letters = []
    for letter in word:
        if letter in guessed_letters:
            visible_letters.append(letter)
        else:
            visible_letters.append("_")

    print("Word: " + " ".join(visible_letters))


def display_game_state(word, guessed_letters, incorrect_guesses):
    """Display the board, word, remaining attempts, and guess history."""
    remaining_attempts = MAX_INCORRECT_GUESSES - incorrect_guesses
    progress_bar = "#" * remaining_attempts + "-" * incorrect_guesses

    print("\n" + "-" * 54)
    display_hangman(incorrect_guesses)
    display_word_progress(word, guessed_letters)
    print(
        f"Attempts remaining: {remaining_attempts}/"
        f"{MAX_INCORRECT_GUESSES} [{progress_bar}]"
    )

    if guessed_letters:
        print("Previously guessed: " + ", ".join(guessed_letters))
    else:
        print("Previously guessed: None")
    print("-" * 54)


def validate_guess(guess, guessed_letters):
    """Validate a stripped, lowercase guess and explain rejected input."""
    if not guess:
        print("Please enter a letter; the input cannot be empty.")
        return False

    if len(guess) != 1:
        print("Please enter only one letter at a time.")
        return False

    # Limit guesses to the English letters used in the predefined words.
    if guess not in "abcdefghijklmnopqrstuvwxyz":
        print("Please enter an English letter (a-z), not a number or symbol.")
        return False

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. Try a different letter.")
        return False

    return True


def is_word_guessed(word, guessed_letters):
    """Return True only when every letter in the word has been guessed."""
    for letter in word:
        if letter not in guessed_letters:
            return False
    return True


def play_game():
    """Play one round and return True for a win or False for a loss."""
    word = choose_word()
    guessed_letters = []
    incorrect_guesses = 0
    display_game_state(word, guessed_letters, incorrect_guesses)

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        # Normalize input so that 'P', 'p', and ' p ' mean the same guess.
        guess = input("Guess one letter (a-z): ").strip().lower()

        if not validate_guess(guess, guessed_letters):
            display_game_state(word, guessed_letters, incorrect_guesses)
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Correct! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Incorrect. '{guess}' is not in the word.")

        display_game_state(word, guessed_letters, incorrect_guesses)

        if is_word_guessed(word, guessed_letters):
            print(f"You win! You guessed '{word}'.")
            return True

    print(f"You lost! The correct word was '{word}'.")
    return False


def main():
    """Run the game, handle replay choices, and exit cleanly."""
    display_welcome()

    try:
        while True:
            play_game()

            # Keep asking until the player gives a clear replay choice.
            while True:
                play_again = input("\nPlay again? (y/n): ").strip().lower()
                if play_again in ("y", "yes", "n", "no"):
                    break
                print("Please enter y/yes to replay or n/no to exit.")

            if play_again in ("n", "no"):
                break

            print("\nStarting a new game...")

    except (KeyboardInterrupt, EOFError):
        print("\nInput ended. Closing the game.")

    print("\nThanks for playing. Goodbye!")


if __name__ == "__main__":
    main()
