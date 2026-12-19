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

⚠️ **Information leaking:** the cipher text still gives away information about the message. In Caesar, common letters stay common, only under another name, so we can analyse the cipher text and crack it.

- **Fix:** use random numbers, so every letter gets its own random shift. This is the **one-time pad (OTP)**.
- It only works if the key is truly random, at least as long as the message, kept secret and used once.
- Example: `AAA` with shifts 5, 19, 2 becomes `FTC`. The repeated letter no longer shows.

## Information leaking

- **Problem:** we can crack the Caesar cipher because the cipher text reveals something about the cryptosystem. This is called **information leaking**. Because of it we can analyse cipher texts and crack the cipher.
- What leaks in the Caesar cipher:
  - The same plain letter always becomes the same cipher letter, so the pattern of the text survives. In `HELLO` to `KHOOR`, the two `L`s both become `O`.
  - Letter frequencies survive, so `E` is still the most common letter.
  - There are only 25 keys to try.
- **Solution:** random numbers. Instead of one fixed shift, shift every letter by a different random number. This is why the **one-time pad (OTP)** came to be.

```
Caesar, key 3 for every letter      One-time pad, a random shift per letter
H E L L O                           H E L L O
+3 +3 +3 +3 +3                      +5 +2 +9 +1 +7
K H O O R   (L, L -> O, O: leak)    M G U M V   (L, L -> U, M: no pattern)
```

- With no pattern left, there is nothing to analyse, and every key is equally likely.
- OTP rules: the key is truly random, as long as the message, used once only, and kept secret.
- The cost: the key is as long as the message and must be shared safely first. This is the symmetric key-sharing problem again, see [Symmetric encryption](symmetric-encryption.md).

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

## Frequency analysis (Python)

- Count on English: `E`, `T` and `A` are common, `Q` and `Z` are rare.
- Decrypt with all 25 keys, add up how common each result's letters are, and keep the highest score.
- "The most common letter is `E`" is the quicker shortcut, but it fails on `THIS IS A MESSAGE`, where `S` is the most common letter.
- It is a guess: very short or unusual text can fool it.

This carries on from the example above. `brute_force` tries every key.

```python
def brute_force(cipher_text):
    results = []
    for key in range(1, 26):
        plain_text = caesar_decrypt(cipher_text, key)
        results.append((key, plain_text))
    return results

# How often each letter appears in typical English text, in percent
ENGLISH_FREQUENCY = {
    "A": 8.2, "B": 1.5, "C": 2.8, "D": 4.3, "E": 12.7, "F": 2.2, "G": 2.0,
    "H": 6.1, "I": 7.0, "J": 0.15, "K": 0.77, "L": 4.0, "M": 2.4, "N": 6.7,
    "O": 7.5, "P": 1.9, "Q": 0.095, "R": 6.0, "S": 6.3, "T": 9.1, "U": 2.8,
    "V": 0.98, "W": 2.4, "X": 0.15, "Y": 2.0, "Z": 0.074,
}


def english_score(text):
    """The higher the score, the more common the letters are in English."""
    score = 0
    for char in text.upper():
        if char in ENGLISH_FREQUENCY:
            score = score + ENGLISH_FREQUENCY[char]
    return score


def frequency_analysis(cipher_text):
    """Return the (key, text) that looks most like English."""
    best_key = 0
    best_text = cipher_text
    best_score = -1
    for key, plain_text in brute_force(cipher_text):
        score = english_score(plain_text)
        if score > best_score:
            best_key = key
            best_text = plain_text
            best_score = score
    return best_key, best_text

print(frequency_analysis(cipher_text))               # (3, 'THIS IS A MESSAGE')
```

## Related

- [Symmetric encryption](symmetric-encryption.md): the same idea, with strong modern keys.
- [Encryption and hashing](hashing-encryption.md)
- [Cryptography](index.md)
