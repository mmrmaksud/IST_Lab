def create_matrix(key):
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    key = key.upper().replace("J", "I")

    letters = ""

    for char in key + alphabet:
        if char in alphabet and char not in letters:
            letters += char

    matrix = []

    for i in range(0, 25, 5):
        matrix.append(list(letters[i:i+5]))

    return matrix


def find_position(matrix, letter):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == letter:
                return row, col


def prepare_text(text):
    text = ''.join(ch.upper() for ch in text if ch.isalpha())
    text = text.replace("J", "I")

    pairs = []
    i = 0

    while i < len(text):
        first = text[i]

        if i + 1 >= len(text):
            second = 'X'
            i += 1

        elif text[i] == text[i + 1]:
            second = 'X'
            i += 1

        else:
            second = text[i + 1]
            i += 2

        pairs.append(first + second)

    return pairs


def playfair(text, matrix, decrypt=False):

    pairs = prepare_text(text) if not decrypt else [
        text[i:i+2] for i in range(0, len(text), 2)
    ]

    result = ""

    for pair in pairs:
        a, b = pair

        row1, col1 = find_position(matrix, a)
        row2, col2 = find_position(matrix, b)

        if row1 == row2:
            shift = -1 if decrypt else 1

            result += matrix[row1][(col1 + shift) % 5]
            result += matrix[row2][(col2 + shift) % 5]

        elif col1 == col2:
            shift = -1 if decrypt else 1

            result += matrix[(row1 + shift) % 5][col1]
            result += matrix[(row2 + shift) % 5][col2]

        else:
            result += matrix[row1][col2]
            result += matrix[row2][col1]

    return result


key = input("Enter keyword: ")
plaintext = input("Enter plaintext: ")

matrix = create_matrix(key)

print("\nKey Matrix:")
for row in matrix:
    print(row)

encrypted = playfair(plaintext, matrix)
print("\nEncrypted Text:", encrypted)

decrypted = playfair(encrypted, matrix, True)
print("Decrypted Text:", decrypted)
