def make_matrix(key):
    key = key.upper().replace("J", "I")
    seen = []
    for ch in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch.isalpha() and ch not in seen: seen.append(ch)
    return [seen[i:i+5] for i in range(0, 25, 5)]
def pos(M, ch):
    for r in range(5):
        if ch in M[r]: return r, M[r].index(ch)
def prepare(text):
    text = text.upper().replace("J", "I")
    text = "".join(c for c in text if c.isalpha())
    out, i = "", 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else "X"
        if a == b: out += a + "X"; i += 1
        else: out += a + b; i += 2
    if len(out) % 2: out += "X"
    return out
def playfair(text, M, d):  # d=1 encrypt, d=-1 decrypt
    out = ""
    for i in range(0, len(text), 2):
        r1, c1 = pos(M, text[i]); r2, c2 = pos(M, text[i+1])
        if r1 == r2:   out += M[r1][(c1+d) % 5] + M[r2][(c2+d) % 5]
        elif c1 == c2: out += M[(r1+d) % 5][c1] + M[(r2+d) % 5][c2]
        else:          out += M[r1][c2] + M[r2][c1]
    return out
key, plain = "MONARCHY", "INSTRUMENTS"
M = make_matrix(key)
print("Key matrix:")
for row in M: print(" ".join(row))
p = prepare(plain)
c = playfair(p, M, 1)
print("Plaintext:", plain, "->", p)
print("Ciphertext:", c)
print("Decrypted:", playfair(c, M, -1))
