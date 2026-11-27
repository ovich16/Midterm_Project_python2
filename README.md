# EVIL HANGMAN TERMINAL GAME

AUTHOR: Maria

## DESCRIPTION
A terminal EvilHangman game. 
Depending on the difficulty the user chooses, the first 1–3 guesses are always wrong, because the computer picks the word only after them. 
Then the user tries to guess the 9-letter word in no more than 10 wrong guesses in total.
After the game has finished, the user can choose to quit or play again.
It is an entertaining app the purpose of which was to improve my python skills.

## USAGE
https://github.com/user-attachments/assets/3d4ec44d-c549-42b7-b0b2-b7b3551389b6

## INSTALLATION
1. Clone the repository
2. Install the dependencies from requirements.txt
3. Create a `.env` file with an API link
4. Run the game :)

## COMPLETED REQUIREMENTS
```
-> After executing the selected function, the program does not terminate but returns to the menu to choose another function. Exiting is only done after a specific command 🫑 + colored text
-> All the functions apart the main are on the separate files 🫑
->  Atomic commits spread within different days 🌶️
-> Deployed on git 🫑
     • requrenments.txt
     • gitignore
     • .env to store secrets
     • Readme. md
     • Make a gif/video to show functionality of your project
     • Create a README.md text file (named exactly that!) that explains your project.
-> Uses an external file to save data such as .txt, csv, json, images, sounds or any other types of data 🫑
-> Uses external API 🫑
-> All data structures are used 🫑
     • dicts, lists, sets, tuples
     • lambda function
     • decorators
-> Uses 2 classes 🫑
-> Inherits class 🌶️
-> Error handling with 🫑
     • try ... except ...
     • Data validation with Regex
-> Decomposition principals🫑
     • No code outside of the functions, follows decompositions principles
     • No less than 10 functions in total
     • No more then 300 lines of code in a single file (use modules to store functions in a separate file.py), no more then 80 lines of code in a single function.
     • Functions documentation
-> On time submission 🌶️
```

## PROJECT STRUCTURE
```
Midterm_Project_python2/
├── main.py                 
│   ├── menu.py             
│   ├── fake_game_move.py 
│   ├── choose_word.py   
│   ├── game_move.py     
│   │   └── check_end.py   
│   └── end.py       
│       └── definition.py 
├── message.py   
├── hangman.py     
├── words.txt  
├── results.txt    
├── .env   
├── .gitignore
├── requirements.txt
└── README.md
```
