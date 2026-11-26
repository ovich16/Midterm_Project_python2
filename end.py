import message, hangman, definition

def end_game(guess, wrong_guesses_made, word):
    meaning = definition.get_definition(word)

    while True:
        if ' ' not in guess:
            message.msg10()
        else:
            message.msg11()
            hangman.hangman10()
            print('\n' + message.LINE)
        print(f'\n(btw the correct word was {word.upper()})\n')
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
