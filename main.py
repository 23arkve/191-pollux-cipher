from pollux import encode_pollux, decode_pollux, generate_random_keys

print("Welcome to the Pollux Cipher Program!\n")

print("Choose the cipher mode:")
print("E - Encode")
print("D - Decode")

while True:
    mode = input("> ").strip().upper()
    if mode in ["E", "D"]:
        if mode == "E":
            print("\nPollux Cipher Encoder\n")

            # Prompt user if they want to randomize the Morse symbols or not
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
                        print("Enter the plaintext to encode:")
                        plainText = input("> ").strip()
                    elif randomize == "N":
                        print("Enter the plaintext to encode:")
                        plainText = input("> ").strip()
                        
                        print("Enter character replacement for '-' (dashes):")
                        dashKey = input("> ").strip()
                        
                        print("Enter character replacement for '.' (dots):")
                        dotKey = input("> ").strip()
                        
                        print("Enter character replacement for ' ' (spaces):")
                        spaceKey = input("> ").strip()
                    break
                print("Invalid input.")

            # Encode the plaintext using the Pollux cipher
            cipherText = encode_pollux(plainText, dashKey, dotKey, spaceKey)
            print(f"Encoded ciphertext: {cipherText}")

        elif mode == "D":
            print("\nPollux Cipher Decoder\n")
        
            print("Enter the ciphertext to decode:")
            cipherText = input("> ").strip()
            plainText = decode_pollux(cipherText)
            print(f"Decoded plaintext: {plainText}")
        break
    print("Invalid mode.")