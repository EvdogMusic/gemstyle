import re
import sys

def minify(text: str) -> str:
    """Minifies gemstyle to a single line to be more machine-readable. Removes comment lines."""
    lines = [l.removeprefix("~ ").strip() for l in text.strip().splitlines() if l.startswith("~")]
    if not lines:
        raise ValueError("No Style lines found in input")
    return "~" + ";".join(re.sub(r'\s+', '', l) for l in lines)

TAGS = re.compile(r'^(###|##|#|=>|>|\*)')

def unminify(text: str) -> str:
    """Unminifies gemstyle to multiple lines to be more human-readable"""
    if not text.startswith("~"):
        raise ValueError("File does not start with '~'. Are you sure this is a minified gemstyle file?")
        
    text = text.removeprefix("~")
    lines = []
    
    for part in text.split(";"):
        key, _, value = part.partition(":")
        m = TAGS.match(key)
        tag = f'{m.group(1)} ' if m else ""
        key = key[m.end():] if m else key
        lines.append(f"~ {tag}{key}: {value}")
    return "\n".join(lines)

def main():
    """Takes user prompt to minify/unminify a gemstyle file"""
    if len(sys.argv) < 3:
        # Error if user didn't put enough arguments
        print("Usage: python3 gemstyle_minify-unminify.py [minify|unminify] <input.gmi.style> [output.gmi.style]", file=sys.stderr)
        sys.exit(1)

    mode, input_path = sys.argv[1], sys.argv[2]
    output_path = sys.argv[3] if len(sys.argv) > 3 else f'{mode}-{input_path}'
    
    try:
        with open(input_path) as gem:
            text = gem.read()
    except FileNotFoundError:
        # Error if user didn't give an input path
        print(f"File not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    if mode == "minify":
        result = minify(text)
    elif mode == "unminify":
        result = unminify(text)
    else:
        # Error if user didn't select minify/unminify
        print("Please select 'minify' or 'unminify'", file=sys.stderr)
        sys.exit(1)
    
    with open(output_path, "w") as gem:
        gem.write(result)

if __name__ == "__main__":
    main()