---
title: Caesar cipher
tags: [cryptography, cipher, symmetric]
date: 2026-12-19
description: A substitution cipher that shifts every letter by a fixed number. Simple to learn, and easy to break.
---

**Core:** The Caesar cipher is a substitution cipher: every letter of the plaintext is shifted by the same fixed number of places in the alphabet. The shift number is the key.

## How it works

- Pick a shift, for example 3. Replace each letter with the one 3 places later. After Z, wrap round to A.
- Decrypt by shifting back by the same number.
- It is symmetric: the same key (the shift) encrypts and decrypts.

```
plain:   A B C D E F ... X Y Z
shift 3: D E F G H I ... A B C
```

- Example with shift 3: `HELLO` becomes `KHOOR`.
  - H to K, E to H, L to O, L to O, O to R.
- Spaces and punctuation are usually left as they are.
- ROT13 is a shift of 13. Applying it twice gives the original text.

## Why it is weak

- **Problem:** there are only 25 possible shifts. An attacker tries all of them (brute force) and reads the one that makes sense, in seconds.
- Letters keep their frequency: in English, `E` is the most common letter, so the most common letter in the cipher text is probably `E` shifted.
- **Solution:** none inside the cipher. Modern ciphers such as AES have keys with vast numbers of possibilities, and they scramble the letters rather than only shifting them.

## Example (Python)

```python
from string import ascii_lowercase, ascii_uppercase

def shift_char(char, key):
    """Shift one letter along its alphabet, wrapping after Z or z."""
    if char in ascii_uppercase:
        alphabet = ascii_uppercase
    elif char in ascii_lowercase:
        alphabet = ascii_lowercase
    else:
        return char  # not a letter, leave it

    position = alphabet.index(char)
    new_position = (position + key) % 26  # % 26 wraps Z round to A
    return alphabet[new_position]


def caesar_encrypt(text, key):
    result = ""
    for char in text:
        new_char = shift_char(char, key)
        result = result + new_char
    return result


def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)  # shift back by the same key

message = "THIS IS A MESSAGE"
cipher_text = caesar_encrypt(message, 3)
print(message, "->", cipher_text)                    # THIS IS A MESSAGE -> WKLV LV D PHVVDJH
print(cipher_text, "->", caesar_decrypt(cipher_text, 3))
```

- `shift_char` finds the letter's position in the alphabet, adds the key, and picks the letter at the new position.
- `% 26` wraps `Z` round to `A`. Spaces and punctuation are left alone.
- Decrypting is the same shift with a negative key, which is why the cipher is symmetric.
- Try it yourself in the cryptography playground:
  - Notebook: [caesar.ipynb](playground/caesar.ipynb). GitHub shows it but does not run it. [Open it in Google Colab](https://colab.research.google.com/github/nokri-mohammed/learning-notes/blob/main/notes/cryptography/playground/caesar.ipynb) to run it (works once published).
  - Script: [caesar.py](playground/caesar.py). Run `python3 caesar.py` for the demo, `python3 caesar.py "HELLO" -k 3` to encrypt, add `-d` to decrypt, or use `--crack` to try all 25 keys.

## Related

- [Symmetric encryption](symmetric-encryption.md): the same idea, with strong modern keys.
- [Encryption and hashing](hashing-encryption.md)
- [Cryptography](index.md)
