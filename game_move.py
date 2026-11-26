import hangman, message, check_end, re

def move(word, guess, wrong_guesses_made):
    """This function outputs the move text, takes in a letter, checks if it is in the word, outputs the result.
    """

    hangman_options = {1:hangman.hangman1,
                           2:hangman.hangman2,
                           3:hangman.hangman3,
                           4:hangman.hangman4,
                           5:hangman.hangman5,
                           6:hangman.hangman6,
                           7:hangman.hangman7,
                           8:hangman.hangman8,
                           9:hangman.hangman9}
    unsuccessful_tries = len(wrong_guesses_made)

    if check_end.end(wrong_guesses_made, guess) == False:
        return (False, False)

    while True:
        word_to_print = ''
        for letter in guess:
            if letter == ' ':
                word_to_print = word_to_print + '_' + ' '
            else:
                word_to_print = word_to_print + letter.upper() + ' '

        message.msg8()
        print(f"""{' '*35 + word_to_print}\n
{message.LINE}\n""")
        hangman_options[unsuccessful_tries]()
        print('\n' + message.LINE)
        print(f"\nLETTERS YOU'VE TRIED: {' '.join(sorted(wrong_guesses_made)).upper()}")
        user_move = input('\nYOUR GUESS: ').lower()

        if not re.fullmatch(r'[a-z]', user_move):
            message.msg4()
            input()
        elif user_move in wrong_guesses_made or user_move in guess:
            message.msg7()
            input()
        else:
            if user_move not in word:
                message.msg6()
                wrong_guesses_made.add(user_move)
                input()
                return (guess, wrong_guesses_made)
            else:
                message.msg9()
                for i in range(len(word)):
                    if word[i] == user_move:
                        guess = guess[:i] + word[i] + guess[i+1:]
                input()
                return (guess, wrong_guesses_made)