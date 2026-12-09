from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate RSA key
key = RSA.generate(2048)

# Create public and private keys
public_key = key.publickey()
private_key = key

# Create encryptor and decryptor
encryptor = PKCS1_OAEP.new(public_key)
decryptor = PKCS1_OAEP.new(private_key)

# Take message from user
message = input("Enter message: ")

# Convert message into bytes
message = message.encode()

# Encrypt message
ciphertext = encryptor.encrypt(message)

print("\nEncrypted Message:", ciphertext.hex())

# Decrypt message
decrypted = decryptor.decrypt(ciphertext)

print("Decrypted Message:", decrypted.decode())
