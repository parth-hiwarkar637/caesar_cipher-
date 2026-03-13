# Caesar Cipher Encryption Tool (Python)

A simple Python command-line application that encrypts and decrypts messages using the Caesar Cipher technique.

## About the Project

This project implements a classical cryptography method where each letter in a message is shifted by a fixed number of positions in the alphabet.

For example with shift = 3:

HELLO → KHOOR

The program allows users to encrypt or decrypt messages while keeping spaces, punctuation, and letter casing intact.

## Features

* Encrypt messages using Caesar Cipher
* Decrypt encrypted messages
* Preserves uppercase and lowercase letters
* Keeps spaces and punctuation unchanged
* Simple command line interface
* Continuous menu loop for multiple operations

## How It Works

Each letter is converted to its ASCII value using `ord()` and then shifted by a constant value.
The result is converted back to a character using `chr()`.

Modulo (`% 26`) ensures the alphabet wraps correctly.

Example:
A + 3 → D
X + 3 → A

## Technologies Used

* Python
* String manipulation
* Loops and conditionals
* ASCII conversion (`ord`, `chr`)

## How to Run

1. Clone the repository
2. Run the Python file

```bash
python caesar_cipher.py
```

3. Choose an option from the menu:

* Encrypt a message
* Decrypt a message
* Exit

## Learning Outcomes

This project helped practice:

* Python functions
* String iteration
* ASCII manipulation
* Conditional logic
* Building CLI applications

## Future Improvements

* Custom shift values
* File encryption support
* Graphical interface (Tkinter)
