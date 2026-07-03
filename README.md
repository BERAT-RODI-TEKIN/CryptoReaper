<div align="center">

```
  ██████╗██████╗ ██╗   ██╗██████╗ ████████╗ ██████╗     
 ██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗╚══██╔══╝██╔═══██╗    
 ██║     ██████╔╝ ╚████╔╝ ██████╔╝   ██║   ██║   ██║    
 ██║     ██╔══██╗  ╚██╔╝  ██╔═══╝    ██║   ██║   ██║    
 ╚██████╗██║  ██║   ██║   ██║        ██║   ╚██████╔╝    
  ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚═╝        ╚═╝    ╚═════╝     

██████╗ ███████╗ █████╗ ██████╗ ███████╗██████╗ 
██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝██╔══██╗
██████╔╝█████╗  ███████║██████╔╝█████╗  ██████╔╝
██╔══██╗██╔══╝  ██╔══██║██╔═══╝ ██╔══╝  ██╔══██╗
██║  ██║███████╗██║  ██║██║     ███████╗██║  ██║
╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝     ╚══════╝╚═╝  ╚═╝
```

**💀 CryptoReaper — Hash Cracking & Analysis Tool**

![Version](https://img.shields.io/badge/version-1.0-red?style=for-the-badge)
![Python](https://img.shields.io/badge/python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)
![Algorithms](https://img.shields.io/badge/algorithms-10+-purple?style=for-the-badge)
![Platform](https://img.shields.io/badge/platform-linux%20|%20windows%20|%20macos-lightgrey?style=for-the-badge)
![Stars](https://img.shields.io/github/stars/BERAT-RODI-TEKIN/CryptoReaper?style=for-the-badge&color=yellow)

*Identify, crack, and generate hashes — all in one neon terminal tool.*

</div>

---

## 💀 What is CryptoReaper?

CryptoReaper is an open-source hash cracking and analysis tool built for educational purposes. It supports **10+ hashing algorithms**, features wordlist and brute force attack modes, and provides a clean interactive terminal UI.

> ⚠️ **For educational and ethical use only.** Only crack hashes you own or have explicit permission to test.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🔍 **Hash Identifier** | Auto-detect hash type from length & pattern |
| 📖 **Wordlist Attack** | Crack hashes using a wordlist (rockyou.txt etc.) |
| 💥 **Brute Force** | Try all character combinations up to N length |
| ⚙️ **Hash Generator** | Generate all 10 hashes from a plaintext at once |
| 🔐 **Single Hash** | Generate one specific hash type |
| 💾 **Auto-save** | Save cracked results to `results/` folder |
| 🎨 **Neon Terminal UI** | Red/cyan color-coded interactive menu |

---

## 🔐 Supported Algorithms

| Algorithm | Output Length |
|-----------|--------------|
| MD5 | 32 chars |
| SHA1 | 40 chars |
| SHA224 | 56 chars |
| SHA256 | 64 chars |
| SHA384 | 96 chars |
| SHA512 | 128 chars |
| SHA3-256 | 64 chars |
| SHA3-512 | 128 chars |
| BLAKE2b | 128 chars |
| BLAKE2s | 64 chars |

---

## 📦 Installation

```bash
# Clone the repo
git clone https://github.com/BERAT-RODI-TEKIN/CryptoReaper.git
cd CryptoReaper

# Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Usage

```bash
python3 cryptoreaper.py
```

You'll be greeted with an interactive menu:

```
  ┌─────────────────────────────────────┐
  │         SELECT AN OPTION            │
  ├─────────────────────────────────────┤
  │  [1]  🔍  Identify Hash             │
  │  [2]  📖  Crack — Wordlist Attack   │
  │  [3]  💥  Crack — Brute Force       │
  │  [4]  ⚙️   Generate All Hashes       │
  │  [5]  🔐  Generate Single Hash      │
  │  [0]  🚪  Exit                      │
  └─────────────────────────────────────┘
```

### Example — Crack with Wordlist

```bash
# Run CryptoReaper
python3 cryptoreaper.py

# Select [2], enter hash and wordlist path:
>>> Hash   : 5f4dcc3b5aa765d61d8327deb882cf99
>>> Wordlist: /usr/share/wordlists/rockyou.txt

# Result:
[+] CRACKED!
    Hash Type  :  MD5
    Plaintext  :  password
```

### Example — Generate Hashes

```bash
# Select [4], enter plaintext:
>>> hello

MD5         : 5d41402abc4b2a76b9719d911017c592
SHA1        : aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d
SHA256      : 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
...
```

---

## 📁 Project Structure

```
CryptoReaper/
├── cryptoreaper.py        # Main entry point & menu
├── modules/
│   ├── hasher.py          # Hash logic (identify, crack, generate)
│   └── display.py         # Terminal UI & colors
├── results/               # Saved results (auto-created)
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 💡 Tips

- Use **rockyou.txt** for best wordlist results: `sudo apt install wordlists`
- Brute force is most effective for short passwords (1–6 chars)
- MD5 and SHA1 are the most common in CTF challenges
- Results are auto-saved to `results/` when cracked

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

<div align="center">

Made with 💀 by [Berat Rodi Tekin](https://github.com/BERAT-RODI-TEKIN)

*If you found this useful, leave a ⭐ on GitHub!*

</div>
