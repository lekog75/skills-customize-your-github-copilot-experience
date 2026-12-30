# 📘 Assignment: Hangman Game Challenge

## 🎯 Objective

Build a complete Hangman word-guessing game in Python. You will practice string manipulation, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Start with `starter-code.py` and initialize the data and variables needed to play a game of Hangman.

#### Requirements
Completed program should:

- Randomly select a secret word from the provided `words` list
- Keep track of letters the player has guessed
- Track the number of incorrect guesses
- Set a maximum number of incorrect guesses


### 🛠️ Create the Guessing Loop

#### Description
Add a main loop that asks the player to guess letters and updates the game state after each guess.

#### Requirements
Completed program should:

- Prompt the player to enter one letter at a time
- Display the secret word as underscores and revealed letters, such as `_ y t _ o n`
- Tell the player whether their guess is correct or incorrect
- Show the remaining incorrect guesses
- Prevent repeated guesses from being counted as additional incorrect guesses


### 🛠️ End the Game

#### Description
Finish the game by detecting wins and losses and displaying a clear result to the player.

#### Requirements
Completed program should:

- End the game when the player reveals every letter
- End the game when the player reaches the maximum number of incorrect guesses
- Display a win message and the completed word when the player succeeds
- Display a lose message and the secret word when the player runs out of guesses
