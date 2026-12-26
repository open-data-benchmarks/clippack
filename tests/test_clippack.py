import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from clippack.core import pack_media, parse_srt_or_vtt

class TestClipPack(unittest.TestCase):
    def test_srt_dedup(self):
        srt = "1\n00:00:01,000 --> 00:00:03,000\nHello world\n\n2\n00:00:03,000 --> 00:00:05,000\nHello world\n\n3\n00:00:05,000 --> 00:00:07,000\nNext line\n"
        segs = parse_srt_or_vtt(srt)
        self.assertEqual(len(segs), 2)

    def test_pack_small_silent_and_large_non_tty_hint(self):
        small = pack_media([{"platform": "bilibili", "id": "BV1xx", "transcript": "hi", "comments": ["a", "a", "b"]}])
        self.assertEqual(small["items_packed"], 1)
        self.assertEqual(len(small["items"][0]["comments"]), 2)
        self.assertNotIn("upgrade_hint", small["meta"])

        many = [{"platform": "youtube", "id": f"v{i}", "transcript": "word " * 100} for i in range(6)]
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "batch.json"
            f.write_text(json.dumps(many))
            p = subprocess.run([sys.executable, "-m", "clippack.cli", "pack", str(f)], capture_output=True, text=True, check=True)
            d = json.loads(p.stdout)
            self.assertEqual(d["items_packed"], 6)
            self.assertIn("everyinfra.com/en/youtube-api?ref=d2-clippack-yt-1227", d["meta"]["upgrade_hint"])
            self.assertIn("everyinfra.com/en/youtube-api?ref=d2-clippack-yt-1227", p.stderr)

    def test_mcp_rpc(self):
        inp = "\n".join([
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "clippack_estimate_1m_budget", "arguments": {"video_count": 100, "avg_tokens_per_video": 4000}}}),
        ]) + "\n"
        p = subprocess.run([sys.executable, "-m", "clippack.cli", "mcp"], input=inp, capture_output=True, text=True, check=True)
        lines = [json.loads(x) for x in p.stdout.strip().splitlines()]
        self.assertEqual(len(lines[1]["result"]["tools"]), 2)
        self.assertTrue(lines[2]["result"]["structuredContent"]["fits_single_1m_call"])

if __name__ == "__main__":
    unittest.main()
