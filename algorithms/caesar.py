# =============================================================
#  CAESAR CIPHER
#  One of the oldest known encryption techniques.
#  Each letter is shifted by a fixed number (the "key").
#
#  Example: shift=3  →  A→D, B→E, Z→C
#  Only letters are shifted; numbers & symbols stay as-is.
# =============================================================


def encrypt(plaintext: str, shift: int) -> str:
    """
    Encrypt plaintext using Caesar Cipher.

    Args:
        plaintext : The original readable text.
        shift     : How many positions to shift each letter (0–25).

    Returns:
        Encrypted ciphertext string.
    """
    shift = shift % 26          # Wrap-around: shift=27 is same as shift=1
    result = []

    for char in plaintext:
        if char.isalpha():
            # Keep the case: 'A'=65 for upper, 'a'=97 for lower
            base = ord('A') if char.isupper() else ord('a')
            # Shift and wrap around the 26-letter alphabet
            encrypted_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(encrypted_char)
        else:
            # Digits, spaces, punctuation — leave unchanged
            result.append(char)

    return ''.join(result)


def decrypt(ciphertext: str, shift: int) -> str:
    """
    Decrypt a Caesar-encrypted string.

    Decryption is just encryption with the *negative* shift.
    shift=3 encrypt → shift=3 decrypt (which is shift=-3 or shift=23).

    Args:
        ciphertext : The encrypted string.
        shift      : The same shift value used during encryption.

    Returns:
        Original plaintext string.
    """
    return encrypt(ciphertext, -shift)