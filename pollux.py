from MorseCodePy import encode, decode
import random, string

def clean_key(key):
    # remove spaces, commas, and duplicate characters so every symbol has equal chance
    listKey = list(dict.fromkeys(key.replace(' ', '').replace(',', '')))
    return listKey

def encode_pollux(plainText, dashKey, dotKey, spaceKey):
    # clean keys for dashes, dots, and spaces
    dashList = clean_key(dashKey)
    dotList = clean_key(dotKey)
    spaceList = clean_key(spaceKey)

    # make sure none of the keys are empty
    if not dashList or not dotList or not spaceList:
        raise ValueError("Keys cannot be empty.")

    # make sure no character is shared between keys
    if (
        set(dashList) & set(dotList)
        or set(dashList) & set(spaceList)
        or set(dotList) & set(spaceList)
    ):
        raise ValueError("Keys cannot share the same characters.")

    # 1st substitution: encode the plaintext to morse code
    morseText = encode(plainText, language='english')

    # catch unsupported characters that morsecodepy turns into '*'
    if '*' in morseText:
        raise ValueError("Plaintext contains unsupported characters.")

    # replace word spaces (' / ') first so they become 'xx' instead of 'xxxx'
    morseText = morseText.replace(' / ', 'xx').replace(' ', 'x')

    # 2nd substitution: encode the morse code using keys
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

def decode_pollux(cipherText, dashKey, dotKey, spaceKey):
    # clean keys for dashes, dots, and spaces
    dashList = clean_key(dashKey)
    dotList = clean_key(dotKey)
    spaceList = clean_key(spaceKey)

    # make sure none of the keys are empty
    if not dashList or not dotList or not spaceList:
        raise ValueError("Keys cannot be empty.")

    # make sure no character is shared between keys
    if (
        set(dashList) & set(dotList)
        or set(dashList) & set(spaceList)
        or set(dotList) & set(spaceList)
    ):
        raise ValueError("Keys cannot share the same characters.")

    if not cipherText:
        raise ValueError("Ciphertext cannot be empty.")

    # 1st substitution: decode ciphertext back to morse code using keys
    morseText = ""
    for char in cipherText:
        if char in dashList:
            morseText += '-'
        elif char in dotList:
            morseText += '.'
        elif char in spaceList:
            morseText += 'x'
        else:
            raise ValueError(f"Ciphertext contains character '{char}' not found in any key.")

    # replace word spaces ('xx') first so they become ' / ' before letter spaces ('x') become ' '
    morseText = morseText.replace('xx', ' / ').replace('x', ' ')

    # 2nd substitution: decode the morse code to plaintext
    plainText = decode(morseText, language='english')

    # catch invalid morse sequences that morsecodepy turns into '*'
    if '*' in plainText:
        raise ValueError("Ciphertext decoded to invalid Morse code. Check your keys or ciphertext.")

    if not plainText.strip():
        raise ValueError("Ciphertext decoded to empty plaintext. Check your keys or ciphertext.")

    return plainText

def generate_random_keys():
    # use uppercase letters and digits, get 36 unique characters
    characters = random.sample(string.ascii_uppercase + string.digits, 36)
    # sort them into 3 groups of 12
    return (
        "".join(sorted(characters[:12])),
        "".join(sorted(characters[12:24])),
        "".join(sorted(characters[24:])),
    )
    # these use 36 unique characters w no duplicates
