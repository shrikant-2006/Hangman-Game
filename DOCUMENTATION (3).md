# ============================================================
# HANGMAN GAME — COMPLETE INTERNSHIP DOCUMENTATION
# CodeAlpha Python Programming Internship | Task 1
# ============================================================


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SECTION A: LINE-BY-LINE CODE EXPLANATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

import random
→ Imports Python's built-in random module to randomly pick
  a word from the list.

HANGMAN_STAGES = [...]
→ A list of 7 multiline strings. Each string is one ASCII
  art frame of the hangman. Index 0 = empty gallows,
  Index 6 = full body (game over).

WORD_LIST = ["python", "hangman", "developer", "keyboard", "monitor"]
→ The predefined pool of 5 secret words the game uses.

def choose_word():
→ Returns a randomly selected word from WORD_LIST using
  random.choice(), which picks uniformly at random.

def display_word(word, guessed_letters):
→ Uses a generator expression inside join() to build a
  space-separated string: letters in guessed_letters are
  shown as-is; all others become "_".

def has_won(word, guessed_letters):
→ Uses all() with a generator — returns True only if every
  character in 'word' exists in guessed_letters.

def get_valid_guess(guessed_letters):
→ An infinite while loop that keeps prompting until the
  input passes three checks:
    1. len == 1 (single character)
    2. isalpha() (a letter, not a digit or symbol)
    3. not already in guessed_letters (new guess)
  Once valid, it returns the lowercase letter.

def play_hangman():
→ The core game function:
  - Initializes word, guessed set, wrong counter.
  - Loops while wrong_guesses < 6.
  - Each iteration: prints hangman art, displays word state,
    shows guessed letters and remaining lives.
  - Calls get_valid_guess(), adds result to guessed_letters.
  - If correct → checks win; if wrong → increments counter.
  - After the loop (6 wrong guesses) → prints loss message.

def main():
→ Outer loop that calls play_hangman() and then asks the
  user if they want to play again. Exits on "no"/"n".

if __name__ == "__main__":
→ Standard Python entry-point guard. Ensures main() is
  only called when the script is run directly, not when
  imported as a module.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SECTION B: TIME COMPLEXITY ANALYSIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Function              | Complexity | Reason
──────────────────────|────────────|──────────────────────────
choose_word()         | O(1)       | random.choice on a list
display_word()        | O(n)       | iterates over every letter
has_won()             | O(n)       | checks all() over word
get_valid_guess()     | O(1)*      | set lookup is O(1)
play_hangman() loop   | O(n × g)  | n = word length,
                      |            | g = number of guesses (≤12)

Overall: O(n) per round where n = length of the secret word.
Space complexity: O(n + g) — storing the word and guessed set.

*Worst case for get_valid_guess is O(attempts) if user keeps
entering invalid input, but this is bounded by user behavior,
not input size.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SECTION C: 20 VIVA QUESTIONS AND ANSWERS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Q1. What module did you use for random word selection?
A: The built-in `random` module. Specifically, `random.choice()`
   which selects one element from a sequence with uniform
   probability.

Q2. Why did you use a set for guessed_letters instead of a list?
A: Set lookup (the `in` operator) is O(1) average time, whereas
   list lookup is O(n). Since we check membership on every turn,
   a set is more efficient. Sets also automatically prevent
   duplicates, which matches our requirement.

Q3. What does the `all()` function do in has_won()?
A: `all(iterable)` returns True only if every element in the
   iterable is truthy. Here it checks that every letter in the
   word is present in guessed_letters. If even one letter is
   missing, it returns False.

Q4. What is a generator expression? Where did you use it?
A: A generator expression is a lazy iterable written inside
   parentheses or inside another function like join(). It
   produces values one at a time without building a full list
   in memory. Used in display_word() and has_won().

Q5. What is the purpose of `if __name__ == "__main__"`?
A: This guard ensures main() only runs when the script is
   executed directly (e.g., `python hangman.py`). If the file
   is imported as a module by another script, main() will NOT
   run automatically — preventing unintended side effects.

Q6. How does display_word() work?
A: It iterates over every character in the word. If the character
   is in guessed_letters, it shows the character. Otherwise it
   shows "_". It then joins all characters with spaces using
   str.join().

Q7. Why did you use a while True loop in get_valid_guess()?
A: Because we don't know in advance how many invalid inputs the
   user will enter. A while True loop keeps asking until valid
   input is received, then exits with `return`. This is a
   standard Python pattern for input validation.

Q8. What is the maximum number of wrong guesses allowed?
A: 6. This is stored in the variable `max_wrong = 6`, making it
   easy to change in one place without touching the rest of the
   code.

Q9. How does your game detect a win?
A: After every correct guess, has_won() is called. It uses all()
   to confirm every letter in the word is in guessed_letters.
   If True, the win message is printed and the function returns.

Q10. How does your game detect a loss?
A: The while loop condition is `while wrong_guesses < max_wrong`.
    When wrong_guesses reaches 6, the loop exits naturally and
    the code below the loop prints the loss message.

Q11. What does `.strip().lower()` do on user input?
A: `.strip()` removes leading/trailing whitespace (including
    accidental spaces or Enter key artifacts). `.lower()`
    converts the letter to lowercase so comparisons are
    case-insensitive (user can type 'P' or 'p' — both work).

Q12. Why is the HANGMAN_STAGES list defined at module level?
A: It is a constant — it never changes during execution. Defining
    it at module level (outside functions) follows Python best
    practice: constants belong at the top of the file, accessible
    to all functions without being recreated on every call.

Q13. What data structure is guessed_letters and why?
A: It's a Python `set`. Sets are used because:
    - Membership check (in) is O(1)
    - Automatically handles duplicates
    - Perfectly models "collection of unique guessed letters"

Q14. What would happen if you removed the `if __name__` guard?
A: The game would automatically start running if the file is
    imported by another Python script — which is usually
    undesired behavior in modular/library code.

Q15. How would you add difficulty levels to this game?
A: Define multiple word lists (easy, medium, hard) and change
    the `max_wrong` value per difficulty. For example:
    Easy = 8 wrong guesses, Hard = 4 wrong guesses.

Q16. What is `random.choice()` and what is its time complexity?
A: random.choice(seq) returns a randomly selected element from
    a non-empty sequence. It uses Python's Mersenne Twister PRNG.
    Time complexity: O(1) — direct index access.

Q17. Why do you sort guessed_letters before displaying it?
A: `sorted(guessed_letters)` converts the set to a sorted list
    for display. Sets have no guaranteed order, so sorting makes
    the displayed letters consistent and easier to read.

Q18. What is the role of the `play_hangman()` function vs `main()`?
A: `play_hangman()` handles exactly one round of the game.
    `main()` manages multiple rounds by wrapping play_hangman()
    in a loop and asking the player if they want to play again.
    This separation follows the Single Responsibility Principle.

Q19. How does the ASCII art change with each wrong guess?
A: HANGMAN_STAGES is indexed by wrong_guesses. Each wrong guess
    increments the counter by 1, which points to the next drawing
    in the list. HANGMAN_STAGES[0] = empty gallows,
    HANGMAN_STAGES[6] = full hangman.

Q20. What Python concepts does this project demonstrate?
A: Functions, sets, lists, string methods, f-strings, list
    indexing, while loops, for loops, conditional statements,
    generator expressions, the `all()` built-in, the `random`
    module, input validation, and the __name__ guard. It also
    demonstrates clean code organization and single
    responsibility design.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SECTION D: POSSIBLE INTERVIEW QUESTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Why is a set more suitable than a list for guessed_letters?
2. What is the difference between `return` and `break` in a loop?
3. How would you redesign this using a class (OOP approach)?
4. How would you persist the high score across sessions?
5. What would change if the word could have duplicate letters?
   (Answer: nothing — the display and win check already handle
   duplicates correctly because we check letter membership, not
   position.)
6. How would you make this a two-player game?
7. What is the space complexity of this program?
8. How would you write a unit test for has_won()?
9. What is PEP 8 and which rules did you follow here?
10. How would you read words from a file instead of a hardcoded list?


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SECTION E: GITHUB REPOSITORY DESCRIPTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

(Use this as the "About" description on GitHub)

🎮 Command-line Hangman Game built with Python | CodeAlpha
Internship Task 1 | Features ASCII art stages, input
validation, win/loss detection, and play-again loop.
Uses sets, functions, and clean OOP-ready design.

Topics to add on GitHub:
python, hangman, game, cli, beginner, internship,
codeAlpha, ascii-art, random, input-validation


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SECTION F: LINKEDIN POST
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎮 Just completed Task 1 of my CodeAlpha Python Internship —
a fully functional Hangman Game built in Python! 🐍

Here's what I built and learned:

✅ Random word selection using Python's random module
✅ 7-stage ASCII art hangman visual
✅ Real-time input validation (single letter, no repeats)
✅ Win/loss detection using sets and the all() built-in
✅ Play-again loop for multiple rounds
✅ Clean, well-commented, PEP 8 compliant code

🔑 Key Python concepts applied:
→ Sets for O(1) membership lookup
→ Generator expressions for memory efficiency
→ Function decomposition (Single Responsibility Principle)
→ Standard input validation pattern with while True

This was a great exercise in thinking about user experience,
edge cases, and writing readable code — not just code that works.

🔗 GitHub: [YOUR LINK]

#Python #CodeAlpha #Internship #HangmanGame #Programming
#100DaysOfCode #OpenToWork #PythonDeveloper #Coding #GitHub


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SECTION G: RESUME BULLET POINTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

(Add under Projects section on your resume)

Hangman Game | Python | CodeAlpha Internship
• Developed a command-line Hangman game in Python featuring
  7-stage ASCII art, random word selection, and real-time
  input validation with robust error handling.
• Utilized Python sets for O(1) guessed-letter lookup and
  generator expressions for memory-efficient word display.
• Designed modular code with 5 single-responsibility functions,
  following PEP 8 standards and clean coding practices.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SECTION H: FUTURE IMPROVEMENTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. DIFFICULTY LEVELS
   Easy (8 lives), Medium (6 lives), Hard (4 lives)
   Word length also varies by difficulty.

2. EXPANDED WORD BANK
   Load 100+ words from a words.txt file using open() and
   random.choice(), so the game stays unpredictable.

3. HINT SYSTEM
   Allow the player to reveal one letter at the cost of
   one life — adds strategic depth.

4. SCORING SYSTEM
   Award points based on word length and lives remaining.
   Track and display a high score using a JSON file.

5. WORD CATEGORIES
   Let the player choose a category before the game starts:
   Animals, Countries, Fruits, Programming Terms, etc.

6. MULTIPLAYER MODE
   Player 1 types a word (hidden), Player 2 guesses it.

7. TKINTER GUI VERSION
   Replace the terminal interface with a windowed GUI:
   draw the actual hangman using Tkinter Canvas widget.

8. UNIT TESTS
   Add a tests.py file using Python's unittest module to
   verify has_won(), display_word(), and get_valid_guess().

9. TIMER MODE
   Add a countdown timer per guess to increase difficulty.

10. PYGAME VERSION
    Build an animated, graphical version of Hangman with
    sound effects using the pygame library.
