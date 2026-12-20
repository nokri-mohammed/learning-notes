---
title: Asymmetric encryption
tags: [cryptography, encryption, asymmetric]
date: 2026-12-18
description: A key pair, a public key that locks and a private key that unlocks. No secret is sent, and each person needs only one pair.
---

**Core:** Asymmetric encryption gives each person a key pair: a public key that anyone can use to lock (encrypt), and a private key, kept secret, that is the only thing that can unlock (decrypt). No secret has to be sent.

## The problem it solves

- **Problem 1, key sharing:** symmetric needs both sides to hold the same secret key, and sending it over the internet risks losing it.
- **Problem 2, key count:** with symmetric, every pair of people needs its own key: n x (n-1) / 2. 10 people need 45 keys, 1,000 people need about 500,000.
- **Solution:** each person makes one key pair. The public key is shared with everyone, the private key never leaves its owner. 1,000 people need 1,000 pairs.

```
SYMMETRIC (one key per pair)      ASYMMETRIC (one pair per person)
A--k1--B  A--k2--C  A--k3--D      A: public(A) + private(A)
B--k4--C  B--k5--D  C--k6--D      B: public(B) + private(B)
6 keys for 4 people               4 pairs for 4 people
```

## The rule

- The public key locks, the private key unlocks.
- Each side needs only the other's public key. No secret travels.
- The sender cannot decrypt their own message: they hold only the other's public key.
- Analogy: a padlock. Bob hands out open padlocks (public key). Anyone can snap one shut, only Bob has the key that opens it.

## A sends a secret to B

1. A gets B's public key. It is public, so B can post it anywhere.
2. A encrypts the message with it.
3. A sends the cipher text. Anyone watching sees only scrambled data.
4. B decrypts it with B's private key.

To send to C instead, A uses C's public key. B replies the same way, with A's public key.

```mermaid
sequenceDiagram
  participant A
  participant B
  B->>A: public key of B
  A->>A: encrypt with public key of B
  A->>B: cipher text
  B->>B: decrypt with private key of B
```

## The catch

- **Problem:** A must be sure the public key really belongs to B. An attacker could hand A their own key instead.
- **Solution:** certificates, which bind a public key to an owner and are vouched for by a trusted authority. TLS uses them.

## Other use: signatures

- The pair also works the other way round: sign with the private key, check with the public key.
- Only the owner could have signed it, and anyone can verify it. Cryptocurrency payments work like this: it proves who made it, rather than hiding it.

## In practice

- Asymmetric is slow, so it is used to agree a shared key, and symmetric encryption carries the data. See [Symmetric encryption](symmetric-encryption/index.md) for how the key is agreed.

## Related

- [Symmetric encryption](symmetric-encryption/index.md)
- [Encryption and hashing](hashing-encryption.md)
- [Cryptography](index.md)
- [Networking](../networking/index.md): TLS uses both.
