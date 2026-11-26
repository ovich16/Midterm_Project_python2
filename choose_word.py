import random

def get_word(guesses_made):
    """This function reads the words.txt file and chooses a random word without the letter(s) passed to the function.
    """

    with open('words.txt') as f:
        words = f.read().split()

    suitable = []
    for word in words:
        accepted = True
        for letter in guesses_made:
            if letter in word:
                accepted = False
        if accepted == True:
            suitable.append(word)
    
    return random.choice(suitable)