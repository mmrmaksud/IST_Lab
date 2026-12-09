def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result
def decrypt(text, shift):
    return encrypt(text, -shift)
plaintext = input("Enter plaintext: ")
shift = int(input("Enter shift value: "))
ciphertext = encrypt(plaintext, shift)
print("Encrypted Text:", ciphertext)
decrypted_text = decrypt(ciphertext, shift)
print("Decrypted Text:", decrypted_text)