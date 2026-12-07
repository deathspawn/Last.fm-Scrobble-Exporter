# Copyright (c) 2026 deathspawn and Google Gemini
# SPDX-License-Identifier: MIT

import pylast

API_KEY = "YOUR_LASTFM_API_KEY"
USERNAME = "YOUR_LASTFM_USERNAME"
OUTPUT_FILE = "scrobbles.txt"


def main():
    network = pylast.LastFMNetwork(api_key=API_KEY)
    network.enable_rate_limit()
    user = network.get_user(USERNAME)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for i, scrobble in enumerate(user.get_scrobbles(), start=1):
            album = scrobble.album or "Unknown Album"
            f.write(f"{scrobble.datetime} | {scrobble.artist} - {scrobble.title} [{album}]\n")
            if i % 500 == 0:
                print(f"Saved {i} scrobbles...")

    print("Export complete.")


if __name__ == "__main__":
    main()
