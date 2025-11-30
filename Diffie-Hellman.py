# Diffie-Hellman Key Exchange

# Step 1: Input public parameters p and g
p = int(input("Enter a prime number p: "))
g = int(input("Enter a primitive root g (mod p): "))

# Step 2: Each user chooses a private key
a = int(input("Enter private key a for User 1 (Alice): "))
b = int(input("Enter private key b for User 2 (Bob): "))

# Step 3: Compute public keys
# A = g^a mod p
# B = g^b mod p
A = pow(g, a, p)
B = pow(g, b, p)

print("\n--- Public Keys ---")
print(f"Alice's public key A = g^a mod p = {A}")
print(f"Bob's public key   B = g^b mod p = {B}")

# Step 4: Compute shared secret
# Alice computes: s1 = B^a mod p
# Bob computes:   s2 = A^b mod p
s1 = pow(B, a, p)
s2 = pow(A, b, p)

print("\n--- Shared Secret Computation ---")
print(f"Alice's computed shared secret  s1 = B^a mod p = {s1}")
print(f"Bob's computed shared secret    s2 = A^b mod p = {s2}")

if s1 == s2:
    print(f"\nShared secret established successfully: {s1}")
else:
    print("\nError: Shared secrets do not match! Check your inputs.")
