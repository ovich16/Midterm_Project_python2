import message, hangman, definition

class Ending:
    def __init__(self, word):
        self.word = word

    def show(self):
        message.msg10()
        print(f'\n(btw the correct word was {self.word.upper()})\n')

class LoseEnding(Ending):
    def show(self):
        message.msg11()
        hangman.hangman10()
        print('\n' + message.LINE)
        print(f'\n(btw the correct word was {self.word.upper()})\n')

def end_game(guess, wrong_guesses_made, word):
    """This function has the output of the final page and takes input to either terminate the code or go back to menu.
    """

    meaning = definition.get_definition(word)

    if ' ' not in guess:
        ending = Ending(word)
        result = 'WIN'
    else:
        ending = LoseEnding(word)
        result = 'LOSE'

    with open('results.txt', 'a') as f:
        f.write(f'{result} - {word}\n')

    while True:
        ending.show()
        print(meaning + '\n')
        message.msg12()
        choice = input('ENTER 1 or 2: ')
        if choice == '1':
            return False
        elif choice == '2':
            return True
        else:
            message.msg4()
            input()