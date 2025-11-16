ASCII Art Viewer (Python)

Description

A Python script that fetches and displays ASCII art from a published Google Docs page.
The script automatically detects and renders ASCII art in the terminal, handling:

<pre> blocks (classic ASCII formatting).

Coordinate-based ASCII art (character + x + y positions).

It reconstructs the art accurately and prints it with clear block separators.

Features

Fetches Google Docs HTML using requests.

Parses HTML efficiently using HTMLParser.

Supports multiple ASCII art blocks.

Robust against headers, extra text, and large documents.

Prints ASCII art neatly in terminal.

Requirements

Python 3.8+

requests library

Install requests if you don’t have it:

pip install requests

Usage

Clone/download the script.

Update the URL in test.py to the published Google Doc:

url = "YOUR_GOOGLE_DOC_PUBLISHED_URL"


Run the script:

python test.py


The ASCII art will appear in your terminal.

Example Output
 ------------------
-----░░-----------░
----░██-----------█
---░███-----------█
...

Notes

Works for both <pre>-formatted ASCII art and coordinate-based ASCII art.

Handles large documents efficiently without freezing.
