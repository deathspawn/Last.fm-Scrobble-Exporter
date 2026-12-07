# Last.fm Scrobble Exporter

A lightweight Python utility to fetch and export your full Last.fm listening history into a clean, human-readable text file (`scrobbles.txt`).

## Features

- **Full History Streaming:** Uses `pylast` to stream and save your entire scrobble history directly to disk without holding everything in memory.
- **Built-in Rate Limiting:** Automatically respects Last.fm API rate limits via `network.enable_rate_limit()`, printing progress updates every 500 tracks.
- **Clean Output Format:** Saves every track with its timestamp, artist, track title, and album in a consistent, easy-to-parse plain text layout.

## Prerequisites

- Python 3.8 or higher
- A free [Last.fm API account](https://www.last.fm/api/account/create) to generate an API Key
- The `pylast` library:
  ```bash
  pip install pylast
  ```

## Usage

1. Clone or download this repository:
   ```bash
   git clone https://github.com/deathspawn/Last.fm-Scrobble-Exporter.git
   cd Last.fm-Scrobble-Exporter
   ```

2. Open `export_scrobbles.py` and replace the placeholder values with your **Last.fm API Key** and **Last.fm Username**:
   ```python
   API_KEY = "YOUR_LASTFM_API_KEY"
   USERNAME = "YOUR_LASTFM_USERNAME"
   ```

3. Run the exporter:
   ```bash
   python export_scrobbles.py
   ```

4. Once finished, your complete listening history will be saved to `scrobbles.txt` in the same directory.

## Output Format

Each line in `scrobbles.txt` is formatted with the date/time, artist, track title, and album:

```text
2026-12-07 15:30 | Artist Name - Track Name [Album Name]
```

*(Tracks without album metadata on Last.fm will default to `[Unknown Album]`.)*

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
