---
title: Cryptography
tags: [cryptography, security]
date: 2026-12-18
description: "What cryptography is, and the few things worth remembering: encryption, hashing and why they differ."
---

**Cryptography** is the set of techniques that keep data secret and prove it was not changed, even when it travels or is stored where others can see it.

## Remember

**Two jobs, two tools**

1. **[Encryption and hashing](hashing-encryption.md)**
   - **Problem:** data must be unreadable to others, and changes must be noticed.
   - **Solution:** encryption hides data and can be reversed with a key. Hashing makes a one-way fingerprint that cannot be reversed.
   - Encrypt to hide data. Hash to check data or store passwords.
2. **[Symmetric encryption](symmetric-encryption/index.md)**
   - **Problem:** both sides need the same secret key, and sending it lets anyone copy it.
   - **Solution:** agree the key without sending it (Diffie-Hellman), or lock it with a public key (RSA). Then use the shared key for fast encryption.
   - Classic ciphers, as sub pages:
     - **[Caesar cipher](symmetric-encryption/caesar-cipher.md)**
       - A substitution cipher: shift every letter by a fixed number. The shift is the key.
       - Only 25 shifts exist, so it is broken by trying them all.
       - **Problem:** information leaking, the cipher text still shows patterns. **Solution:** random numbers, which is why the one-time pad exists.
     - **[Vigenère cipher](symmetric-encryption/vigenere-cipher.md)**
       - Caesar with a keyword: each letter gets its own shift.
       - Key space is 26 to the power of the key length, so it is far harder to brute force. It is still breakable.
3. **[Asymmetric encryption](asymmetric-encryption.md)**
   - **Problem:** symmetric needs a secret shared first, and one key per pair of people.
   - **Solution:** one key pair per person. The public key locks, the private key unlocks, and no secret is sent.

## Playground

Notebooks to run and change:
- [Caesar cipher](playground/caesar.ipynb): encrypt, decrypt and cracking.
- [Vigenère cipher](playground/vigenere.ipynb): the keyword version.

## Two tools at a glance

```mermaid
flowchart LR
  P["Plain data"] -->|"encrypt with key"| C["Cipher text"]
  C -->|"decrypt with key"| P
  D["Any data"] -->|"hash"| H["Fixed fingerprint"]
  H -. "cannot go back" .-> D
```

## Related

- [Networking](../networking/index.md): TLS puts encryption on top of TCP.
