from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

# Secret Key
key = b'12345678'

# Take message input
message = input("Enter message: ")
message = message.encode()

# Generate IV
iv = get_random_bytes(8)

# Encryption
encryptor = DES.new(key, DES.MODE_CBC, iv)

ciphertext = encryptor.encrypt(pad(message, 8))

print("\nEncrypted Message:", ciphertext.hex())

# Decryption
decryptor = DES.new(key, DES.MODE_CBC, iv)

decrypted = unpad(decryptor.decrypt(ciphertext), 8)

print("Decrypted Message:", decrypted.decode())

from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

# Secret Key
key = b'12345678'

# Take message input
message = input("Enter message: ")
message = message.encode()

# Generate IV
iv = get_random_bytes(8)

# Encryption
encryptor = DES.new(key, DES.MODE_CBC, iv)

ciphertext = encryptor.encrypt(pad(message, 8))

print("\nEncrypted Message:", ciphertext.hex())

# Decryption
decryptor = DES.new(key, DES.MODE_CBC, iv)

decrypted = unpad(decryptor.decrypt(ciphertext), 8)

print("Decrypted Message:", decrypted.decode())
