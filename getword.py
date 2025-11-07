from difflib import get_close_matches
from uzwords import words

def getwords(word, words = words):
    word = word.lower()
    matches = set(get_close_matches(word, words))
    available = False

    if word in words:
        available = True
        matches = [word]

    elif 'x' in word:
        word = word.replace('х', 'ҳ')
        matches = set(get_close_matches(word, words))
    elif 'h' in word:
        word = word.replace('ҳ', 'х')
        matches = set(get_close_matches(word, words))
    return {'available': available,
            'matches': matches}

if __name__ == "__main__":
    print('yaxshi')