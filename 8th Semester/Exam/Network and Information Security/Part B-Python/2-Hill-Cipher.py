key = [[3, 3], [2, 5]]

def inverse_key():
    a, b = key[0]
    c, d = key[1]

    determinant = (a * d - b * c) % 26

    # Modular multiplicative inverse
    det_inverse = pow(determinant, -1, 26)

    inverse = [
        [(d * det_inverse) % 26,
         (-b * det_inverse) % 26],

        [(-c * det_inverse) % 26,
         (a * det_inverse) % 26]
    ]

    return inverse

def hill_cipher(text, matrix):
    text = ''.join(ch.upper() for ch in text if ch.isalpha())

    # Add X if the length is odd
    if len(text) % 2 != 0:
        text += 'X'

    result = ""

    for i in range(0, len(text), 2):
        x = ord(text[i]) - 65
        y = ord(text[i + 1]) - 65

        first = (matrix[0][0] * x +
                 matrix[0][1] * y) % 26

        second = (matrix[1][0] * x +
                  matrix[1][1] * y) % 26

        result += chr(first + 65)
        result += chr(second + 65)

    return result

plaintext = input("Enter plaintext: ")

encrypted = hill_cipher(plaintext, key)
print("Encrypted Text:", encrypted)

decrypted = hill_cipher(encrypted, inverse_key())
print("Decrypted Text:", decrypted)
