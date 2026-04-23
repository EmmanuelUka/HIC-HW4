def encrypt(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            x = ord(ch.lower()) - 97
            result += chr((x + key) % 26 + 97)
        else:
            result += ch
    return result


def decrypt(text, key):
    return encrypt(text, -key)


# main program
plaintext = input("Enter your full name: ")
key = int(input("Enter key (number): "))

cipher = encrypt(plaintext, key)
print("Encrypted text:", cipher)

# guessing phase
while True:
    guess = int(input("Guess the key: "))
    if guess == key:
        print("Correct key!")
        print("Decrypted text:", decrypt(cipher, guess))
        break
    else:
        print("❌ Wrong key, try again.")