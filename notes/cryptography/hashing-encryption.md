---
title: Encryption and hashing
tags: [cryptography, hashing, encryption]
date: 2026-12-18
description: Encryption hides data and can be reversed with a key. Hashing makes a one-way fingerprint to check data and store passwords.
---

**Core:** Encryption is two-way: a key scrambles data and a key unscrambles it, to keep it secret. Hashing is one-way: it makes a fixed-size fingerprint that cannot be reversed, to check data or store passwords.

## The problem and the two tools

- **Problem:** you send or store data, and need two things: nobody else can read it, and nobody can change it without you noticing.
- **Solution:** encryption for secrecy, hashing for integrity.

## Encryption

- Scrambles data with a key. The right key turns it back.
- Symmetric: one shared key does both jobs. Fast. Example: AES.
- Asymmetric: a key pair, a public key and a private key. Slower. Example: RSA.
- In practice both are combined: first agree a shared key, then symmetric encryption carries the data. HTTPS does this.
- Details: [Symmetric encryption](symmetric-encryption/index.md) (and how two sides get the same key safely) and [Asymmetric encryption](asymmetric-encryption.md).

## Hashing

- Turns any data into a fixed-size fingerprint. It cannot be reversed.
- The same input always gives the same hash. A tiny change gives a completely different hash.
- Check a download: the site shows its SHA-256 hash, you hash your copy, and a match proves it is unchanged.
- Passwords: the server stores only the hash and compares hashes at login.
  - **Problem:** equal passwords give equal hashes, and fast hashes can be guessed in bulk.
  - **Solution:** a salt (random extra data per user) and a slow hash such as bcrypt or Argon2.
- Avoid MD5 and SHA-1: they are broken.

## Picture

```mermaid
flowchart LR
  P["Plain data"] -->|"encrypt with key"| C["Cipher text"]
  C -->|"decrypt with key"| P
  D["Any data"] -->|"hash"| H["Fixed fingerprint"]
  H -. "cannot go back" .-> D
```

## Example (Node)

`crypto.createHash('sha256').update(data).digest('hex')` is hashing. `crypto.createCipheriv(...)` is encryption.

## Related

- [Symmetric encryption](symmetric-encryption/index.md)
- [Asymmetric encryption](asymmetric-encryption.md)
- [Cryptography](index.md)
- [Networking](../networking/index.md): TLS uses both.
