# Pollux Cipher Program

## Introduction

The **Pollux Cipher Program** encodes and decodes inputted plaintext and ciphertext using the **Pollux Cipher**.
This program was created for CMSC 191 - Data Security and Cryptography.

## Background

The Pollux Cipher is a fractional substitution cipher based on the Morse telegraph alphabet. It encodes the plaintext into its equivalent Morse symbols (dot, dash, space/separator) and then substitute each Morse symbol with a character through homophonic substitution. Read more about the cipher in the ([group's paper](https://drive.google.com/file/d/10y4mOe11w_nsMCTH9kwabgwV6AIhegNQ/view?usp=sharing)).

## Prerequisites

- Python: `v3.11` or higher
- pip `v21.0` or higher

## Installation

1. MorseCodePy

    ```bash
    pip install MorseCodePy
    ```

## Keyless Decoding: MCMC

When decoding without knowing the keys (`D` -> `N`), the program uses a Markov Chain Monte Carlo (Metropolis) algorithm with greedy Morse decoding and an English n-gram scoring model to estimate the keys and plaintext (Kocmánek, 2013).

### Limitations & Requirements for Accurate Results

MCMC is a statistical attack rather than an exact lookup, as a result, it only works reliably under the following conditions:

- The n-gram scorer is tuned for standard English letter patterns. Non-English words, abbreviations, numbers, and punctuation in the plaintext will reduce accuracy.
- Ciphertexts must be long enough for symbols to repeat and form detectable Morse and English patterns:
  - Use ciphertexts of 60–100+ characters (~20–35+ English plaintext characters). In the keys, there must be 3-10 unique symbols used.
  - Since the larger keyspace spreads patterns across 36 symbols, use ciphertexts of 300–450+ characters (~90–150+ English plaintext characters).
- At the minimum, ciphertexts must contain at least 3 unique characters to map to dashes (`-`), dots (`.`), and spaces (` `).
- Always use keyed decoding (`D` -> `Y`), which works accurately for any message length, language, number, or punctuation supported by `MorseCodePy`.

### Working Example

Run `python main.py`, select **`D` (Decode)**, then **`N` (do not know the keys)**, and paste this sample ciphertext:

```text
07345683971240856193472506813297045683149201752081697342580129063178420195627018320495637812094561738425970863459678314596270134825019726380129014
```

Expected output:

```text
Estimated Dash key: 012
Estimated Dot key: 3456
Estimated Space key: 789
Decoded plaintext: the quick brown fox jumps over the lazy dog
```

### References

- Chen, J., & Rosenthal, J. S. (2010). *Decrypting Classical Cipher Text Using Markov Chain Monte Carlo*. University of Toronto.
- dCode. (n.d.-b). *Pollux Cipher*. dCode. https://www.dcode.fr/pollux-cipher
- Diaconis, P. (2009). *The Markov Chain Monte Carlo Revolution*. Bulletin of the American Mathematical Society, 46(2), 179–205.
- Kocmánek, T. (2013). *MCMC Decryption* (Bachelor's thesis, Czech Technical University in Prague).