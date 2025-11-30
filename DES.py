from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import base64

BLOCK_SIZE = 8  # DES block size is 8 bytes


def des_encrypt(plaintext, key_str):
    # key must be 8 bytes for DES
    key = key_str.encode("utf-8")
    cipher = DES.new(key, DES.MODE_ECB)

    # pad plaintext to be multiple of 8 bytes
    padded_text = pad(plaintext.encode("utf-8"), BLOCK_SIZE)
    ciphertext_bytes = cipher.encrypt(padded_text)

    # encode to base64 for easy display
    return base64.b64encode(ciphertext_bytes).decode("utf-8")


def des_decrypt(ciphertext_b64, key_str):
    key = key_str.encode("utf-8")
    cipher = DES.new(key, DES.MODE_ECB)

    # decode base64 to raw bytes
    ciphertext_bytes = base64.b64decode(ciphertext_b64)
    decrypted_padded = cipher.decrypt(ciphertext_bytes)

    # remove padding
    plaintext = unpad(decrypted_padded, BLOCK_SIZE).decode("utf-8")
    return plaintext


print("What do you want to do?")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1/2): ").strip()

if choice == "1":
    message = input("Enter plaintext message: ")
    key = input("Enter 8-character key for DES: ")

    if len(key) != 8:
        print("Error: Key must be exactly 8 characters long.")
    else:
        encrypted = des_encrypt(message, key)
        print("Encrypted (Base64):", encrypted)

elif choice == "2":
    ciphertext_b64 = input("Enter ciphertext (Base64): ")
    key = input("Enter 8-character key used for encryption: ")

    if len(key) != 8:
        print("Error: Key must be exactly 8 characters long.")
    else:
        try:
            decrypted = des_decrypt(ciphertext_b64, key)
            print("Decrypted plaintext:", decrypted)
        except Exception as e:
            print("Decryption failed. Check your key or ciphertext.")
else:
    print("Invalid choice!")
