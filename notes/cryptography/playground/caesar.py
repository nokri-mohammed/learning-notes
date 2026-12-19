"""Caesar cipher: shift every letter by a fixed number (the key).

Run:  python3 caesar.py                      demo
      python3 caesar.py "HELLO" -k 3         encrypt
      python3 caesar.py "KHOOR" -k 3 -d      decrypt
      python3 caesar.py "KHOOR" --crack      try all 25 keys
"""

import argparse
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


def brute_force(cipher_text):
    """Return (key, text) for all 25 keys. Read the one that makes sense."""
    results = []
    for key in range(1, 26):
        plain_text = caesar_decrypt(cipher_text, key)
        results.append((key, plain_text))
    return results


def main():
    parser = argparse.ArgumentParser(description="Caesar cipher")
    parser.add_argument("text", nargs="?", help="text to work on (omit for a demo)")
    parser.add_argument("-k", "--key", type=int, default=3, help="shift (default: 3)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("-d", "--decrypt", action="store_true", help="decrypt the text")
    mode.add_argument("--crack", action="store_true", help="try all 25 keys")
    args = parser.parse_args()

    if args.text is None:
        if args.decrypt or args.crack:
            parser.error("give the text to decrypt or crack")
        message = "THIS IS A MESSAGE"
        cipher_text = caesar_encrypt(message, args.key)
        print(message, "->", cipher_text)
        print(cipher_text, "->", caesar_decrypt(cipher_text, args.key))
    elif args.crack:
        for key, plain_text in brute_force(args.text):
            print(f"{key:2} {plain_text}")
    elif args.decrypt:
        print(caesar_decrypt(args.text, args.key))
    else:
        print(caesar_encrypt(args.text, args.key))


if __name__ == "__main__":
    main()
