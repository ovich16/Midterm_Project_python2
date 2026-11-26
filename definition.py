import requests
from dotenv import dotenv_values

API_URL = dotenv_values('.env').get('DICTIONARY_API_URL')

def get_definition(word):
    try:
        data = requests.get(API_URL + word).json()
        meaning = data[0]['meanings'][0]['definitions'][0]['definition']
        return f'MEANING: {meaning}'
    except:
        return "(couldn't load the meaning of the word)"