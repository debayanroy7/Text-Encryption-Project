from aes_module import encrypt_aes, decrypt_aes
from des_module import encrypt_des, decrypt_des
from rsa_module import encrypt_rsa, decrypt_rsa


def main():

    while True:

        print("\n===== TEXT ENCRYPTION SYSTEM =====")
        print("1. AES")
        print("2. DES")
        print("3. RSA")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "4":
            print("Exiting...")
            break

        text = input("Enter text to encrypt: ")

        try:

            if choice == "1":

                encrypted = encrypt_aes(text)

                print("\nEncrypted Text:")
                print(encrypted)

                print("\nDecrypted Text:")
                print(decrypt_aes(encrypted))

            elif choice == "2":

                encrypted = encrypt_des(text)

                print("\nEncrypted Text:")
                print(encrypted)

                print("\nDecrypted Text:")
                print(decrypt_des(encrypted))

            elif choice == "3":

                encrypted = encrypt_rsa(text)

                print("\nEncrypted Text:")
                print(encrypted)

                print("\nDecrypted Text:")
                print(decrypt_rsa(encrypted))

            else:
                print("Invalid Choice")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()