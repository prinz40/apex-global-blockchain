from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

print("Generating high-security keys... please wait.")

# Generate a Private Key (Your secret signature)
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

# Save the Private Key (NEVER SHARE THIS FILE)
with open("private_key.pem", "wb") as f:
    f.write(private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    ))

# Generate and Save the Public Key (This is your Wallet ID)
public_key = private_key.public_key()
with open("public_key.pem", "wb") as f:
    f.write(public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ))

print("Success! You now have a Private Key and a Wallet Address.")
