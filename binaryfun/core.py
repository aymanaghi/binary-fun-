# binaryfun/core.py
"""
Core conversion functions — no dependencies, no I/O.
Pure, testable logic. ✅
"""

def text_to_binary(text: str) -> str:
    """Convert text to space-separated 8-bit binary."""
    return ' '.join(format(ord(char), '08b') for char in text)

def binary_to_text(binary: str) -> str:
    """Convert space-separated binary to text."""
    parts = binary.replace('\n', ' ').split()
    return ''.join(chr(int(b.strip(), 2)) for b in parts if b.strip())

def decimal_to_binary(n: int) -> str:
    """Convert signed decimal integer to binary string (no '0b')."""
    if n >= 0:
        return bin(n)[2:]
    else:
        return '-' + bin(n)[3:]  # bin(-5) → '-0b101' → '-101'

def binary_to_decimal(binary: str) -> int:
    """Convert binary string (with optional spaces) to decimal."""
    return int(binary.replace(' ', ''), 2)

def hex_to_binary(h: str) -> str:
    """Convert hex (e.g., 'FF' or '0xFF') to binary."""
    h_clean = h.lower().replace('0x', '')
    return bin(int(h_clean, 16))[2:]

def binary_to_hex(binary: str) -> str:
    """Convert binary to lowercase hex (no '0x')."""
    return hex(int(binary.replace(' ', ''), 2))[2:]

def octal_to_binary(o: str) -> str:
    """Convert octal string to binary."""
    return bin(int(o, 8))[2:]

def binary_to_octal(binary: str) -> str:
    """Convert binary to octal."""
    return oct(int(binary.replace(' ', ''), 2))[2:]

def auto_detect_and_convert(value: str):
    """
    Auto-detect input type and return full conversion dict.
    Returns (data: dict | None, error: str | None)
    """
    value = value.strip()
    if not value:
        return None, "❌ Input is empty."

    # 🔍 Try Binary (only 0, 1, spaces)
    if all(c in '01 ' for c in value):
        try:
            clean_bin = value.replace(' ', '')
            if not clean_bin:
                raise ValueError("Empty binary")
            text = binary_to_text(value)
            dec = binary_to_decimal(value)
            hx = binary_to_hex(value)
            oc = binary_to_octal(value)
            return {
                "type": "binary",
                "binary": value,
                "text": text,
                "decimal": dec,
                "hex": hx,
                "octal": oc
            }, None
        except Exception:
            pass  # Not valid binary → try next

    # 🔤 Try Text (has letters or punctuation)
    if any(c.isalpha() or c in '.,!?;:\'"()[]{} ' for c in value):
        try:
            bin_repr = text_to_binary(value)
            return {"type": "text", "text": value, "binary": bin_repr}, None
        except Exception:
            pass

    # 🔢 Try Hex (0x... or [0-9a-fA-F]+)
    hex_clean = value.lower().replace('0x', '')
    if hex_clean and all(c in '0123456789abcdef' for c in hex_clean):
        try:
            bin_repr = hex_to_binary(value)
            return {"type": "hex", "hex": value, "binary": bin_repr}, None
        except Exception:
            pass

    # 🔟 Try Decimal (int)
    try:
        n = int(value)
        bin_repr = decimal_to_binary(n)
        return {"type": "decimal", "decimal": n, "binary": bin_repr}, None
    except ValueError:
        pass

    # 🔷 Try Octal (digits 0–7 only, no '0o' prefix required)
    if value and all(c in '01234567' for c in value):
        try:
            bin_repr = octal_to_binary(value)
            return {"type": "octal", "octal": value, "binary": bin_repr}, None
        except Exception:
            pass

    return None, f"⚠️ Could not detect format of: `{value[:30]}{'...' if len(value) > 30 else ''}`"
