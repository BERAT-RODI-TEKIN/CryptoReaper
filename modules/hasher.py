import hashlib
import itertools
import string
import time
import re
from pathlib import Path
from modules.display import print_progress, print_error

# ─── Hash identification patterns ───────────────────────────────────────────

HASH_PATTERNS = {
    "MD5":        (r"^[a-f0-9]{32}$",   hashlib.md5),
    "SHA1":       (r"^[a-f0-9]{40}$",   hashlib.sha1),
    "SHA224":     (r"^[a-f0-9]{56}$",   hashlib.sha224),
    "SHA256":     (r"^[a-f0-9]{64}$",   hashlib.sha256),
    "SHA384":     (r"^[a-f0-9]{96}$",   hashlib.sha384),
    "SHA512":     (r"^[a-f0-9]{128}$",  hashlib.sha512),
    "SHA3-256":   (r"^[a-f0-9]{64}$",   hashlib.sha3_256),
    "SHA3-512":   (r"^[a-f0-9]{128}$",  hashlib.sha3_512),
    "BLAKE2b":    (r"^[a-f0-9]{128}$",  None),
    "BLAKE2s":    (r"^[a-f0-9]{64}$",   None),
}

LENGTH_MAP = {
    32:  ["MD5"],
    40:  ["SHA1"],
    56:  ["SHA224"],
    64:  ["SHA256", "SHA3-256", "BLAKE2s"],
    96:  ["SHA384"],
    128: ["SHA512", "SHA3-512", "BLAKE2b"],
}


def identify_hash(hash_str: str) -> list[str]:
    """Return a list of possible hash types."""
    h = hash_str.strip().lower()
    if not re.match(r"^[a-f0-9]+$", h):
        return ["Unknown"]
    return LENGTH_MAP.get(len(h), ["Unknown"])


def hash_string(plaintext: str, algorithm: str) -> str | None:
    """Hash a string with the given algorithm. Returns hex digest or None."""
    algo = algorithm.upper().replace("-", "_")
    try:
        if algo == "MD5":
            return hashlib.md5(plaintext.encode()).hexdigest()
        elif algo == "SHA1":
            return hashlib.sha1(plaintext.encode()).hexdigest()
        elif algo == "SHA224":
            return hashlib.sha224(plaintext.encode()).hexdigest()
        elif algo == "SHA256":
            return hashlib.sha256(plaintext.encode()).hexdigest()
        elif algo == "SHA384":
            return hashlib.sha384(plaintext.encode()).hexdigest()
        elif algo == "SHA512":
            return hashlib.sha512(plaintext.encode()).hexdigest()
        elif algo == "SHA3_256":
            return hashlib.sha3_256(plaintext.encode()).hexdigest()
        elif algo == "SHA3_512":
            return hashlib.sha3_512(plaintext.encode()).hexdigest()
        elif algo == "BLAKE2B":
            return hashlib.blake2b(plaintext.encode()).hexdigest()
        elif algo == "BLAKE2S":
            return hashlib.blake2s(plaintext.encode()).hexdigest()
        else:
            return None
    except Exception:
        return None


def generate_all(plaintext: str) -> dict:
    """Generate hashes for all supported algorithms."""
    algos = ["MD5", "SHA1", "SHA224", "SHA256", "SHA384", "SHA512",
             "SHA3-256", "SHA3-512", "BLAKE2b", "BLAKE2s"]
    results = {}
    for algo in algos:
        h = hash_string(plaintext, algo)
        if h:
            results[algo] = h
    return results


# ─── Wordlist cracking ───────────────────────────────────────────────────────

def crack_wordlist(hash_str: str, hash_types: list, wordlist_path: str) -> tuple:
    """
    Try to crack hash using a wordlist.
    Returns (plaintext, hash_type, attempts) or (None, None, attempts).
    """
    path = Path(wordlist_path)
    if not path.exists():
        print_error(f"Wordlist not found: {wordlist_path}")
        return None, None, 0

    hash_str = hash_str.strip().lower()
    attempts = 0

    try:
        total = sum(1 for _ in open(path, "r", encoding="utf-8", errors="ignore"))
    except Exception:
        total = 0

    found_plain = None
    found_type  = None

    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                word = line.strip()
                if not word:
                    continue
                attempts += 1

                for ht in hash_types:
                    candidate = hash_string(word, ht)
                    if candidate and candidate == hash_str:
                        found_plain = word
                        found_type  = ht
                        break

                if found_plain:
                    break

                if attempts % 5000 == 0:
                    print_progress(attempts, total, 1 if found_plain else 0)

    except KeyboardInterrupt:
        pass

    return found_plain, found_type, attempts


# ─── Brute force cracking ────────────────────────────────────────────────────

CHARSETS = {
    "digits":     string.digits,
    "lower":      string.ascii_lowercase,
    "upper":      string.ascii_uppercase,
    "alpha":      string.ascii_letters,
    "alnum":      string.ascii_letters + string.digits,
    "printable":  string.printable.strip(),
}


def crack_bruteforce(hash_str: str, hash_types: list,
                     charset: str = "alnum", max_length: int = 6) -> tuple:
    """
    Brute force crack. Returns (plaintext, hash_type, attempts).
    """
    hash_str  = hash_str.strip().lower()
    chars     = CHARSETS.get(charset, CHARSETS["alnum"])
    attempts  = 0
    found_plain = None
    found_type  = None

    try:
        for length in range(1, max_length + 1):
            for combo in itertools.product(chars, repeat=length):
                word = "".join(combo)
                attempts += 1

                for ht in hash_types:
                    candidate = hash_string(word, ht)
                    if candidate and candidate == hash_str:
                        found_plain = word
                        found_type  = ht
                        break

                if found_plain:
                    return found_plain, found_type, attempts

                if attempts % 10000 == 0:
                    total_est = sum(len(chars) ** l for l in range(1, max_length + 1))
                    print_progress(attempts, total_est, 0)

    except KeyboardInterrupt:
        pass

    return found_plain, found_type, attempts
