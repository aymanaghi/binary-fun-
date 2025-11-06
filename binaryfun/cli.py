# binaryfun/cli.py
"""
Rich, animated, and joyful CLI for BinaryFun 🌈✨
"""
import sys
import time
import random
import os
from typing import Optional, Tuple
from rich import print as rprint
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.text import Text
from rich.theme import Theme
from rich.markdown import Markdown
from rich import box
from rich.columns import Columns

# Optional clipboard
try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

from .core import auto_detect_and_convert

# 🎨 Custom theme for consistent, joyful styling
custom_theme = Theme({
    "info": "cyan",
    "warning": "yellow",
    "error": "bold red",
    "success": "bold green",
    "prompt": "bold blue",
    "title": "bold magenta on black",
    "highlight": "bold yellow",
    "binary": "bold green",
    "type": "bold cyan",
})
console = Console(theme=custom_theme, emoji=True, highlight=False)

# ✨ Typing animation effect
def typing_effect(text: str, delay: float = 0.025):
    for char in text:
        if char == '\n':
            print()
        else:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay * random.uniform(0.6, 1.4))
    print()

# 🎉 Simple confetti burst
def confetti_burst(lines: int = 1):
    particles = ["✨", "🎉", "🎊", "💫", "⭐", "🌟", "💥", "🚀"]
    width = console.width
    for _ in range(lines):
        line = ''.join(random.choice(particles + [' '] * 5) for _ in range(width))
        rprint(f"[bold yellow]{line}[/]")

# 🖼️ ASCII Art + Rich Panel Title
def show_title():
    ascii_art = r"""
  ____  _                           _             
 |  _ \(_) ___ _ __   ___ _ __ __ _| | _____ _ __ 
 | |_) | |/ _ \ '_ \ / _ \ '__/ _` | |/ / _ \ '__|
 |  __/| |  __/ | | |  __/ | | (_| |   <  __/ |   
 |_|   |_|\___|_| |_|\___|_|  \__,_|_|\_\___|_|   
    """
    title_panel = Panel(
        Text(ascii_art, justify="center", style="bold cyan"),
        title="[bold yellow]:sparkles: BinaryFun[/]",
        subtitle="[italic dim]v1.0 • Convert anything to binary — with ✨joy✨[/]",
        border_style="green",
        padding=(1, 2),
        expand=False,
    )
    console.print(title_panel)

# 🪄 Auto-detect mode (the star feature!)
def auto_mode():
    rprint("\n[bold blue]🔮 Auto-Detect Mode[/]")
    rprint("[dim]Paste text, binary, decimal, hex, or octal — I'll decode it all![/]")
    
    rprint("\n[bold yellow]⌨️  Paste your input below (press Enter twice for multi-line):[/]")
    lines = []
    while True:
        try:
            line = input()
            if line == "":
                break
            lines.append(line)
        except KeyboardInterrupt:
            rprint("\n[yellow]🚪 Input cancelled.[/]")
            return
    
    value = '\n'.join(lines).strip()
    if not value:
        rprint("[warning]⚠️ No input received.[/]")
        return

    # 🌀 Animated detection
    with Progress(
        SpinnerColumn(spinner_name="dots", style="magenta"),
        TextColumn("[progress.description]{task.description}"),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("[cyan]🕵️ Analyzing input...", total=None)
        time.sleep(0.3)
        data, error = auto_detect_and_convert(value)
        progress.update(task, visible=False)

    if error:
        rprint(f"\n[error]{error}[/]")
        return

    # 🎉 Success!
    rprint(f"\n[success]✅ Detected as: [bold]{data['type'].upper()}[/]!")
    confetti_burst(1)
    time.sleep(0.2)

    # 📊 Results table
    table = Table(
        title=f"📊 Full Conversion ([{data['type'].upper()}])",
        box=box.HEAVY_EDGE,
        show_header=True,
        header_style="bold white on blue",
        title_justify="left"
    )
    table.add_column("Format", style="bold cyan", justify="right")
    table.add_column("Value", style="bold green", overflow="fold")

    for key in ["text", "binary", "decimal", "hex", "octal"]:
        if key in data:
            val = str(data[key])
            if key == "binary":
                # Break long binary into groups of 8 for readability
                spaced = ' '.join([val[i:i+8] for i in range(0, len(val), 8)])
                val = f"[binary]{spaced}[/]"
            table.add_row(key.capitalize(), val)

    console.print(table)

    # 💾 Clipboard offer
    if CLIPBOARD_AVAILABLE and Confirm.ask("\n💾 Copy [bold]binary[/] result to clipboard?", default=True):
        try:
            bin_val = data.get("binary", "").replace(" ", "")  # raw bits
            pyperclip.copy(bin_val)
            rprint("[success]✅ Copied raw binary to clipboard![/]")
        except Exception as e:
            rprint(f"[error]❌ Clipboard failed: {e}[/]")

# 🛠️ Manual mode (precise control)
def manual_mode():
    rprint("\n[bold blue]🛠️ Manual Conversion[/]")
    rprint("[dim]Choose a specific conversion path:[/]")
    
    modes = [
        ("🔤 Text ↔ Binary", "text_bin"),
        ("🔟 Decimal ↔ Binary", "dec_bin"),
        ("🟪 Hex ↔ Binary", "hex_bin"),
        ("🟦 Octal ↔ Binary", "oct_bin"),
    ]
    
    mode_table = Table(show_header=False, box=None, padding=(0,1))
    for i, (name, _) in enumerate(modes, 1):
        mode_table.add_row(f"[bold]{i}.[/]", name)
    console.print(mode_table)

    choice = Prompt.ask(
        "\n[bold cyan]Select mode[/]",
        choices=[str(i) for i in range(1, len(modes)+1)],
        default="1"
    )

    # Helper: safe input with cancel
    def get_input(prompt: str) -> Optional[str]:
        try:
            return Prompt.ask(prompt, console=console)
        except KeyboardInterrupt:
            rprint("[yellow]\n🚪 Cancelled.[/]")
            return None

    try:
        idx = int(choice) - 1
        mode_name, mode_key = modes[idx]

        rprint(f"\n[bold]➡️ {mode_name}[/]")
        rprint("[dim]a → forward | b → reverse[/]")
        sub = Prompt.ask("Direction", choices=["a", "b"], default="a")

        if mode_key == "text_bin":
            if sub == "a":
                text = get_input("Enter text") or ""; 
                if not text: return
                result = text_to_binary(text)
                rprint(f"\n[info]🔤 Text:[/] [highlight]{text}[/]")
                rprint(f"[info]🔢 Binary:[/] [binary]{result}[/]")
            else:
                binary = get_input("Enter binary (e.g. 01001000 01101001)") or ""; 
                if not binary: return
                result = binary_to_text(binary)
                rprint(f"\n[info]🔢 Binary:[/] [binary]{binary}[/]")
                rprint(f"[info]🔤 Text:[/] [highlight]{result}[/]")

        elif mode_key == "dec_bin":
            if sub == "a":
                n = int(get_input("Enter decimal") or "0")
                result = decimal_to_binary(n)
                rprint(f"\n[info]🔟 Decimal:[/] [highlight]{n}[/]")
                rprint(f"[info]🔢 Binary:[/] [binary]{result}[/]")
            else:
                binary = get_input("Enter binary") or ""; 
                if not binary: return
                result = binary_to_decimal(binary)
                rprint(f"\n[info]🔢 Binary:[/] [binary]{binary}[/]")
                rprint(f"[info]🔟 Decimal:[/] [highlight]{result}[/]")

        elif mode_key == "hex_bin":
            if sub == "a":
                hx = get_input("Enter hex (e.g. 4A or 0x4A)") or ""; 
                if not hx: return
                result = hex_to_binary(hx)
                rprint(f"\n[info]🟪 Hex:[/] [highlight]{hx}[/]")
                rprint(f"[info]🔢 Binary:[/] [binary]{result}[/]")
            else:
                binary = get_input("Enter binary") or ""; 
                if not binary: return
                result = binary_to_hex(binary)
                rprint(f"\n[info]🔢 Binary:[/] [binary]{binary}[/]")
                rprint(f"[info]🟪 Hex:[/] [highlight]{result}[/]")

        elif mode_key == "oct_bin":
            if sub == "a":
                oc = get_input("Enter octal (e.g. 755)") or ""; 
                if not oc: return
                result = octal_to_binary(oc)
                rprint(f"\n[info]🟦 Octal:[/] [highlight]{oc}[/]")
                rprint(f"[info]🔢 Binary:[/] [binary]{result}[/]")
            else:
                binary = get_input("Enter binary") or ""; 
                if not binary: return
                result = binary_to_octal(binary)
                rprint(f"\n[info]🔢 Binary:[/] [binary]{binary}[/]")
                rprint(f"[info]🟦 Octal:[/] [highlight]{result}[/]")

    except ValueError as e:
        rprint(f"[error]❌ Invalid number: {e}[/]")
    except Exception as e:
        rprint(f"[error]💥 Unexpected error: {type(e).__name__}: {e}[/]")

# 📚 Help screen
def show_help():
    help_md = """
# 📘 BinaryFun Help

## 🌟 Key Features
- **Auto-Detect Mode (✨ Recommended)**  
  Paste *anything*: `"Hello"`, `1010`, `255`, `0xFF`, `777` → get *all* conversions.

- **Manual Mode**  
  Precise control for developers & learners.

## 💡 Tips
- Binary can be spaced: `01001000 01101001` = `"Hi"`
- Hex supports `0x`: `0x4869`
- Press `Ctrl+C` anytime to cancel.
- Results show **raw binary** (no spaces) for copying.

## 🛠️ Made with
- [`rich`](https://github.com/Textualize/rich) — for beautiful terminal UI
- Pure Python — no external runtime needed

> ⭐ Star this on GitHub if you love it!
"""
    console.print(Markdown(help_md))

# 🎯 Main entry
def main():
    # Clear screen (optional, for fresh start)
    if os.name == 'posix':  # Unix-like
        os.system('clear')
    else:  # Windows
        os.system('cls')

    show_title()
    time.sleep(0.4)
    typing_effect("Initializing BinaryFun engine...", 0.03)
    time.sleep(0.2)
    rprint("[success]✅ System ready![/] Let's convert some bits! 🚀\n")

    while True:
        try:
            # Main menu
            rprint("\n[bold]🎯 What would you like to do?[/]")
            menu_options = [
                ("✨ [bold]1.[/] Auto-Detect & Convert (Recommended!)"),
                ("🛠️  [bold]2.[/] Manual Conversion"),
                ("📘 [bold]3.[/] Help & Tips"),
                ("🚪 [bold]0.[/] Exit"),
            ]
            for opt in menu_options:
                rprint(opt)

            choice = Prompt.ask(
                "\n[bold cyan]Enter choice[/]",
                choices=["0", "1", "2", "3"],
                default="1"
            )

            if choice == "0":
                rprint("\n[bold yellow]Thanks for using BinaryFun! 🌟[/]")
                confetti_burst(2)
                time.sleep(1)
                break
            elif choice == "1":
                auto_mode()
            elif choice == "2":
                manual_mode()
            elif choice == "3":
                show_help()
            else:
                rprint("[error]Invalid choice.[/]")

            # Loop control
            console.line()
            if not Confirm.ask("[bold]🔁 Try another conversion?[/]", default=True):
                rprint("[dim]👋 See you next time![/]")
                break

        except KeyboardInterrupt:
            rprint("\n\n[yellow bold]👋 Interrupted. Goodbye![/]")
            break
        except Exception as e:
            rprint(f"[error bold]🔥 Crash! {e}[/]")
            if Confirm.ask("🐞 Show full traceback?", default=False):
                raise

# Allow `python -m binaryfun.cli`
if __name__ == "__main__":
    main()
