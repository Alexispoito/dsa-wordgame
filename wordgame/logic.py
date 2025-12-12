import random
from pathlib import Path
from collections import Counter

# --- Load common words ---
BASE_DIR = Path(__file__).resolve().parent.parent  # project root
WORDLIST_PATH = BASE_DIR / "static" / "txt" / "common_words.txt"

# Load words from the file
try:
    with open(WORDLIST_PATH, "r") as f:
        WORDS = [w.strip().lower() for w in f if len(w.strip()) > 2]
except FileNotFoundError:
    print(f"common_words.txt not found at {WORDLIST_PATH}!")
    WORDS = ["planet", "forest", "animal", "python", "circle", "branch"]  # fallback

# --- Functions ---

def generate_scrambled_word():
    """
    Pick a random word from common words and scramble it.
    """
    selected = random.choice(WORDS)
    scrambled = ''.join(random.sample(selected, len(selected)))
    return selected, scrambled

def can_form_word(guess, base_word):
    """
    Check if the guess can be formed using letters from base_word.
    """
    return not (Counter(guess) - Counter(base_word))

def is_valid_guess(guess):
    """
    Check if the word is in the common words list.
    Only accept words of length >= 3.
    """
    return len(guess) >= 3 and guess.lower() in WORDS
