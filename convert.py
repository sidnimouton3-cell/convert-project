# convert.py
# Lookup table initialized before the function
DIGIT_MAP = {str(i): i for i in range(10)}
DIGIT_MAP.update({chr(ord('A') + i): 10 + i for i in range(6)})  # A..F -> 10..15

def repToDecimal(rep: str, base: int) -> int:
    """
    Convert the string representation `rep` in base `base` to a decimal integer.
    Supports digits 0-9 and letters A-F (case-insensitive).
    Raises ValueError for invalid digits or digits >= base.
    """
    if base < 2 or base > 16:
        raise ValueError("Base must be between 2 and 16.")

    rep = rep.strip()
    if rep == "":
        raise ValueError("Empty representation provided.")

    total = 0
    for ch in rep:
        ch = ch.upper()
        if ch not in DIGIT_MAP:
            raise ValueError(f"Invalid digit '{ch}' in representation.")
        value = DIGIT_MAP[ch]
        if value >= base:
            raise ValueError(f"Digit '{ch}' (value {value}) not valid for base {base}.")
        # shift existing total by base and add current digit value
        total = total * base + value

    return total

def main():
    tests = [
        ("10", 8),
        ("10", 16),
        ("FF", 16),
        ("101", 2),
        ("7B", 16),
        ("0", 2),
        ("1A", 11),  # A = 10, 1*11 + 10 = 21
    ]

    for rep, base in tests:
        try:
            dec = repToDecimal(rep, base)
            print(f"repToDecimal({rep!r}, {base}) -> {dec}")
        except ValueError as e:
            print(f"Error converting {rep!r} in base {base}: {e}")

if __name__ == "__main__":
    main()
