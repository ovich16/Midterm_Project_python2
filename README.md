# EVIL HANGMAN TERMINAL GAME

AUTHOR: Maria

## DESCRIPTION
A terminal EvilHangman game. 
Depending on the difficulty the user chooses, the first 1–3 guesses are always wrong, because the computer picks the word only after them. 
Then the user tries to guess the 9-letter word in no more than 10 wrong guesses in total.
After the game has finished, the user can choose to quit or play again.
It is an entertaining app the purpose of which was to improve my python skills.

## USAGE


## INSTALLATION
1. Clone the repository
2. Install the dependencies from requirements.txt
3. Create a `.env` file with an API link
4. Run the game :)

## COMPLETED REQUIREMENTS

## PROJECT STRUCTURE
```
Midterm_Project_python2/
├── main.py                 # starts the game, main game loop
│   ├── menu.py             # difficulty choice
│   ├── fake_game_move.py   # first 1–3 guesses that are always wrong
│   ├── choose_word.py      # picks a word without the guessed letters
│   ├── game_move.py        # one move of the real game
│   │   └── check_end.py    # checks if the game is over
│   └── end.py              # final screen (Ending, LoseEnding), saves result
│       └── definition.py   # loads the meaning of the word from the API
├── message.py              # text messages and the clear_screen decorator
├── hangman.py              # hangman drawings
├── words.txt               # list of 9-letter words
├── results.txt             # history of games (WIN/LOSE - word)
├── .env                    # API link
├── .gitignore
├── requirements.txt
└── README.md
```