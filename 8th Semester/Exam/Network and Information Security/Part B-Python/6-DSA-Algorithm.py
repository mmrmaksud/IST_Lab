from Crypto.PublicKey import DSA
from Crypto.Signature import DSS
from Crypto.Hash import SHA256

# Generate DSA Key
key = DSA.generate(2048)

# Create Private and Public Key
private_key = key
public_key = key.publickey()

# Take message input
message = input("Enter message: ")

# Generate message hash
message_hash = SHA256.new(message.encode())

# Create Digital Signature
signer = DSS.new(private_key, 'fips-186-3')

signature = signer.sign(message_hash)

print("\nDigital Signature:", signature.hex())

# Verify Digital Signature
verifier = DSS.new(public_key, 'fips-186-3')

try:
    verifier.verify(message_hash, signature)
    print("Signature is valid!")

except ValueError:
    print("Signature is invalid!")
