# Pure Python SHA-1 implementation (NO hashlib)

def left_rotate(n, b):
    """Left rotate a 32-bit integer n by b bits."""
    return ((n << b) | (n >> (32 - b))) & 0xffffffff


def sha1(message):
    # Pre-processing
    message = message.encode()  # convert string to bytes
    original_len_bits = len(message) * 8

    # Step 1: append the bit '1' to the message
    message += b'\x80'

    # Step 2: append 0 <= k < 512 bits so that (message length) % 512 == 448
    while (len(message) * 8) % 512 != 448:
        message += b'\x00'

    # Step 3: append original length as a 64-bit big-endian integer
    message += original_len_bits.to_bytes(8, byteorder='big')

    # Initial SHA-1 hash values
    h0 = 0x67452301
    h1 = 0xEFCDAB89
    h2 = 0x98BADCFE
    h3 = 0x10325476
    h4 = 0xC3D2E1F0

    # Process message in 512-bit chunks
    for chunk_index in range(0, len(message), 64):
        chunk = message[chunk_index:chunk_index + 64]

        # Break chunk into sixteen 32-bit words
        w = [int.from_bytes(chunk[i:i+4], 'big') for i in range(0, 64, 4)]

        # Extend to 80 words
        for i in range(16, 80):
            w.append(left_rotate(w[i-3] ^ w[i-8] ^ w[i-14] ^ w[i-16], 1))

        # Initialize hash value for this chunk
        a, b, c, d, e = h0, h1, h2, h3, h4

        # Main loop (80 rounds)
        for i in range(80):
            if 0 <= i <= 19:
                f = (b & c) | (~b & d)
                k = 0x5A827999
            elif 20 <= i <= 39:
                f = b ^ c ^ d
                k = 0x6ED9EBA1
            elif 40 <= i <= 59:
                f = (b & c) | (b & d) | (c & d)
                k = 0x8F1BBCDC
            else:  # 60–79
                f = b ^ c ^ d
                k = 0xCA62C1D6

            temp = (left_rotate(a, 5) + f + e + k + w[i]) & 0xffffffff
            e = d
            d = c
            c = left_rotate(b, 30)
            b = a
            a = temp

        # Add this chunk's hash to result
        h0 = (h0 + a) & 0xffffffff
        h1 = (h1 + b) & 0xffffffff
        h2 = (h2 + c) & 0xffffffff
        h3 = (h3 + d) & 0xffffffff
        h4 = (h4 + e) & 0xffffffff

    # Produce the final hex digest
    return ''.join(format(x, '08x') for x in [h0, h1, h2, h3, h4])


# -------- MAIN PROGRAM --------
text = input("Enter a string to compute SHA-1 digest: ")
digest = sha1(text)
print("SHA-1 Hex Digest:", digest)
