import urllib.request

SOURCES = [
    {
        "name": "T-Sports HD",
        "group": "Sports",
        "url": "https://s1.itcnbd.live/T-Sports-HD/tracks-v1a1/mono.m3u8?remote=no_check_ip&token=303e0f5197e51c350554d2ec8370373221dc8813-1e370cbb03be507d-1798743234-1798728834",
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
