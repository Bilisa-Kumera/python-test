
import requests
from html.parser import HTMLParser

class PreBlockParser(HTMLParser):
    """Extracting"""
    def __init__(self):
        super().__init__()
        self.in_pre = False
        self.blocks = []
        self.current = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == 'pre':
            self.in_pre = True

    def handle_endtag(self, tag):
        if tag.lower() == 'pre' and self.in_pre:
            self.in_pre = False
            if self.current:
                self.blocks.append('\n'.join(self.current))
                self.current = []

    def handle_data(self, data):
        if self.in_pre:
            lines = [line.rstrip() for line in data.splitlines() if line.strip()]
            self.current.extend(lines)

class TextLineExtractor(HTMLParser):
    """Extracts all text lines from HTML for coordinate-based parsing."""
    def __init__(self):
        super().__init__()
        self.lines = []

    def handle_data(self, data):
        for line in data.splitlines():
            line = line.strip()
            if line:
                self.lines.append(line)

def fetch_google_doc(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Failed to fetch URL: {e}")
        return None

def parse_coordinate_art(lines):
    """Parse coordinate-based ASCII art from text lines."""
    # Skip headers
    filtered = [line for line in lines if line.lower() not in ("x-coordinate", "y-coordinate", "character")]

    entries = []
    i = 0
    while i + 2 < len(filtered):
        char = filtered[i]
        try:
            x = int(filtered[i+1])
            y = int(filtered[i+2])
        except ValueError:
            i += 1
            continue
        entries.append((char, x, y))
        i += 3

    if not entries:
        return []

    max_x = max(e[1] for e in entries)
    max_y = max(e[2] for e in entries)
    grid = [[' ']*(max_x+1) for _ in range(max_y+1)]

    for char, x, y in entries:
        grid[y][x] = char

    return [''.join(row) for row in grid]

def display_blocks(blocks):
    if not blocks:
        print("[INFO] No ASCII art found in the document.")
        return
    for idx, block in enumerate(blocks, start=1):
        print("\n" + "-"*30 + f" Block {idx} " + "-"*30 + "\n")
        if isinstance(block, list):
            for row in block:
                print(row)
        else:
            print(block)

if __name__ == "__main__":
    url = "https://docs.google.com/document/d/e/2PACX-1vS6_z9WRAQj3MfAjR2_G0V72OQREUCN8CKGmHWsVBv4LG3N-VVOh4uIjgGNJ8ZwHxslmGp7F8_bhTuF/pub"

    html = fetch_google_doc(url)
    if not html:
        exit()

    pre_parser = PreBlockParser()
    pre_parser.feed(html)
    pre_blocks = pre_parser.blocks

    text_parser = TextLineExtractor()
    text_parser.feed(html)
    coord_blocks = parse_coordinate_art(text_parser.lines)

    all_blocks = pre_blocks + ([coord_blocks] if coord_blocks else [])

    display_blocks(all_blocks)
