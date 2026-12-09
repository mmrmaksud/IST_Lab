K = [[3, 3], [2, 5]]

def inv_matrix(K):
    det = (K[0][0]*K[1][1] - K[0][1]*K[1][0]) % 26
    di = pow(det, -1, 26)
    return [[ K[1][1]*di % 26, -K[0][1]*di % 26],
            [-K[1][0]*di % 26,  K[0][0]*di % 26]]

def hill(text, M):
    text = text.upper().replace(" ", "")
    if len(text) % 2: text += "X"
    out = ""
    for i in range(0, len(text), 2):
        a, b = ord(text[i])-65, ord(text[i+1])-65
        out += chr((M[0][0]*a + M[0][1]*b) % 26 + 65)
        out += chr((M[1][0]*a + M[1][1]*b) % 26 + 65)
    return out

plain = "HELP"
c = hill(plain, K)
print("Key matrix:", K)
print("Inverse matrix :", inv_matrix(K))
print("Plaintext:", plain)
print("Ciphertext:", c)
print("Decrypted:", hill(c, inv_matrix(K)))
