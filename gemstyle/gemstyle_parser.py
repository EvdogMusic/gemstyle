from gemstyle_minifyunminify import unminify
from strip_style_line import split_style_line
from re import fullmatch
from os import path
from json import dumps
import sys

MAX_BYTES = 8192
TAGS = ("###", "##", "#", "=>", ">", "*")

RULES = {
    # "key": ("type", allowed_tags, allowed-values-or-bounds); 'set()' means "does not accept tags"
    # Version key
    "gemstyle": ("semver", set(), None),
    # Standard keys
    "light-back-color": ("hex", set(), None),
    "dark-back-color": ("hex", set(), None),
    "light-font-color": ("hex", set(TAGS), None),
    "dark-font-color": ("hex", set(TAGS), None),
    "family": ("enum", set(TAGS), {"serif", "sans-serif", "monospace", "cursive", "fantasy", "system", "cjk-serif"}),
    "weight": ("enum", set(TAGS), {"normal", "bold"}),
    "slant": ("enum", set(TAGS), {"normal", "italic"}),
    "size": ("float", set(TAGS), (0.5, 2.0)),
    "font-spacing": ("float", set(TAGS), (0.5, 2.0)),
    "line-spacing": ("float", set(TAGS), (0.5, 2.0)),
    "align": ("enum", set(TAGS), {"left", "center", "right", "justified"}),
    "direction": ("enum", set(), {"left-right", "right-left", "top-bottom", "bottom-top"}),
    # Experimental keys
    "saturation": ("float", set(), (0.5, 2.0)),
    "scroll-behavior": ("enum", set(), {"none", "smooth"}),
    "load-effect": ("enum", set(), {"none", "fade-in", "slide-up"}),
    "scroll-snap": ("enum", set(), {"none", "proximity"}),
    "sticky": ("enum", set(), {"none", "last-heading", "all-headings"}),
    "collapsible": ("enum", {"#", "##", "###"}, {"none", "passive", "active"}),
}

def is_minified(text: str) -> bool:
    """Checks if the input gemstyle has been minified"""
    text = text.strip()
    return (
        text.startswith("~")
        and ";" in text
        and not any(ch.isspace() for ch in text)
    )

def parse_gemstyle_str(text: str) -> dict[str, dict[str, str | float]]:
    """Reads a .gmi.style string, or minified style line, and returns a nested dict: {tag: {key: value}}"""
    result: dict[str, dict[str, str | float]] = {"default": {}}
    
    # Rejects >8kB strings. Real files won't be >2kB; buffer for future-proofing.
    if len(text.encode("utf-8", errors="replace")) > MAX_BYTES:
        print("Input larger than 8kB. Are you sure this is valid gemstyle?", file=sys.stderr)
        return result

    if is_minified(text):
        text = unminify(text)

    for line in text.splitlines():
        line = line.strip()
        # Style line acceptance filter. Real style lines won't be > len(28); buffer for future-proofing.
        if not line.startswith("~") or ":" not in line or len(line) > 64:
            continue

        key, val = (part.strip() for part in line[1:].split(":", 1))

        # Match optional tag (longest first)
        tag = "default"
        for t in TAGS:
            if key.startswith(t):
                tag = t
                key = key[len(t):].strip()
                break

        # Rejects any non-valid key
        if key not in RULES:
            continue

        # Rejects any non-valid tag
        kind, allowed_tags, constraint = RULES[key]
        if tag != "default" and tag not in allowed_tags:
            continue

        # Validates and normalises the key's value
        if kind == "hex" and fullmatch(r"#[0-9a-fA-F]{3,4}", val):
            parsed_val = val.upper()
        elif kind == "float":
            try:
                num = float(val)
                if not (constraint[0] <= num <= constraint[1]):
                    continue
                parsed_val = round(num, 2)
            except ValueError:
                continue
        elif kind == "enum" and val in constraint:
            parsed_val = val
        elif kind == "semver" and fullmatch(r"\d+\.\d+(\.\d+)?", val):
            parsed_val = ".".join(val.split(".")[:2])
        else:
            continue

        result.setdefault(tag, {})[key] = parsed_val

    return result

def extract_style_line(gemtext: str) -> tuple[str, dict[str, dict[str, str | float]]]:
    """Extracts and parses a Style line from a .gmi string, returning (unstyled_gemtext, styles)."""
    unstyled_gemtext, style_line = split_style_line(gemtext)
    if not style_line:
        return unstyled_gemtext, {"default": {}}
        
    return unstyled_gemtext, parse_gemstyle_str(style_line)

def parse_gemstyle_file(filepath: str) -> dict[str, dict[str, str | float]]:
    """Reads a .gmi.style file and returns a nested dict: {tag: {key: value}}"""
    result: dict[str, dict[str, str | float]] = {"default": {}}
    
    try:
        # Rejects >8kB files. Real files won't be >2kB; buffer for future-proofing.
        if path.getsize(filepath) > MAX_BYTES:
            print("File larger than 8kB. Are you sure you selected a gemstyle file?", file=sys.stderr)
            return result
        with open(filepath, encoding="utf-8", errors="replace") as input_file:
            text = input_file.read()
    except OSError:
        print(f"Can't read {filepath}", file=sys.stderr)
        return result

    return parse_gemstyle_str(text)

def parse_gemtext_file(filepath: str) -> tuple[str, dict[str, dict[str, str | float]]]:
    """Reads a .gmi file and returns (unstyled_gemtext, styles)"""
    try:
        with open(filepath, encoding="utf-8", errors="replace") as input_file:
            text = input_file.read()
    except OSError:
        print(f"Can't read {filepath}", file=sys.stderr)
        return result
    
    return extract_style_line(gemtext)

if __name__ == "__main__":
    # Error message if user forgets to input a gemstyle file
    if len(sys.argv) < 2:
        print("Usage: python gemstyle_parser.py <file.gmi.style> [output.json]", file=sys.stderr)
        sys.exit(1)

    output_data = parse_gemstyle_file(sys.argv[1])
    json_output = dumps(output_data, indent=2)

    # Writes to an output file, if specified
    if len(sys.argv) >= 3:
        try:
            with open(sys.argv[2], "w", encoding="utf-8") as f:
                f.write(json_output + "\n")
        except OSError as e:
            print(f"Error writing output: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print(json_output)