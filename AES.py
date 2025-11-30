from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

BLOCK_SIZE = 16  # AES block size in bytes


def aes_encrypt(plaintext, key_str):
    # Key must be 16, 24, or 32 bytes. Here we enforce 16 for simplicity.
    key = key_str.encode("utf-8")
    cipher = AES.new(key, AES.MODE_ECB)

    # Pad plaintext to a multiple of 16 bytes
    padded_text = pad(plaintext.encode("utf-8"), BLOCK_SIZE)
    ciphertext_bytes = cipher.encrypt(padded_text)

    # Return Base64 string for easy viewing/copying
    return base64.b64encode(ciphertext_bytes).decode("utf-8")


def aes_decrypt(ciphertext_b64, key_str):
    key = key_str.encode("utf-8")
    cipher = AES.new(key, AES.MODE_ECB)

    # Decode from Base64
    ciphertext_bytes = base64.b64decode(ciphertext_b64)
    decrypted_padded = cipher.decrypt(ciphertext_bytes)

    # Remove padding and convert back to string
    plaintext = unpad(decrypted_padded, BLOCK_SIZE).decode("utf-8")
    return plaintext


print("What do you want to do?")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1/2): ").strip()

if choice == "1":
    message = input("Enter plaintext message: ")
    key = input("Enter 16-character key for AES: ")

    if len(key) != 16:
        print("Error: Key must be exactly 16 characters long.")
    else:
        encrypted = aes_encrypt(message, key)
        print("Encrypted (Base64):", encrypted)

elif choice == "2":
    ciphertext_b64 = input("Enter ciphertext (Base64): ")
    key = input("Enter 16-character key used for encryption: ")

    if len(key) != 16:
        print("Error: Key must be exactly 16 characters long.")
    else:
        try:
            decrypted = aes_decrypt(ciphertext_b64, key)
            print("Decrypted plaintext:", decrypted)
        except Exception as e:
            print("Decryption failed. Check your key or ciphertext.")
else:
    print("Invalid choice!")
