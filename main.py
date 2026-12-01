from pollux import encode_pollux, decode_pollux, generate_random_keys, clean_key

# ask for a key until it is non empty and doesnt overlap with previous keys
def get_key(prompt, used_chars):
    while True:
        print(prompt)
        key = input("> ").strip()
        cleaned = clean_key(key)
        # reject empty keys
        if not cleaned:
            print("Key cannot be empty. Please try again.")
            continue
        # reject characters already used in another key so decoding stays possible
        if set(cleaned) & used_chars:
            print("Key overlaps with another key. Please use unique characters.")
            continue
        used_chars.update(cleaned)
        return key

# ask for plaintext until the user enters something non empty
def get_plaintext():
    while True:
        print("Enter the plaintext to encode:")
        text = input("> ").strip()
        if text:
            return text
        print("Plaintext cannot be empty. Please try again.")

# ask for ciphertext until the user enters something non empty
def get_ciphertext():
    while True:
        print("Enter the ciphertext to decode:")
        text = input("> ").strip()
        if text:
            return text
        print("Ciphertext cannot be empty. Please try again.")

# catch ctrl+c or ctrl+d so the program can exit
try:
    print("Welcome to the Pollux Cipher Program!\n")

    print("Choose the cipher mode:")
    print("E - Encode")
    print("D - Decode")

    while True:
        mode = input("> ").strip().upper()
        if mode in ["E", "D"]:
            if mode == "E":
                print("\nPollux Cipher Encoder\n")

                # prompt user if they want to randomize the morse symbols or not
                print("Do you want to randomize the Morse symbols (Y/N)?")
                while True:
                    randomize = input("> ").strip().upper()
                    if randomize in ["Y", "N"]:
                        if randomize == "Y":
                            print("Randomizing Morse symbols...")
                            dashKey, dotKey, spaceKey = generate_random_keys()
                            print(f"Dash key: {dashKey}")
                            print(f"Dot key: {dotKey}")
                            print(f"Space key: {spaceKey}")
                        elif randomize == "N":
                            used_chars = set()
                            dashKey = get_key("Enter character replacement for '-' (dashes):", used_chars)
                            dotKey = get_key("Enter character replacement for '.' (dots):", used_chars)
                            spaceKey = get_key("Enter character replacement for ' ' (spaces):", used_chars)
                        break
                    print("Invalid input.")

                # encode plaintext and reprompt if it contains unsupported morse characters
                while True:
                    plainText = get_plaintext()
                    try:
                        cipherText = encode_pollux(plainText, dashKey, dotKey, spaceKey)
                        break
                    except ValueError as e:
                        print(f"Error: {e}")
                print(f"Encoded ciphertext: {cipherText}")

            elif mode == "D":
                print("\nPollux Cipher Decoder\n")

                used_chars = set()
                dashKey = get_key("Enter character replacement for '-' (dashes):", used_chars)
                dotKey = get_key("Enter character replacement for '.' (dots):", used_chars)
                spaceKey = get_key("Enter character replacement for ' ' (spaces):", used_chars)

                # decode ciphertext and reprompt if it contains unknown characters or invalid morse
                while True:
                    cipherText = get_ciphertext()
                    try:
                        plainText = decode_pollux(cipherText, dashKey, dotKey, spaceKey)
                        break
                    except ValueError as e:
                        print(f"Error: {e}")
                print(f"Decoded plaintext: {plainText}")
            break
        print("Invalid mode.")
except (KeyboardInterrupt, EOFError):
    print("\nExiting program.")