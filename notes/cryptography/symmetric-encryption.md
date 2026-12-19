---
title: Symmetric encryption
tags: [cryptography, encryption, symmetric]
date: 2026-12-18
description: One shared key encrypts and decrypts. Fast, but both sides need the same key, so getting it safely is the hard part.
---

**Core:** Symmetric encryption uses one single key for both encrypting and decrypting. It is fast, but both sides must hold the same secret key, so sharing it safely is the hard part.

## How it works

- One key does both jobs: lock with it, unlock with the same one.
- It is called a shared key because both sides must have the same copy and keep it secret.
- Fast, so it carries the real data. Example: AES.
- The oldest example is the [Caesar cipher](caesar-cipher.md): shift every letter by a fixed number. The shift is the key, and it is far too easy to break.
- Anyone who gets the key can read everything.
- **Problem:** every pair of people needs its own key, so keys grow with pairs: n x (n-1) / 2. 10 people need 45 keys, 1,000 people need about 500,000. Asymmetric encryption fixes this with one key pair per person: [Asymmetric encryption](asymmetric-encryption.md).

## Getting the shared key safely

- **Problem:** two sides need the same key, but an eavesdropper sees everything sent over the network. Sending the key in the clear lets anyone copy it.
- **Solution 1, key exchange (Diffie-Hellman):** both sides compute the same key without ever sending it.
  - Each side keeps a private number and sends a public value made from it.
  - Each combines the other's public value with its own private number, and both get the same key.
  - An observer sees only the public values and cannot work out the key.
  - Analogy: both mix a secret colour into a shared base colour and swap the mixes. Each adds their own secret colour again, and both get the same final colour.
  - TLS today uses this (ECDHE).
- **Solution 2, encrypt the key with a public key (RSA):** one side makes a random key and locks it with the other's public key. Only the other side's private key opens it.

## Asymmetric in one line

- A key pair: the public key is shared and encrypts, the private key never leaves its owner and decrypts. No secret is sent. It is slower, so it is used to agree the key, not to carry the data. Details: [Asymmetric encryption](asymmetric-encryption.md).

## Picture

```mermaid
flowchart LR
  A["Side A"] -->|"public value"| B["Side B"]
  B -->|"public value"| A
  A --> K1["Same shared key"]
  B --> K2["Same shared key"]
  K1 -->|"fast symmetric encryption"| D["Data"]
```

## Related

- [Asymmetric encryption](asymmetric-encryption.md)
- [Encryption and hashing](hashing-encryption.md)
- [Cryptography](index.md)
- [Networking](../networking/index.md): TLS does this key exchange, then encrypts with the shared key.
