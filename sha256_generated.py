
K = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
]

H_INIT = [
    0x6a09e667,
    0xbb67ae85,
    0x3c6ef372,
    0xa54ff53a,
    0x510e527f,
    0x9b05688c,
    0x1f83d9ab,
    0x5be0cd19,
]


def rotr(value, bits):
    return ((value >> bits) | (value << (32 - bits))) & 0xffffffff


def sha256_bytes(data):
    if isinstance(data, str):
        message = bytearray(data.encode("utf-8"))
    else:
        message = bytearray(data)

    bit_length = len(message) * 8
    message.append(0x80)
    while (len(message) % 64) != 56:
        message.append(0x00)
    message.extend(bit_length.to_bytes(8, byteorder="big"))

    h0, h1, h2, h3, h4, h5, h6, h7 = H_INIT

    for chunk_start in range(0, len(message), 64):
        chunk = message[chunk_start:chunk_start + 64]
        w = [0] * 64
        for i in range(16):
            w[i] = int.from_bytes(chunk[i * 4:(i + 1) * 4], byteorder="big")
        for i in range(16, 64):
            s0 = (
                rotr(w[i - 15], 7)
                ^ rotr(w[i - 15], 18)
                ^ (w[i - 15] >> 3)
            )
            s1 = (
                rotr(w[i - 2], 17)
                ^ rotr(w[i - 2], 19)
                ^ (w[i - 2] >> 10)
            )
            w[i] = (w[i - 16] + s0 + w[i - 7] + s1) & 0xffffffff

        a = h0
        b = h1
        c = h2
        d = h3
        e = h4
        f = h5
        g = h6
        h = h7

        for i in range(64):
            s1_round = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25)
            ch = (e & f) ^ ((~e) & g)
            temp1 = (h + s1_round + ch + K[i] + w[i]) & 0xffffffff
            s0_round = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22)
            maj = (a & b) ^ (a & c) ^ (b & c)
            temp2 = (s0_round + maj) & 0xffffffff

            h = g
            g = f
            f = e
            e = (d + temp1) & 0xffffffff
            d = c
            c = b
            b = a
            a = (temp1 + temp2) & 0xffffffff

        h0 = (h0 + a) & 0xffffffff
        h1 = (h1 + b) & 0xffffffff
        h2 = (h2 + c) & 0xffffffff
        h3 = (h3 + d) & 0xffffffff
        h4 = (h4 + e) & 0xffffffff
        h5 = (h5 + f) & 0xffffffff
        h6 = (h6 + g) & 0xffffffff
        h7 = (h7 + h) & 0xffffffff

    return "".join(f"{val:08x}" for val in [h0, h1, h2, h3, h4, h5, h6, h7])


def avalanche_diff(text_a, text_b):
    hash_a = sha256_bytes(text_a)
    hash_b = sha256_bytes(text_b)
    val_a = int(hash_a, 16)
    val_b = int(hash_b, 16)
    xor_val = val_a ^ val_b
    changed_bits = 0
    while xor_val:
        changed_bits += xor_val & 1
        xor_val >>= 1
    return {
        "hash_a": hash_a,
        "hash_b": hash_b,
        "changed_bits": changed_bits,
        "total_bits": 256,
    }


if __name__ == "__main__":
    demo = avalanche_diff("abc", "abd")
    print("SHA-256(''):   ", sha256_bytes(""))
    print("SHA-256('abc'):", demo["hash_a"])
    print("SHA-256('abd'):", demo["hash_b"])
    print(f"Avalanche effect: {demo['changed_bits']}/{demo['total_bits']} bits changed")
