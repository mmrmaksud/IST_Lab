from math import gcd
p, q = 61, 53
n = p*q
phi = (p-1)*(q-1)
e = 17
assert gcd(e, phi) == 1
d = pow(e, -1, phi)
print("p, q =", p, q)
print("n =", n, "phi(n) =", phi)
print("Public key (e, n) =", (e, n))
print("Private key (d, n) =", (d, n))
msg = 65
c = pow(msg, e, n)
print("Message:", msg)
print("Ciphertext:", c)
print("Decrypted:", pow(c, d, n))
text = "HELLO"
enc = [pow(ord(ch), e, n) for ch in text]
dec = "".join(chr(pow(x, d, n)) for x in enc)
print("Text:", text, "-> Encrypted:", enc, "-> Decrypted:", dec)
