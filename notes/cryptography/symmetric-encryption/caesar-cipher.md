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

## Cracking the Caesar cipher

- **Problem:** the key space is tiny and the text keeps its shape, so an attacker can find the key without knowing it. There are two approaches.

**1. Brute-force attack**
- There are only 26 possible keys (0 to 25, where 0 changes nothing), so try them all.
- Decrypt with each key in the range 0 to alphabet size minus 1, and check whether the result makes sense.
- The hard part is detecting English, see below.

**Detecting English**
- **Problem:** when cracking a cipher, a program must tell whether a decrypted text is English or not, without a person reading each result.
- **Solution 1, a dictionary:** check whether the words are in a word list. Lists with most English words are available on the web.
- **Solution 2, machine learning:** train a model to detect the language. It works well, but needs a huge training set of English sentences.

**2. Frequency analysis**
- In an English text some letters are more frequent than others: `E`, `A`, `O`, `I` and `T`.
- Shifting all letters by the same key does not change the distribution. It only moves it along the alphabet.
- So count the letters in the cipher text and take the most frequent one. Assume it stands for `E`, and the distance between them is the key.
- Example: if `H` is the most common cipher letter, then `H` minus `E` is 3 places, so the key is probably 3.
- It needs a long enough text. On a short text the guess can be wrong: in `THIS IS A MESSAGE` the most common letter is `S`, not `E`.
- A stronger version tries all keys and keeps the result whose letters are the most common in English.

**Solution:** none inside the cipher. Modern ciphers such as AES have keys with vast numbers of possibilities, and they scramble the letters rather than only shifting them.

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
- Another example: `AAA` with shifts 5, 19, 2 becomes `FTC`. The repeated letter no longer shows.
- OTP rules: the key is truly random, as long as the message, used once only, and kept secret.
- The cost: the key is as long as the message and must be shared safely first. This is the symmetric key-sharing problem again, see [Symmetric encryption](index.md).

## Try it

The code is in the playground notebook: encrypt, decrypt, brute force, frequency analysis, a dictionary check and a language model.

- Notebook: <a href="https://github.com/nokri-mohammed/learning-notes/blob/main/notes/cryptography/playground/caesar.ipynb" target="_blank" rel="noopener">caesar.ipynb</a>. GitHub shows it but does not run it. <a href="https://colab.research.google.com/github/nokri-mohammed/learning-notes/blob/main/notes/cryptography/playground/caesar.ipynb" target="_blank" rel="noopener">Open it in Google Colab</a> to run it.

## Related

- [Vigenère cipher](vigenere-cipher.md): Caesar with a keyword, so each letter has its own shift.
- [Symmetric encryption](index.md): the same idea, with strong modern keys.
- [Encryption and hashing](../hashing-encryption.md)
- [Cryptography](../index.md)
