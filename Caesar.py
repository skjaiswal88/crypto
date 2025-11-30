def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


print("What do you want to do?")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1/2): ")

message = input("Enter your message: ")
shift = int(input("Enter shift value (e.g., 3): "))

if choice == "1":
    encrypted = caesar_encrypt(message, shift)
    print("Encrypted message:", encrypted)

elif choice == "2":
    decrypted = caesar_decrypt(message, shift)
    print("Decrypted message:", decrypted)

else:
    print("Invalid choice!")
