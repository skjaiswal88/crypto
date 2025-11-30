from math import gcd

# Extended Euclidean Algorithm
def egcd(a, b):
    if a == 0:
        return b, 0, 1
    g, y, x = egcd(b % a, a)
    return g, x - (b // a) * y, y

# Modular inverse of e mod phi
def mod_inverse(e, phi):
    g, x, y = egcd(e, phi)
    if g != 1:
        return None  # inverse doesn't exist
    return x % phi

def rsa_encrypt(plaintext, e, n):
    cipher_ints = []
    for ch in plaintext:
        m = ord(ch)              # convert char to ASCII
        c = pow(m, e, n)         # c = m^e mod n
        cipher_ints.append(str(c))
    return " ".join(cipher_ints) # space-separated integers

def rsa_decrypt(ciphertext_str, d, n):
    parts = ciphertext_str.split()
    chars = []
    for part in parts:
        c = int(part)
        m = pow(c, d, n)         # m = c^d mod n
        chars.append(chr(m))     # ASCII back to char
    return "".join(chars)


print("What do you want to do?")
print("1. Encrypt")
print("2. Decrypt")
choice = input("Enter your choice (1/2): ").strip()

# Common input: RSA parameters
p = int(input("Enter prime number p: "))
q = int(input("Enter prime number q: "))
e = int(input("Enter public exponent e (coprime with (p-1)(q-1)): "))

n = p * q
phi = (p - 1) * (q - 1)

d = mod_inverse(e, phi)
if d is None:
    print("Invalid e: modular inverse does not exist. gcd(e, phi) must be 1.")
else:
    print(f"Computed n = {n}")
    print(f"Computed phi(n) = {phi}")
    print(f"Computed private exponent d = {d}")

    if choice == "1":
        # ENCRYPT
        plaintext = input("Enter plaintext message: ")
        ciphertext = rsa_encrypt(plaintext, e, n)
        print("Ciphertext (space-separated integers):", ciphertext)

    elif choice == "2":
        # DECRYPT
        ciphertext_str = input("Enter ciphertext (space-separated integers): ")
        plaintext = rsa_decrypt(ciphertext_str, d, n)
        print("Decrypted plaintext:", plaintext)

    else:
        print("Invalid choice!")
