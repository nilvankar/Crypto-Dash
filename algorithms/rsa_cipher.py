# =============================================================
#  RSA CIPHER  (Rivest–Shamir–Adleman)
#  An asymmetric encryption algorithm.
#
#  Key Concepts:
#   - Pick two large primes  p  and  q
#   - Compute  n = p * q          (modulus, part of both keys)
#   - Compute  φ(n) = (p-1)(q-1)  (Euler's totient)
#   - Choose   e  such that 1 < e < φ(n) and gcd(e, φ(n)) = 1
#   - Compute  d = e⁻¹ mod φ(n)   (modular inverse of e)
#
#   Public  key  = (e, n)  → used to ENCRYPT
#   Private key  = (d, n)  → used to DECRYPT
#
#   Encrypt: C = M^e mod n
#   Decrypt: M = C^d mod n
#
#  NOTE: This is an *educational* RSA. Real-world RSA uses
#        much larger primes (2048+ bits) and padding schemes.
# =============================================================

import math
import random


# ------------------------------------------------------------------
# 1. PRIME NUMBER UTILITIES
# ------------------------------------------------------------------

def is_prime(n: int) -> bool:
    """
    Check whether n is a prime number using trial division.
    Works well for small numbers used in educational demos.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # Only check odd divisors up to √n
    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def generate_prime(min_val: int = 200, max_val: int = 500) -> int:
    """
    Randomly pick a prime in [min_val, max_val].
    Keeps trying until it finds one.
    """
    while True:
        candidate = random.randrange(min_val, max_val)
        if is_prime(candidate):
            return candidate


# ------------------------------------------------------------------
# 2. MATH UTILITIES
# ------------------------------------------------------------------

def gcd(a: int, b: int) -> int:
    """Greatest Common Divisor via Euclidean algorithm."""
    while b:
        a, b = b, a % b
    return a


def extended_gcd(a: int, b: int):
    """
    Extended Euclidean Algorithm.
    Returns (gcd, x, y) such that:  a*x + b*y = gcd(a, b)
    """
    if a == 0:
        return b, 0, 1
    g, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return g, x, y


def mod_inverse(e: int, phi: int) -> int:
    """
    Compute the modular inverse of e modulo phi.
    i.e., find d such that (e * d) % phi == 1

    This is the core of private-key generation in RSA.
    """
    _, x, _ = extended_gcd(e % phi, phi)
    return (x % phi + phi) % phi   # Ensure result is positive


# ------------------------------------------------------------------
# 3. KEY GENERATION
# ------------------------------------------------------------------

def generate_keys(seed: int = None):
    """
    Generate an RSA public/private key pair.

    Args:
        seed : Optional integer seed for reproducible keys.

    Returns:
        A dict with keys: 'public_key', 'private_key', 'p', 'q', 'n', 'phi', 'e', 'd'
    """
    if seed is not None:
        random.seed(seed)

    # Step 1: Pick two distinct primes
    p = generate_prime(200, 500)
    q = generate_prime(200, 500)
    while q == p:
        q = generate_prime(200, 500)

    # Step 2: Compute n and phi(n)
    n = p * q
    phi = (p - 1) * (q - 1)

    # Step 3: Choose e — commonly 65537, but we fallback if needed
    e = 65537
    if e >= phi or gcd(e, phi) != 1:
        # Find smallest valid e > 1
        e = 3
        while e < phi and gcd(e, phi) != 1:
            e += 2

    # Step 4: Compute d (private exponent)
    d = mod_inverse(e, phi)

    return {
        "public_key":  (e, n),
        "private_key": (d, n),
        "p": p, "q": q,
        "n": n, "phi": phi,
        "e": e, "d": d,
    }


# ------------------------------------------------------------------
# 4. ENCRYPT / DECRYPT
# ------------------------------------------------------------------

def encrypt(plaintext: str, public_key: tuple) -> str:
    """
    Encrypt plaintext using the RSA public key.

    Each character is treated as its ASCII integer value (M),
    and encrypted as:  C = M^e mod n

    The output is a space-separated string of integers,
    one per character.  e.g.  "Hi" → "9302 7134"

    Args:
        plaintext  : The original text.
        public_key : Tuple (e, n).

    Returns:
        Space-separated ciphertext integers.
    """
    e, n = public_key
    encrypted_nums = []

    for char in plaintext:
        m = ord(char)          # ASCII value of character
        if m >= n:
            # Safety check: n must be larger than the char code
            raise ValueError(
                f"Character '{char}' (ASCII {m}) is too large for n={n}. "
                "Regenerate keys with larger primes."
            )
        c = pow(m, e, n)       # Python's built-in pow(base, exp, mod) is efficient
        encrypted_nums.append(str(c))

    return ' '.join(encrypted_nums)


def decrypt(ciphertext: str, private_key: tuple) -> str:
    """
    Decrypt an RSA-encrypted string using the private key.

    Each space-separated number C is decrypted as:  M = C^d mod n
    then converted back to a character via chr(M).

    Args:
        ciphertext  : Space-separated encrypted integers.
        private_key : Tuple (d, n).

    Returns:
        Original plaintext string.
    """
    d, n = private_key
    decrypted_chars = []

    for token in ciphertext.strip().split():
        try:
            c = int(token)
            m = pow(c, d, n)   # Decrypt
            decrypted_chars.append(chr(m))
        except (ValueError, OverflowError):
            # Skip any malformed tokens
            continue

    return ''.join(decrypted_chars)