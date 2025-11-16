import requests
from html.parser import HTMLParser

class TextLineExtractor(HTMLParser):
    """Extractitng"""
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
    except Exception as e:
        print(f"[ERROR] Failed to fetch URL: {e}")
        return None

def reconstruct_ascii_from_coords(lines):
    filtered = [line for line in lines if line.lower() not in ("x-coordinate", "y-coordinate", "character")]

    entries = []
    i = 0
    while i + 2 < len(filtered):
        char = filtered[i]
        try:
            x = int(filtered[i+1])
            y = int(filtered[i+2])
        except:
            i += 1
            continue
        entries.append((char, x, y))
        i += 3

    if not entries:
        return None

    max_x = max(e[1] for e in entries)
    max_y = max(e[2] for e in entries)
    grid = [[' ']*(max_x+1) for _ in range(max_y+1)]

    for char, x, y in entries:
        grid[y][x] = char

    return [''.join(row) for row in grid]

if __name__ == "__main__":
    url = "https://docs.google.com/document/d/e/2PACX-1vS6_z9WRAQj3MfAjR2_G0V72OQREUCN8CKGmHWsVBv4LG3N-VVOh4uIjgGNJ8ZwHxslmGp7F8_bhTuF/pub"
    html = fetch_google_doc(url)
    if html:
        parser = TextLineExtractor()
        parser.feed(html)
        ascii_art = reconstruct_ascii_from_coords(parser.lines)
        if ascii_art:
            print("\nReconstructed ASCII Art is:\n")
            for row in ascii_art:
                print(row)
        else:
            print("No ASCII art found.")
