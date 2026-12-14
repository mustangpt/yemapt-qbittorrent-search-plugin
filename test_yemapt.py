import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.parse import parse_qs, urlsplit

sys.modules.setdefault("novaprinter", Mock())
import yemapt as y

ITEM = """<item><title>测试 | 片名</title><comments>https://example.org/#/torrent/detail/7</comments>
<link>https://example.org/?token=hidden</link><torznab:attr name="size" value="12"/>
<torznab:attr name="seeders" value="4"/></item>"""
FEED = (
    '<rss xmlns:torznab="http://torznab.com/schemas/2015/feed"><channel>'
    + ITEM * 100
    + "</channel></rss>"
).encode()


@patch.object(y, "authkey", return_value="sample")
@patch.object(y, "request")
class TestPlugin(unittest.TestCase):
    def test_search(self, req, _):
        req.return_value = FEED
        with patch.object(y, "prettyPrinter") as printer:
            y.yemapt().search("%E6%B5%8B%E8%AF%95", "movies")
        (row,) = printer.call_args.args
        self.assertEqual(printer.call_count, 1)
        self.assertEqual(row["seeds"], 4)
        self.assertNotIn("hidden", str(row))
        self.assertNotIn("sample", str(row))
        params = parse_qs(urlsplit(req.call_args.args[0]).query)
        self.assertEqual(
            (params["cat"], params["q"], params["offset"]),
            (["2000"], ["测试"], ["100"]),
        )

    def test_truncated_feed(self, req, _):
        req.side_effect = [EOFError(), FEED]
        self.assertEqual(next(y.results("demo", ""))["size"], "12")
        self.assertEqual(req.call_count, 2)

    def test_download(self, req, _):
        req.side_effect = [b'{"success":true,"data":"+/="}', b"d4:infodee"]
        with redirect_stdout(io.StringIO()) as out:
            y.yemapt().download_torrent(y.BASE + y.KEY_PATH + "7")
        path = Path(out.getvalue().split()[0])
        self.addCleanup(path.unlink)
        self.assertEqual(path.read_bytes(), b"d4:infodee")
        self.assertEqual(
            req.call_args.args, ("/api/torrent/download1?token=%2B%2F%3D",)
        )

    def test_reject(self, req, _):
        y.yemapt().download_torrent("https://example.org/7")
        req.assert_not_called()
        req.return_value = b'{"success":false}'
        with redirect_stdout(io.StringIO()) as out:
            y.yemapt().download_torrent(y.BASE + y.KEY_PATH + "7")
        self.assertFalse(out.getvalue())
