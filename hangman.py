import random

WORDS = ["python", "hangman", "developer", "algorithm", "terminal"]

STAGES = [
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
========""",
    """
  +---+
  |   |
      |
      |
      |
      |
========""",
]

MAX_WRONG = 6


def play():
    word = random.choice(WORDS)
    guessed = set()
    wrong = 0

    print("\n=== HANGMAN ===\n")

    while wrong < MAX_WRONG:
        print(STAGES[MAX_WRONG - wrong])
        display = " ".join(c if c in guessed else "_" for c in word)
        print(f"\nWord: {display}")
        print(f"Wrong guesses: {wrong}/{MAX_WRONG}")
        print(f"Guessed: {', '.join(sorted(guessed)) if guessed else 'None'}")

        if "_" not in display:
            print(f"\nYou win! The word was '{word}'.")
            return

        guess = input("\nGuess a letter: ").strip().lower()

        if not guess or len(guess) != 1 or not guess.isalpha():
            print("Enter a single letter.")
            continue

        if guess in guessed:
            print("Already guessed.")
            continue

        guessed.add(guess)

        if guess not in word:
            wrong += 1
            print(f"Wrong! '{guess}' is not in the word.")
        else:
            print(f"Correct! '{guess}' is in the word.")

    print(STAGES[0])
    print(f"\nGame over! The word was '{word}'.")


if __name__ == "__main__":
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break