import tkinter as tk
from tkinter import ttk, messagebox

from aes_module import encrypt_aes, decrypt_aes
from des_module import encrypt_des, decrypt_des
from rsa_module import encrypt_rsa, decrypt_rsa


def encrypt_text():

    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showerror("Error", "Please enter text")
        return

    algo = algorithm_var.get()

    try:

        if algo == "AES":
            result = encrypt_aes(text)

        elif algo == "DES":
            result = encrypt_des(text)

        elif algo == "RSA":
            result = encrypt_rsa(text)

        encrypted_text.delete("1.0", tk.END)
        encrypted_text.insert(tk.END, result)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def decrypt_text():

    cipher = encrypted_text.get("1.0", tk.END).strip()

    if not cipher:
        messagebox.showerror("Error", "No encrypted text found")
        return

    algo = algorithm_var.get()

    try:

        if algo == "AES":
            result = decrypt_aes(cipher)

        elif algo == "DES":
            result = decrypt_des(cipher)

        elif algo == "RSA":
            result = decrypt_rsa(cipher)

        decrypted_text.delete("1.0", tk.END)
        decrypted_text.insert(tk.END, result)

    except Exception as e:
        messagebox.showerror("Error", str(e))


root = tk.Tk()
root.title("Text Encryption System")
root.geometry("700x600")

title = tk.Label(
    root,
    text="TEXT ENCRYPTION SYSTEM",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

tk.Label(root, text="Enter Text").pack()

input_text = tk.Text(root, height=5, width=70)
input_text.pack(pady=5)

tk.Label(root, text="Select Algorithm").pack()

algorithm_var = tk.StringVar()
algorithm_dropdown = ttk.Combobox(
    root,
    textvariable=algorithm_var,
    values=["AES", "DES", "RSA"],
    state="readonly"
)

algorithm_dropdown.pack()
algorithm_dropdown.current(0)

encrypt_btn = tk.Button(
    root,
    text="Encrypt",
    command=encrypt_text
)

encrypt_btn.pack(pady=10)

tk.Label(root, text="Encrypted Output").pack()

encrypted_text = tk.Text(root, height=6, width=70)
encrypted_text.pack()

decrypt_btn = tk.Button(
    root,
    text="Decrypt",
    command=decrypt_text
)

decrypt_btn.pack(pady=10)

tk.Label(root, text="Decrypted Output").pack()

decrypted_text = tk.Text(root, height=6, width=70)
decrypted_text.pack()

root.mainloop()