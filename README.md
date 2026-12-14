# YemaPT for qBittorrent

[中文安装说明](README.zh-CN.md)

Search YemaPT from the qBittorrent Search tab with Python 3.9+ and a personal API Auth Key. The plugin uses Nova and the Python standard library.

1. Enable Search in qBittorrent. Under Search plugins, select Install a new one → Local file and choose `yemapt.py`.
2. Locate the installed `nova3/engines/yemapt.py` in the qBittorrent profile. Copy `yemapt.json.example` next to **that installed copy** and name it `yemapt.json`. Set `authkey` to your key from User Center → Security → API Auth Key. Do not include a Bearer prefix. Alternatively set `YEMAPT_AUTHKEY` for the qBittorrent process. The environment variable takes precedence.
3. Restrict read access to the account running qBittorrent. Restart qBittorrent, select YemaPT and search for a title. Use the Download action inside qBittorrent. A copied search link contains only a torrent ID and cannot download a file on its own.

Each search reads up to five pages of 100 results. Nova requests a fresh download token when you download. Both keys and torrent files are private. Never share them. If the key expires, replace it. For a container, keep the config in its persistent profile volume.

Run `python3 -m unittest` in this repository for offline tests.
