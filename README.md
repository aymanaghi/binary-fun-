# 🎉 BinaryFun — A Rich & Joyful Binary Converter for Your Terminal

> 🔮 Paste *anything* — `"Hello"`, `1010`, `255`, `0xFF`, `777` — and watch it transform into binary (and back!) with **colors, animations, and confetti**! 🎊

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?logo=github)](LICENSE)
![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
[![Rich](https://img.shields.io/badge/Made%20with-Rich-5555ff?logo=github&logoColor=white)](https://github.com/Textualize/rich)
[![CLI](https://img.shields.io/badge/CLI-Terminal-000000?logo=terminal)](https://en.wikipedia.org/wiki/Command-line_interface)

https://github.com/user-attachments/assets/9d7b1b9e-8a0f-4c4d-9b8a-cf5f83a5dcb0

> 💡 *Pro tip: Record your own demo with [`asciinema`](https://asciinema.org/) or [`termtosvg`](https://github.com/nbedos/termtosvg) and replace the GIF!*

## ✨ Features

- ✅ **Auto-Detect Mode** — no more format guessing!
- 🌈 **Vibrant colors & emoji** powered by [`rich`](https://github.com/Textualize/rich)
- ✨ **Typing animations**, progress spinners, and **confetti on success**
- 📋 **Clipboard support** — copy binary with one keypress
- 🛠️ **Manual mode** for precise control (text ↔ bin, dec ↔ bin, etc.)
- 📚 **Built-in help** with beautiful Markdown rendering
- 📦 **`pip install`able** — runs as `binaryfun` anywhere
- 🧪 **Pure Python** — no external runtime needed

## 🚀 Quick Start

### Option 1: Install from GitHub (recommended)

```bash
pip install git+https://github.com/aymanaghi/binary-fun.git
binaryfun
```

### Option 2: Clone & Install Locally

```bash
git clone https://github.com/aymanaghi/binary-fun.git
cd binary-fun
pip install -e .
binaryfun
```

### Option 3: Run Directly (no install)

```bash
git clone https://github.com/aymanaghi/binary-fun.git
cd binary-fun
python -m binaryfun.cli
```

## 💡 Try These Examples!

| Input | What Happens |
|-------|--------------|
| `Hello` | 🔤 → `01001000 01100101 01101100 01101100 01101111` |
| `01000001` | 🔢 → `A` |
| `255` | 🔟 → `11111111` |
| `0xFF` | 🟪 → `11111111` |
| `777` | 🟦 → `111111111` |

## 📚 Usage Guide

### 🪄 Auto-Detect Mode (default)
Just paste anything — BinaryFun figures it out and shows **all conversions**!

### 🛠️ Manual Mode
Need precision? Choose:
- `🔤 Text ↔ Binary`
- `🔟 Decimal ↔ Binary`
- `🟪 Hex ↔ Binary`
- `🟦 Octal ↔ Binary`

### 📋 Clipboard
After conversion, press `y` to copy raw binary (no spaces) to clipboard — perfect for pasting into code!

## 🧑‍💻 Development

```bash
# Clone
git clone https://github.com/aymanaghi/binary-fun.git
cd binary-fun

# Install in dev mode (+ testing tools)
pip install -e ".[dev]"

# Run directly
python -m binaryfun.cli

# Run tests (coming soon!)
pytest
```

## 📜 License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.

---

## 🙌 Made with ❤️ by [Ayman Aghi](https://github.com/aymanaghi)

[![Twitter](https://img.shields.io/badge/Twitter-@x:aymanaghi-1DA1F2?logo=twitter&logoColor=white)](https://twitter.com/x:aymanaghi)
[![GitHub](https://img.shields.io/badge/GitHub-@aymanaghi-181717?logo=github&logoColor=white)](https://github.com/aymanaghi)

⭐ **Star this repo if it made your day brighter!**  
🐛 Found a bug? Open an [Issue](https://github.com/aymanaghi/binary-fun/issues)!

---

> 🎯 *"Binary doesn’t have to be boring."* — BinaryFun Manifesto
