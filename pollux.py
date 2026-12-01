from MorseCodePy import encode, decode
import random, string

def clean_key(key):
    # Replace spaces and commas with empty string and convert to list
    listKey = list(key.replace(' ', '').replace(',',''))
    return listKey

def encode_pollux(plainText, dashKey, dotKey, spaceKey):
    # Clean keys for dashes, dots, and spaces
    dashList = clean_key(dashKey)
    dotList = clean_key(dotKey)
    spaceList = clean_key(spaceKey)

    # 1st Substitution: Encode the plaintext to Morse code
    morseText = encode(plainText, language='english')
    morseText = morseText.replace(' ', 'x').replace('/', 'xx')

    # 2nd Substitution: Encode the Morse code using keys
    cipherText = ""
    for char in morseText:
        match char:
            case '-':
                cipherText += random.choice(dashList)
            case '.':
                cipherText += random.choice(dotList)
            case 'x':
                cipherText += random.choice(spaceList)
    return cipherText

def decode_pollux(cipherText):
    # TODO: implement decoding logic

    plainText = 'test1'
    return plainText

def generate_random_keys():
    # use uppercase letters and digits, picking 10 unique characters
    characters = random.sample(string.ascii_uppercase + string.digits, 10)
    return "".join(characters[:3]), "".join(characters[3:6]), "".join(characters[6:])
