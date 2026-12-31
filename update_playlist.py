import urllib.request

# Replace with your own free-to-air / public stream URLs
SOURCES = [
    {
        "name": "Sample News HD",
        "group": "News",
        "url": "https://example.com/live/news/playlist.m3u8",
    },
    {
        "name": "Sample Sports",
        "group": "Sports",
        "url": "https://example.com/live/sports/index.m3u8",
    },
]


def is_alive(url, timeout=8):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(
                url,
                method=method,
                headers={"User-Agent": "Mozilla/5.0"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return 200 <= resp.status < 400
        except Exception:
            continue
    return False


lines = ["#EXTM3U"]
for ch in SOURCES:
    if is_alive(ch["url"]):
        lines.append(f'#EXTINF:-1 group-title="{ch["group"]}",{ch["name"]}')
        lines.append(ch["url"])

with open("playlist.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
