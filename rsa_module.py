from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

# Generate key pair
key_pair = RSA.generate(2048)

public_key = key_pair.publickey()
private_key = key_pair


def encrypt_rsa(text):
    cipher = PKCS1_OAEP.new(public_key)

    encrypted_bytes = cipher.encrypt(
        text.encode('utf-8')
    )

    return base64.b64encode(encrypted_bytes).decode('utf-8')


def decrypt_rsa(cipher_text):
    cipher = PKCS1_OAEP.new(private_key)

    decrypted_bytes = cipher.decrypt(
        base64.b64decode(cipher_text)
    )

    return decrypted_bytes.decode('utf-8')