def caesar(text, k):
    out = ""
    for c in text:
        if c.isupper(): out += chr((ord(c)-65+k) % 26 + 65)
        elif c.islower(): out += chr((ord(c)-97+k) % 26 + 97)
        else: out += c
    return out

plain = "Hello World"
key = 3
cipher = caesar(plain, key)
print("Plaintext :", plain)
print("Key       :", key)
print("Ciphertext:", cipher)
print("Decrypted :", caesar(cipher, -key))
