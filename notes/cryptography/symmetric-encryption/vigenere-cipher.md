---
title: Vigenère cipher
tags: [cryptography, cipher, symmetric]
date: 2026-12-20
description: Caesar with a keyword, so each letter gets its own shift. A much bigger key space, but still breakable.
---

**Core:** The Vigenère cipher is a Caesar cipher with a keyword: instead of one shift for the whole text, each letter of the key gives the shift for one letter of the message, and the key repeats.

## How it works

- **Problem:** in Caesar, every letter uses the same shift, so letter patterns leak.
- **Solution:** use a keyword. Each key letter is a shift (A=0, B=1, C=2, and so on). Repeat the keyword along the message.

```
message:  A  T  T  A  C  K
keyword:  L  E  M  O  N  L     (LEMON, repeated)
shift:   +11 +4 +12 +14 +13 +11
cipher:   L  X  F  O  P  V
```

- The two `T`s become `X` and `F`, so the repeated letter no longer shows. Caesar leaked this.
- Decrypt by shifting back with the same keyword. It is symmetric.

## Why it is more secure than Caesar

- Caesar has a single value as the key. Vigenère has as many values as there are letters in the key.
- The size of the key space is `26 ^ (size of the key)`.

```
key length   key space
1 (Caesar)   26
5            11,881,376
10           141,167,095,653,376
```

- Brute force gets much harder: every extra key letter multiplies the work by 26.
- The same plain letter becomes different cipher letters, so simple frequency analysis on the whole text no longer works.

## Why it is still weak

- **Problem:** the key repeats, so the shifts repeat.
- An attacker finds the key length, then splits the text into that many columns. Each column is a plain Caesar cipher, broken by frequency analysis.
- **Solution:** a random key as long as the message, used once. That is the one-time pad, see [Caesar cipher](caesar-cipher.md).

## Try it

- Notebook: <a href="https://github.com/nokri-mohammed/learning-notes/blob/main/notes/cryptography/playground/vigenere.ipynb" target="_blank" rel="noopener">vigenere.ipynb</a>. GitHub shows it but does not run it. <a href="https://colab.research.google.com/github/nokri-mohammed/learning-notes/blob/main/notes/cryptography/playground/vigenere.ipynb" target="_blank" rel="noopener">Open it in Google Colab</a> to run it.

## Related

- [Caesar cipher](caesar-cipher.md): the single-shift version.
- [Symmetric encryption](index.md)
- [Cryptography](../index.md)
