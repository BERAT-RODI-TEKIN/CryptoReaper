#!/usr/bin/env python3
"""
CryptoReaper v1.0 — Hash Cracking & Analysis Tool
github.com/BERAT-RODI-TEKIN/CryptoReaper
"""

import sys
import time
import os
from pathlib import Path

from modules.display import (
    print_banner, print_info, print_error, print_success,
    print_section, print_found, print_not_found,
    print_hash_generated, print_summary,
    CYAN, RED, WHITE, MAGENTA, GREEN, YELLOW, RESET, BRIGHT, DIM
)
from modules.hasher import (
    identify_hash, hash_string, generate_all,
    crack_wordlist, crack_bruteforce, CHARSETS
)

RESULTS_DIR = Path(__file__).parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


# ─── Helpers ─────────────────────────────────────────────────────────────────

def ask(prompt: str) -> str:
    print(f"  {WHITE}{BRIGHT}{prompt}:{RESET}")
    return input(f"  {CYAN}> {RESET}").strip()

def save_result(mode: str, content: str):
    ts   = time.strftime("%Y%m%d_%H%M%S")
    path = RESULTS_DIR / f"{mode}_{ts}.txt"
    path.write_text(content, encoding="utf-8")
    print_success(f"Saved → {path}")

def separator():
    print(f"\n  {RED}{'─'*54}{RESET}\n")


# ─── Modes ───────────────────────────────────────────────────────────────────

def mode_identify():
    print_section("🔍  HASH IDENTIFIER")
    h = ask("Enter hash")
    if not h:
        print_error("No hash provided.")
        return
    types = identify_hash(h)
    print()
    print_info(f"Hash     : {DIM}{h}{RESET}")
    print_info(f"Length   : {len(h)} characters")
    print_info(f"Possible : {CYAN}{BRIGHT}{', '.join(types)}{RESET}")


def mode_crack_wordlist():
    print_section("📖  WORDLIST CRACKER")
    h        = ask("Enter hash")
    wordlist = ask("Wordlist path (e.g. rockyou.txt)")

    if not h:
        print_error("No hash provided.")
        return

    types = identify_hash(h)
    print_info(f"Detected type(s): {CYAN}{', '.join(types)}{RESET}")
    print_info(f"Starting wordlist attack...\n")

    start  = time.time()
    plain, ht, attempts = crack_wordlist(h, types, wordlist)
    elapsed = time.time() - start

    if plain:
        print_found(ht, plain, h)
    else:
        print_not_found()

    print_summary(h, ht or "Unknown", plain, elapsed, attempts)

    if plain:
        yn = ask("Save result? (y/n)")
        if yn.lower() == "y":
            content = f"Hash: {h}\nType: {ht}\nPlaintext: {plain}\nAttempts: {attempts}\nTime: {elapsed:.2f}s\n"
            save_result("wordlist", content)


def mode_crack_bruteforce():
    print_section("💥  BRUTE FORCE CRACKER")
    h = ask("Enter hash")
    if not h:
        print_error("No hash provided.")
        return

    print_info("Available charsets:")
    for k in CHARSETS:
        print(f"      {CYAN}{k}{RESET}")
    charset    = ask("Charset (default: alnum)") or "alnum"
    max_length = ask("Max length (default: 6)")
    try:
        max_length = int(max_length)
    except ValueError:
        max_length = 6

    types = identify_hash(h)
    print_info(f"Detected type(s): {CYAN}{', '.join(types)}{RESET}")
    print_info(f"Charset : {charset}  |  Max length : {max_length}")
    print_info("Starting brute force...\n")

    start  = time.time()
    plain, ht, attempts = crack_bruteforce(h, types, charset, max_length)
    elapsed = time.time() - start

    if plain:
        print_found(ht, plain, h)
    else:
        print_not_found()

    print_summary(h, ht or "Unknown", plain, elapsed, attempts)

    if plain:
        yn = ask("Save result? (y/n)")
        if yn.lower() == "y":
            content = f"Hash: {h}\nType: {ht}\nPlaintext: {plain}\nAttempts: {attempts:,}\nTime: {elapsed:.2f}s\n"
            save_result("bruteforce", content)


def mode_generate():
    print_section("⚙️   HASH GENERATOR")
    text = ask("Enter plaintext to hash")
    if not text:
        print_error("No input provided.")
        return

    print()
    results = generate_all(text)
    for algo, digest in results.items():
        print_hash_generated(algo, digest)

    yn = ask("\nSave all hashes? (y/n)")
    if yn.lower() == "y":
        content = f"Plaintext: {text}\n\n"
        for algo, digest in results.items():
            content += f"{algo:<12}: {digest}\n"
        save_result("generated", content)


def mode_single_hash():
    print_section("🔐  SINGLE HASH GENERATOR")
    text = ask("Enter plaintext")
    if not text:
        print_error("No input provided.")
        return

    print_info("Available algorithms:")
    algos = ["MD5", "SHA1", "SHA224", "SHA256", "SHA384",
             "SHA512", "SHA3-256", "SHA3-512", "BLAKE2b", "BLAKE2s"]
    for a in algos:
        print(f"      {CYAN}{a}{RESET}")

    algo = ask("Algorithm").upper()
    result = hash_string(text, algo)
    if result:
        print()
        print_hash_generated(algo, result)
    else:
        print_error(f"Unknown algorithm: {algo}")


# ─── Menu ────────────────────────────────────────────────────────────────────

MENU = f"""
  {RED}{BRIGHT}  ┌─────────────────────────────────────┐
  │         SELECT AN OPTION            │
  ├─────────────────────────────────────┤
  │  {CYAN}[1]{RED}  🔍  Identify Hash                  {RED}│
  │  {CYAN}[2]{RED}  📖  Crack — Wordlist Attack         {RED}│
  │  {CYAN}[3]{RED}  💥  Crack — Brute Force             {RED}│
  │  {CYAN}[4]{RED}  ⚙️   Generate All Hashes             {RED}│
  │  {CYAN}[5]{RED}  🔐  Generate Single Hash            {RED}│
  │  {CYAN}[0]{RED}  🚪  Exit                            {RED}│
  └─────────────────────────────────────┘{RESET}
"""

def main():
    print_banner()

    while True:
        print(MENU)
        choice = input(f"  {WHITE}{BRIGHT}>>>{RESET}  ").strip()

        if   choice == "1": mode_identify()
        elif choice == "2": mode_crack_wordlist()
        elif choice == "3": mode_crack_bruteforce()
        elif choice == "4": mode_generate()
        elif choice == "5": mode_single_hash()
        elif choice == "0":
            print(f"\n  {RED}{BRIGHT}💀  Reaping done. Goodbye.{RESET}\n")
            sys.exit(0)
        else:
            print_error("Invalid option. Choose 0–5.")

        input(f"\n  {DIM}Press Enter to continue...{RESET}")
        os.system("cls" if os.name == "nt" else "clear")
        print_banner()


if __name__ == "__main__":
    main()
