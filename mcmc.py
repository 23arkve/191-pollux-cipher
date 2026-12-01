import math
import random

# standard English A-Z Morse decoding table
MORSE_TO_CHAR = {
    ".-": "a", "-...": "b", "-.-.": "c", "-..": "d", ".": "e",
    "..-.": "f", "--.": "g", "....": "h", "..": "i", ".---": "j",
    "-.-": "k", ".-..": "l", "--": "m", "-.": "n", "---": "o",
    ".--.": "p", "--.-": "q", ".-.": "r", "...": "s", "-": "t",
    "..-": "u", "...-": "v", ".--": "w", "-..-": "x", "-.--": "y",
    "--..": "z",
}

# approximate English unigram probabilities (including space)
UNIGRAM_PROBS = {
    " ": 0.180, "e": 0.104, "t": 0.075, "a": 0.067, "o": 0.062,
    "i": 0.058, "n": 0.056, "s": 0.052, "h": 0.050, "r": 0.049,
    "d": 0.035, "l": 0.033, "c": 0.023, "u": 0.023, "m": 0.020,
    "w": 0.019, "f": 0.018, "g": 0.016, "y": 0.016, "p": 0.016,
    "b": 0.012, "v": 0.008, "k": 0.006, "j": 0.001, "x": 0.001,
    "q": 0.001, "z": 0.001,
}

# approximate conditional probabilities P(curr | prev) for common English bigrams
BIGRAM_PROBS = {
    # word starts
    (" ", "t"): 0.16, (" ", "a"): 0.11, (" ", "o"): 0.07, (" ", "i"): 0.07,
    (" ", "s"): 0.07, (" ", "w"): 0.06, (" ", "c"): 0.05, (" ", "h"): 0.05,
    (" ", "m"): 0.04, (" ", "f"): 0.04, (" ", "b"): 0.04, (" ", "p"): 0.04,
    (" ", "d"): 0.03, (" ", "n"): 0.03, (" ", "l"): 0.03, (" ", "e"): 0.03,
    (" ", "r"): 0.03, (" ", "g"): 0.02, (" ", "y"): 0.02, (" ", "u"): 0.02,
    # word ends
    ("e", " "): 0.35, ("s", " "): 0.38, ("d", " "): 0.55, ("t", " "): 0.25,
    ("n", " "): 0.28, ("y", " "): 0.65, ("r", " "): 0.22, ("o", " "): 0.15,
    ("f", " "): 0.42, ("a", " "): 0.09, ("g", " "): 0.32, ("h", " "): 0.12,
    ("l", " "): 0.18, ("m", " "): 0.18, ("k", " "): 0.25, ("w", " "): 0.12,
    # common letter-to-letter bigrams
    ("t", "h"): 0.34, ("h", "e"): 0.48, ("i", "n"): 0.28, ("e", "r"): 0.16,
    ("a", "n"): 0.22, ("r", "e"): 0.24, ("o", "n"): 0.20, ("a", "t"): 0.16,
    ("e", "n"): 0.11, ("n", "d"): 0.18, ("t", "i"): 0.12, ("e", "s"): 0.11,
    ("o", "r"): 0.15, ("t", "e"): 0.12, ("o", "f"): 0.14, ("e", "d"): 0.10,
    ("i", "s"): 0.14, ("i", "t"): 0.14, ("a", "l"): 0.12, ("a", "r"): 0.12,
    ("s", "t"): 0.16, ("t", "o"): 0.12, ("n", "t"): 0.14, ("n", "g"): 0.14,
    ("s", "e"): 0.14, ("h", "a"): 0.17, ("a", "s"): 0.11, ("o", "u"): 0.13,
    ("i", "o"): 0.10, ("l", "e"): 0.20, ("v", "e"): 0.60, ("c", "o"): 0.22,
    ("m", "e"): 0.26, ("d", "e"): 0.18, ("h", "i"): 0.14, ("r", "i"): 0.11,
    ("r", "o"): 0.12, ("i", "c"): 0.09, ("n", "e"): 0.10, ("e", "a"): 0.08,
    ("r", "a"): 0.10, ("c", "e"): 0.20, ("l", "i"): 0.14, ("c", "h"): 0.18,
    ("l", "l"): 0.15, ("b", "e"): 0.30, ("m", "a"): 0.20, ("s", "i"): 0.08,
    ("o", "m"): 0.08, ("u", "r"): 0.18, ("c", "a"): 0.14, ("e", "l"): 0.06,
    ("t", "a"): 0.07, ("l", "a"): 0.11, ("o", "w"): 0.06, ("w", "h"): 0.20,
    ("w", "i"): 0.18, ("w", "a"): 0.22, ("w", "e"): 0.18, ("w", "o"): 0.12,
    ("f", "o"): 0.20, ("f", "r"): 0.12, ("p", "r"): 0.18, ("p", "e"): 0.18,
    ("p", "a"): 0.14, ("p", "o"): 0.14, ("q", "u"): 0.90, ("u", "s"): 0.14,
    ("u", "n"): 0.14, ("u", "t"): 0.14, ("g", "h"): 0.12, ("g", "e"): 0.16,
    ("k", "e"): 0.28, ("k", "i"): 0.14, ("y", "o"): 0.12, ("b", "y"): 0.10,
    ("b", "u"): 0.12, ("b", "o"): 0.12, ("d", "i"): 0.12, ("d", "o"): 0.10,
    ("m", "o"): 0.14, ("m", "i"): 0.12, ("n", "o"): 0.08, ("s", "o"): 0.08,
    ("s", "h"): 0.08, ("t", "r"): 0.06, ("e", "c"): 0.05, ("e", "t"): 0.05,
    ("i", "l"): 0.06, ("o", "t"): 0.06, ("o", "l"): 0.05, ("l", "y"): 0.10,
    ("l", "o"): 0.10, ("r", "s"): 0.07, ("r", "t"): 0.06, ("n", "s"): 0.07,
    ("s", "s"): 0.06, ("e", "e"): 0.04, ("o", "o"): 0.04, ("t", "t"): 0.03,
}

# approximate conditional probabilities P(curr | prev2, prev1) for top English trigrams
TRIGRAM_PROBS = {
    (" ", "t", "h"): 0.45, ("t", "h", "e"): 0.48, ("h", "e", " "): 0.62,
    (" ", "a", "n"): 0.22, ("a", "n", "d"): 0.40, ("n", "d", " "): 0.72,
    ("i", "n", "g"): 0.34, ("n", "g", " "): 0.68, ("t", "i", "o"): 0.55,
    ("i", "o", "n"): 0.65, ("o", "n", " "): 0.55, ("t", "h", "a"): 0.18,
    ("h", "a", "t"): 0.35, ("a", "t", " "): 0.45, ("h", "e", "r"): 0.18,
    ("e", "r", "e"): 0.20, (" ", "o", "f"): 0.32, ("o", "f", " "): 0.85,
    (" ", "t", "o"): 0.22, ("t", "o", " "): 0.65, (" ", "i", "n"): 0.34,
    ("i", "n", " "): 0.45, (" ", "i", "s"): 0.18, ("i", "s", " "): 0.68,
    (" ", "f", "o"): 0.35, ("f", "o", "r"): 0.65, ("o", "r", " "): 0.45,
    ("w", "i", "t"): 0.45, ("i", "t", "h"): 0.38, ("t", "h", " "): 0.32,
    ("e", "n", "t"): 0.25, ("t", "e", "r"): 0.28, ("v", "e", "r"): 0.32,
    ("a", "l", "l"): 0.30, ("t", "h", "i"): 0.15, ("h", "i", "s"): 0.45,
    ("w", "a", "s"): 0.45, ("a", "s", " "): 0.55, ("y", "o", "u"): 0.75,
    ("o", "u", " "): 0.35, ("n", "o", "t"): 0.35, ("o", "t", " "): 0.48,
    ("a", "r", "e"): 0.25, ("b", "u", "t"): 0.55, ("o", "u", "t"): 0.28,
    ("h", "a", "v"): 0.25, ("a", "v", "e"): 0.70, ("v", "e", " "): 0.65,
    ("f", "r", "o"): 0.60, ("r", "o", "m"): 0.45, ("o", "m", " "): 0.40,
    (" ", "h", "e"): 0.35, (" ", "b", "e"): 0.30, ("b", "e", " "): 0.45,
    (" ", "w", "h"): 0.22, (" ", "w", "i"): 0.20, (" ", "w", "a"): 0.22,
    ("c", "o", "m"): 0.28, ("c", "o", "n"): 0.28, ("p", "r", "o"): 0.35,
    ("e", "s", "t"): 0.22, ("e", "d", " "): 0.75, ("e", "s", " "): 0.55,
    ("e", "r", " "): 0.48, ("l", "y", " "): 0.80, ("a", "t", "e"): 0.22,
}

def greedy_decode_morse(morse_text):
    """
    Decode Pollux Morse text ('-', '.', 'x') using a greedy fallback for invalid
    codewords so MCMC can evaluate partial progress (Kocmanek, 2013, Section 5.1).
    Returns (decoded_plaintext, structural_penalty).
    """
    tokens = morse_text.split("x")
    chars = []
    penalty = 0.0
    prev_empty = False
    last_idx = len(tokens) - 1

    for i, token in enumerate(tokens):
        if token == "":
            # leading or trailing separator is invalid in Pollux Morse
            if i == 0 or i == last_idx:
                penalty += 3.0
            # three or more consecutive 'x' (e.g. 'xxx') is invalid
            elif prev_empty:
                penalty += 5.0
            else:
                chars.append(" ")
                prev_empty = True
            continue

        prev_empty = False
        letter = MORSE_TO_CHAR.get(token)
        if letter is not None:
            chars.append(letter)
        else:
            # greedy fallback: peel off longest valid Morse prefix (length 4..1)
            idx = 0
            n = len(token)
            while idx < n:
                matched = False
                for length in (4, 3, 2, 1):
                    if idx + length <= n:
                        ch = MORSE_TO_CHAR.get(token[idx:idx + length])
                        if ch is not None:
                            chars.append(ch)
                            idx += length
                            matched = True
                            break
                if not matched:
                    idx += 1
                penalty += 4.5

    return "".join(chars), penalty

def score_text(text, penalty):
    """
    Score decoded English text using a convex combination of trigram, bigram,
    and unigram probabilities minus Morse structural penalties.
    """
    if not text or not text.strip():
        return -1e9

    padded = f" {text} "
    score = -penalty

    for i in range(1, len(padded)):
        curr = padded[i]
        prev1 = padded[i - 1]
        p_uni = UNIGRAM_PROBS.get(curr, 0.001)
        p_bi = BIGRAM_PROBS.get((prev1, curr), 0.003)

        if i >= 2:
            prev2 = padded[i - 2]
            p_tri = TRIGRAM_PROBS.get((prev2, prev1, curr), 0.001)
            q = 0.50 * p_tri + 0.35 * p_bi + 0.15 * p_uni
        else:
            q = 0.70 * p_bi + 0.30 * p_uni

        score += math.log(q)

    return score

def _random_valid_key(unique_chars):
    """Create a random key mapping ensuring '-', '.', and 'x' each appear at least once."""
    shuffled = unique_chars[:]
    random.shuffle(shuffled)
    key_map = {
        shuffled[0]: "-",
        shuffled[1]: ".",
        shuffled[2]: "x",
    }
    for ch in shuffled[3:]:
        key_map[ch] = random.choice(("-", ".", "x"))
    return key_map


def _propose_key(key_map, unique_chars):
    """Propose a neighboring key by mutating one symbol or swapping two symbols."""
    new_map = key_map.copy()
    counts = {"-": 0, ".": 0, "x": 0}
    for sym in new_map.values():
        counts[sym] += 1

    # swap two characters with different assignments (required when len == 3)
    if len(unique_chars) == 3 or random.random() < 0.2:
        c1 = random.choice(unique_chars)
        different = [c for c in unique_chars if new_map[c] != new_map[c1]]
        c2 = random.choice(different)
        new_map[c1], new_map[c2] = new_map[c2], new_map[c1]
        return new_map

    # single-character reassignment while keeping all three Morse symbols present
    changeable = [c for c in unique_chars if counts[new_map[c]] > 1]
    ch = random.choice(changeable)
    other_symbols = [s for s in ("-", ".", "x") if s != new_map[ch]]
    new_map[ch] = random.choice(other_symbols)
    return new_map


def _evaluate_key(cipher_text, key_map):
    """Map ciphertext through key_map, greedy-decode Morse, and return (text, score)."""
    morse_text = cipher_text.translate(str.maketrans(key_map))
    decoded_text, penalty = greedy_decode_morse(morse_text)
    return decoded_text, score_text(decoded_text, penalty)


def crack_pollux_mcmc(cipherText, restarts=8, iterations=4000, scaling=0.4):
    """
    Crack a Pollux ciphertext without knowing the keys using the Metropolis
    MCMC algorithm with multiple restarts and adaptive iteration extension.
    Returns (plainText, dashKey, dotKey, spaceKey).
    """
    cipherText = cipherText.strip()
    if not cipherText:
        raise ValueError("Ciphertext cannot be empty.")

    unique_chars = sorted(set(cipherText))
    if len(unique_chars) < 3:
        raise ValueError("Ciphertext must contain at least 3 unique characters to infer keys.")

    best_overall_score = -1e18
    best_overall_map = None
    best_overall_text = ""

    patience = max(500, iterations // 4)
    max_iterations = iterations * 2

    for _ in range(restarts):
        curr_map = _random_valid_key(unique_chars)
        curr_text, curr_score = _evaluate_key(cipherText, curr_map)

        run_best_score = curr_score
        run_best_map = curr_map
        run_best_text = curr_text
        last_improvement = 0

        step = 0
        while step < iterations or (step - last_improvement < patience and step < max_iterations):
            step += 1
            prop_map = _propose_key(curr_map, unique_chars)
            prop_text, prop_score = _evaluate_key(cipherText, prop_map)

            diff = prop_score - curr_score
            # metropolis acceptance rule in log space: a_t = (pi_new / pi_curr) ^ scaling
            if diff >= 0 or math.log(random.random()) < scaling * diff:
                curr_map = prop_map
                curr_score = prop_score
                curr_text = prop_text

                if curr_score > run_best_score:
                    run_best_score = curr_score
                    run_best_map = curr_map
                    run_best_text = curr_text
                    last_improvement = step

        if run_best_score > best_overall_score:
            best_overall_score = run_best_score
            best_overall_map = run_best_map
            best_overall_text = run_best_text

    dashKey = "".join(sorted(ch for ch, sym in best_overall_map.items() if sym == "-"))
    dotKey = "".join(sorted(ch for ch, sym in best_overall_map.items() if sym == "."))
    spaceKey = "".join(sorted(ch for ch, sym in best_overall_map.items() if sym == "x"))

    return best_overall_text, dashKey, dotKey, spaceKey