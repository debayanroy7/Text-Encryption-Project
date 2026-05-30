from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import base64

DES_KEY = b'12345678'  # 8-byte key

def encrypt_des(text):
    cipher = DES.new(DES_KEY, DES.MODE_ECB)

    encrypted_bytes = cipher.encrypt(
        pad(text.encode('utf-8'), DES.block_size)
    )

    return base64.b64encode(encrypted_bytes).decode('utf-8')


def decrypt_des(cipher_text):
    cipher = DES.new(DES_KEY, DES.MODE_ECB)

    decrypted_bytes = unpad(
        cipher.decrypt(base64.b64decode(cipher_text)),
        DES.block_size
    )

    return decrypted_bytes.decode('utf-8')