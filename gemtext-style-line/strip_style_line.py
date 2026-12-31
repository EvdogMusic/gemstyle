import sys

def split_style_line(gemtext: str) -> tuple[str, str | None]:
    """Splits a .gmi string into (gemtext_without_style_line, style_line/None)"""
    # returns blank `.gmi` file as blank; avoids IndexError.
    if not gemtext:
        return gemtext, None

    lines = gemtext.splitlines(keepends=True)

    # normal mode/pre-formatted mode toggle checker
    normal_mode = True
    for line in lines[:-1]:
        if line.startswith("```"):
            normal_mode = not normal_mode

    # If last line is Style line, split it
    last_line = lines[-1].rstrip("\r\n")
    if normal_mode and last_line.startswith("~") and not any(ch.isspace() for ch in last_line):
        lines.pop()
        return "".join(lines), last_line
    else:
        return gemtext, None

def strip_style_line(gemtext: str) -> str:
    """Strips the file line from a string if it's a Style line."""
    unstyled_gemtext, _ = split_style_line(gemtext)
    return unstyled_gemtext

def strip_style_line_from_file(filepath: str) -> str:
    """Strips a Style line from a .gmi file, overwriting it."""
    with open(filepath, encoding="utf-8") as gem:
        content = gem.read()
    result = strip_style_line(content)
    with open(filepath, "w", encoding="utf-8", newline="") as gem:
        gem.write(result)
    return result

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python strip_style_line.py <file.gmi>", file=sys.stderr)
        sys.exit(1)
    strip_style_line_from_file(sys.argv[1])
