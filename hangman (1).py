# ============================================================
# Project    : Hangman Game
# Author     : CodeAlpha Internship
# Task       : Task 1 - Hangman Game
# Description: A command-line Hangman game where the player
#              guesses letters to reveal a hidden word within
#              6 attempts.
# ============================================================

import random   # Used to randomly select a word from the list


# ─────────────────────────────────────────────
# SECTION 1: Hangman ASCII Art
# Displays a visual of the hangman at each
# stage based on the number of wrong guesses.
# ─────────────────────────────────────────────

HANGMAN_STAGES = [
    # Stage 0 – No wrong guesses yet
    """
       -----
       |   |
           |
           |
           |
           |
    =========""",

    # Stage 1 – Head appears
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========""",

    # Stage 2 – Body appears
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========""",

    # Stage 3 – Left arm appears
    r"""
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========""",

    # Stage 4 – Both arms appear
    r"""
       -----
       |   |
       O   |
      /|\  |
           |
           |
    =========""",

    # Stage 5 – Left leg appears
    r"""
       -----
       |   |
       O   |
      /|\  |
      /    |
           |
    =========""",

    # Stage 6 – Both legs appear (Game Over)
    r"""
       -----
       |   |
       O   |
      /|\  |
      / \  |
           |
    =========""",
]


# ─────────────────────────────────────────────
# SECTION 2: Word Bank
# A predefined list of 5 words the game will
# randomly pick from each round.
# ─────────────────────────────────────────────

WORD_LIST = ["python", "hangman", "developer", "keyboard", "monitor"]


# ─────────────────────────────────────────────
# SECTION 3: Select a Random Word
# Picks one word at random from WORD_LIST.
# ─────────────────────────────────────────────

def choose_word():
    """Randomly selects and returns a word from the word list."""
    return random.choice(WORD_LIST)


# ─────────────────────────────────────────────
# SECTION 4: Display Word State
# Shows the word with guessed letters revealed
# and unguessed letters replaced by underscores.
# e.g., word = "python", guessed = {'p','y'}
#       result → "p y _ _ o n" wait, only p and y revealed
#       result → "p y _ _ _ _"
# ─────────────────────────────────────────────

def display_word(word, guessed_letters):
    """
    Returns the current state of the word as a string.
    Guessed letters are shown; others are shown as '_'.
    """
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in word
    )


# ─────────────────────────────────────────────
# SECTION 5: Check Win Condition
# The player wins when every letter in the word
# has been guessed.
# ─────────────────────────────────────────────

def has_won(word, guessed_letters):
    """Returns True if all letters of the word have been guessed."""
    return all(letter in guessed_letters for letter in word)


# ─────────────────────────────────────────────
# SECTION 6: Get a Valid Letter Input
# Ensures the player enters exactly one
# alphabetic character that hasn't been
# guessed already.
# ─────────────────────────────────────────────

def get_valid_guess(guessed_letters):
    """
    Prompts the user until a valid, new single letter is entered.
    Returns the validated lowercase letter.
    """
    while True:
        guess = input("\nGuess a letter: ").strip().lower()

        if len(guess) != 1:
            print("  ⚠  Please enter exactly one letter.")
        elif not guess.isalpha():
            print("  ⚠  Only alphabetic characters are allowed.")
        elif guess in guessed_letters:
            print(f"  ⚠  You already guessed '{guess}'. Try a different letter.")
        else:
            return guess   # Valid, unused letter — return it


# ─────────────────────────────────────────────
# SECTION 7: Main Game Loop
# Controls the full flow of one Hangman round:
#   - Pick a word
#   - Accept guesses
#   - Track wrong guesses
#   - Declare win or loss
# ─────────────────────────────────────────────

def play_hangman():
    """Runs a single complete round of Hangman."""

    # --- Setup ---
    word           = choose_word()          # Secret word for this round
    guessed_letters = set()                  # All letters guessed so far
    wrong_guesses  = 0                       # Counter for incorrect guesses
    max_wrong      = 6                       # Maximum allowed wrong guesses

    print("\n" + "=" * 45)
    print("       Welcome to HANGMAN!")
    print("=" * 45)
    print(f"  The word has {len(word)} letters. Good luck!\n")

    # --- Game Loop ---
    while wrong_guesses < max_wrong:

        # Show hangman drawing for current stage
        print(HANGMAN_STAGES[wrong_guesses])

        # Show blanks / revealed letters
        print(f"\n  Word : {display_word(word, guessed_letters)}")

        # Show letters guessed so far
        sorted_guessed = sorted(guessed_letters)
        print(f"  Guessed : {', '.join(sorted_guessed) if sorted_guessed else 'None'}")

        # Show remaining attempts
        remaining = max_wrong - wrong_guesses
        print(f"  Wrong guesses left : {remaining}")

        # Get player's guess
        guess = get_valid_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            # Correct guess
            print(f"\n  ✔  Good guess! '{guess}' is in the word.")

            # Check if the player has won
            if has_won(word, guessed_letters):
                print(HANGMAN_STAGES[wrong_guesses])
                print(f"\n  Word : {display_word(word, guessed_letters)}")
                print("\n" + "=" * 45)
                print("  🎉  Congratulations! You won!")
                print(f"  The word was: {word.upper()}")
                print("=" * 45)
                return   # Exit the function — game over (win)
        else:
            # Incorrect guess
            wrong_guesses += 1
            print(f"\n  ✘  '{guess}' is NOT in the word. -{1} life.")

    # --- Loss condition (loop exhausted) ---
    print(HANGMAN_STAGES[max_wrong])
    print("\n" + "=" * 45)
    print("  💀  Game Over! You ran out of guesses.")
    print(f"  The word was: {word.upper()}")
    print("=" * 45)


# ─────────────────────────────────────────────
# SECTION 8: Play Again Loop
# Asks the player if they want another round
# after each game ends.
# ─────────────────────────────────────────────

def main():
    """Entry point — manages multiple rounds of Hangman."""
    while True:
        play_hangman()

        # Ask to play again
        again = input("\n  Play again? (yes / no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\n  Thanks for playing Hangman! Goodbye. 👋\n")
            break   # Exit the main loop


# ─────────────────────────────────────────────
# SECTION 9: Program Entry Point
# Standard Python idiom — only runs main()
# when the script is executed directly.
# ─────────────────────────────────────────────

if __name__ == "__main__":
    main()
