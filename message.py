PURPLE = '\033[35m'
RESET = '\033[0m'
LINE = f"{PURPLE}{'='*90}{RESET}"

def clear_screen(func):
    def wrapper():
        print('\033[2J\033[H', end='')
        func()
    return wrapper

@clear_screen
def msg1():
    print(f"""\n{' '*20}😈😈😈 WELCOME TO THE EVIL HANGMAN GAME!!! 😈😈😈
{LINE}\n
The rules are simple — guess the word I'm thinking of. (but I will be cheating)
You can choose how much I will cheat by entering the level of difficulty.\n
{LINE}""")

def msg2():
    print(f"""\n{LINE}
{' '*30}Okay! Press ENTER to start ⎛⎝( ` ᢍ ´ )⎠⎞
{LINE}""")

def msg3():
    print(f"""\n{LINE}
{' '*23}Value out of range! Press ENTER to try again.
{LINE}""")

def msg4():
    print(f"""\n{LINE}
{' '*17}This value cannot be entered! Press ENTER to try again.
{LINE}""")

@clear_screen
def msg5():
    print(f"""\n{' '*19}😈😈😈 TRY TO GUESS THE WORD I AM THINKING OF! 😈😈😈
{LINE}\n
Enter a letter that you think is in the word below.\n
{LINE}\n
{' '*35 + '_ '*9}\n
{LINE}\n""")

def msg6():
    print(f"""\n{LINE}
{' '*27}😈😈😈 YOUR GUESS IS WRONG! 😈😈😈
press ENTER to try again.
{LINE}""")

def msg7():
    print(f"""\n{LINE}
{' '*23}😈😈😈 YOU'VE ALREADY TRIED THIS LETTER! 😈😈😈
press ENTER to try again.
{LINE}""")

@clear_screen
def msg8():
    print(f"""\n{' '*19}😈😈😈 TRY TO GUESS THE WORD I AM THINKING OF! 😈😈😈
{LINE}\n
Enter a letter that you think is in the word below.\n
{LINE}\n""")

def msg9():
    print(f"""\n{LINE}
{' '*26}😈😈😈 YOUR GUESS IS CORRECT! 😈😈😈
press ENTER to continue.
{LINE}""")

@clear_screen
def msg10():
    print(f"""\n{' '*25}😈😈😈 CONGRATULATIONS! YOU WON! 😈😈😈
{LINE}""")

@clear_screen
def msg11():
    print(f"""\n{' '*32}😈😈😈 HAHAHA! I WON! 😈😈😈
{LINE}\n""")

def msg12():
    print(f"""{LINE}\n
Do you wish to play again?{' '*39}1.YES{' '*16}2.NO
\n{LINE}""")