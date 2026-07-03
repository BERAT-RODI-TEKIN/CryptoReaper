import sys
import time
from colorama import Fore, Style, init

init(autoreset=True)

CYAN    = Fore.CYAN
GREEN   = Fore.GREEN
RED     = Fore.RED
YELLOW  = Fore.YELLOW
WHITE   = Fore.WHITE
MAGENTA = Fore.MAGENTA
BLUE    = Fore.BLUE
RESET   = Style.RESET_ALL
BRIGHT  = Style.BRIGHT
DIM     = Style.DIM

BANNER = f"""{RESET}
{RED}{BRIGHT}
  ██████╗██████╗ ██╗   ██╗██████╗ ████████╗ ██████╗     
 ██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗╚══██╔══╝██╔═══██╗    
 ██║     ██████╔╝ ╚████╔╝ ██████╔╝   ██║   ██║   ██║    
 ██║     ██╔══██╗  ╚██╔╝  ██╔═══╝    ██║   ██║   ██║    
 ╚██████╗██║  ██║   ██║   ██║        ██║   ╚██████╔╝    
  ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚═╝        ╚═╝    ╚═════╝     
{RESET}{MAGENTA}{BRIGHT}
██████╗ ███████╗ █████╗ ██████╗ ███████╗██████╗ 
██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝██╔══██╗
██████╔╝█████╗  ███████║██████╔╝█████╗  ██████╔╝
██╔══██╗██╔══╝  ██╔══██║██╔═══╝ ██╔══╝  ██╔══██╗
██║  ██║███████╗██║  ██║██║     ███████╗██║  ██║
╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝     ╚══════╝╚═╝  ╚═╝
{RESET}"""

def print_banner():
    print(BANNER)
    print(f"{RED}{'─'*58}{RESET}")
    print(f"{RED}{BRIGHT}  💀  Hash Cracking & Analysis Tool  {DIM}v1.0{RESET}")
    print(f"{DIM}{RED}  by Berat Rodi Tekin  |  github.com/BERAT-RODI-TEKIN/CryptoReaper{RESET}")
    print(f"{RED}{'─'*58}{RESET}\n")

def print_found(hash_type, plaintext, hash_val):
    print(f"\n  {GREEN}{BRIGHT}[+] CRACKED!{RESET}")
    print(f"  {WHITE}Hash Type :{RESET}  {CYAN}{BRIGHT}{hash_type}{RESET}")
    print(f"  {WHITE}Hash      :{RESET}  {DIM}{hash_val}{RESET}")
    print(f"  {WHITE}Plaintext :{RESET}  {GREEN}{BRIGHT}{plaintext}{RESET}")

def print_not_found():
    print(f"\n  {RED}[-]{RESET}  Hash could not be cracked with given wordlist.")

def print_error(msg):
    print(f"  {YELLOW}[!]{RESET}  {msg}")

def print_info(msg):
    print(f"  {CYAN}[*]{RESET}  {msg}")

def print_success(msg):
    print(f"  {GREEN}{BRIGHT}[+]{RESET}  {msg}")

def print_section(title):
    print(f"\n  {RED}{'─'*54}")
    print(f"  {RED}{BRIGHT}  {title}{RESET}")
    print(f"  {RED}{'─'*54}{RESET}\n")

def print_hash_generated(algo, result):
    print(f"  {MAGENTA}{BRIGHT}[#]{RESET}  {WHITE}{algo:<10}{RESET}  {CYAN}{result}{RESET}")

def print_progress(current, total, found):
    bar_len = 30
    filled  = int(bar_len * current / total) if total else 0
    bar     = f"{GREEN}{'█' * filled}{DIM}{'░' * (bar_len - filled)}{RESET}"
    pct     = f"{100 * current / total:.1f}%" if total else "0%"
    print(f"  {bar}  {CYAN}{pct}{RESET}  {DIM}[{current}/{total}]{RESET}  {GREEN}Found: {found}{RESET}", end="\r")

def print_summary(hash_val, hash_type, result, elapsed, attempts=0):
    print(f"\n\n  {RED}{'─'*54}{RESET}")
    print(f"  {WHITE}{BRIGHT}Hash      :{RESET}  {DIM}{hash_val[:40]}...{RESET}" if len(hash_val) > 40 else f"  {WHITE}{BRIGHT}Hash      :{RESET}  {DIM}{hash_val}{RESET}")
    print(f"  {WHITE}{BRIGHT}Type      :{RESET}  {CYAN}{hash_type}{RESET}")
    print(f"  {WHITE}{BRIGHT}Result    :{RESET}  {GREEN}{BRIGHT}{result}{RESET}" if result else f"  {WHITE}{BRIGHT}Result    :{RESET}  {RED}Not found{RESET}")
    if attempts:
        print(f"  {WHITE}{BRIGHT}Attempts  :{RESET}  {attempts:,}")
    print(f"  {WHITE}{BRIGHT}Time      :{RESET}  {elapsed:.2f}s")
    print(f"  {RED}{'─'*54}{RESET}\n")

def typing_effect(text, delay=0.02):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()
