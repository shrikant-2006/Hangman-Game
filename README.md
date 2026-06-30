# Hangman-Game
# 🎮 Hangman Game — CodeAlpha Internship Task 1

A command-line Hangman game built with Python as part of the **CodeAlpha Python Programming Internship**.

---

## 📌 Project Overview

The player tries to guess a hidden word one letter at a time. Each wrong guess adds a body part to the hangman drawing. The player has **6 incorrect guesses** before the game ends. Guess all the letters correctly to win!

---

## 🗂️ Project Structure

```
CodeAlpha_HangmanGame/
│
├── hangman.py       # Main game logic (all code in one clean file)
└── README.md        # Project documentation
```

---

## ⚙️ Requirements

- Python 3.6 or higher
- No external libraries — uses only the Python standard library (`random`)

---

## ▶️ How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/CodeAlpha_HangmanGame.git
   cd CodeAlpha_HangmanGame
   ```

2. **Run the game**
   ```bash
   python hangman.py
   ```

---

## 🎯 Features

| Feature | Details |
|---|---|
| Random word selection | Picks from a predefined list of 5 words |
| Visual hangman stages | 7-stage ASCII art (Stage 0 to Stage 6) |
| Input validation | Handles empty input, numbers, repeated guesses |
| Win/Lose detection | Detects win immediately when all letters are guessed |
| Play again prompt | Asks the player for another round after each game |
| Clean code | Functions, comments, and PEP 8 style throughout |

---

## 🧠 Word Bank

The current word list contains:

```
python, hangman, developer, keyboard, monitor
```

---

## 🧩 How the Game Works

```
1. A random word is selected from the word list.
2. The word is displayed as underscores: _ _ _ _ _ _
3. The player guesses one letter per turn.
4. ✔ Correct guess  → letter is revealed in the word.
5. ✘ Wrong guess    → hangman drawing progresses.
6. Win  → all letters revealed before 6 wrong guesses.
7. Lose → 6 wrong guesses reached before word is complete.
```

---

## 📸 Sample Gameplay

```
=============================================
       Welcome to HANGMAN!
=============================================
  The word has 6 letters. Good luck!

       -----
       |   |
           |
           |
           |
           |
    =========

  Word    : _ _ _ _ _ _
  Guessed : None
  Wrong guesses left : 6

Guess a letter: p

  ✔  Good guess! 'p' is in the word.
```

---

## 🚀 Future Improvements

- Add difficulty levels (Easy / Medium / Hard)
- Expand the word bank (50+ words)
- Add a hint system
- Add a scoring / high-score system
- Build a GUI version using Tkinter
- Add word categories (Animals, Countries, Sports)
- Add a multiplayer mode (one player sets the word)

---

## 📄 License

This project is created for educational purposes as part of the **CodeAlpha Python Internship**.

---

## 👤 Author

**Your Name**
- GitHub: https://github.com/shrikant-2006
- LinkedIn: https://www.linkedin.com/in/shrikant-mudgil-412a59402/
- Internship: CodeAlpha — Python Programming
