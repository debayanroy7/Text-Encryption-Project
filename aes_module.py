from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

AES_KEY = b'1234567890123456'  # 16-byte key

def encrypt_aes(text):
    cipher = AES.new(AES_KEY, AES.MODE_ECB)

    encrypted_bytes = cipher.encrypt(
        pad(text.encode('utf-8'), AES.block_size)
    )

    return base64.b64encode(encrypted_bytes).decode('utf-8')


def decrypt_aes(cipher_text):
    cipher = AES.new(AES_KEY, AES.MODE_ECB)

    decrypted_bytes = unpad(
        cipher.decrypt(base64.b64decode(cipher_text)),
        AES.block_size
    )

    return decrypted_bytes.decode('utf-8')