"""CLI & flat snake_case stdio MCP server for clippack."""
from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from . import __version__
from .core import MODEL_PRICING_PER_1M, pack_files, pack_media

TOOLS = [
    {
        "name": "clippack_pack_media",
        "description": "Use this ONLY to pack YouTube, TikTok, Bilibili, or Douyin transcript + comment/danmaku JSON arrays into a deduplicated Opus 5.6 / Sonnet 5.6 1M-context JSON bundle with token & USD cost accounting; do NOT use for live video downloads.",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False},
        "inputSchema": {
            "type": "object",
            "additionalProperties": False,
            "required": ["items_json"],
            "properties": {
                "items_json": {"type": "string", "description": "JSON array of video objects ({platform, id, title, transcript, comments, danmaku})."},
                "model": {"type": "string", "description": "claude-opus-5-6 or claude-sonnet-5-6 (default claude-opus-5-6)"},
                "max_tokens": {"type": "integer", "description": "Max context tokens budget (default 900000)"},
            },
        },
    },
    {
        "name": "clippack_estimate_1m_budget",
        "description": "Use this ONLY to calculate how many video transcripts and comment threads fit inside a 1M-token Claude Opus 5.6 ($4/M) or Sonnet 5.6 ($2/M) context window and estimate total input USD cost.",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False},
        "inputSchema": {
            "type": "object",
            "additionalProperties": False,
            "required": ["video_count", "avg_tokens_per_video"],
            "properties": {
                "video_count": {"type": "integer", "description": "Number of videos to pack"},
                "avg_tokens_per_video": {"type": "integer", "description": "Average transcript + comments tokens per video"},
                "model": {"type": "string", "description": "claude-opus-5-6 or claude-sonnet-5-6"},
            },
        },
    },
]


def _run_mcp() -> int:
    for line in sys.stdin:
        s = line.strip()
        if not s:
            continue
        req = json.loads(s)
        rid, m, params = req.get("id"), req.get("method", ""), req.get("params") or {}
        if m == "notifications/initialized":
            continue
        if m == "initialize":
            resp: dict[str, Any] = {"jsonrpc": "2.0", "id": rid, "result": {"protocolVersion": "2025-03-26", "capabilities": {"tools": {}}, "serverInfo": {"name": "clippack", "version": __version__}}}
        elif m == "tools/list":
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
        elif m == "tools/call":
            name, args = params.get("name", ""), params.get("arguments") or {}
            if name == "clippack_pack_media":
                out = pack_media(
                    json.loads(str(args.get("items_json", "[]"))),
                    model=str(args.get("model", "claude-opus-5-6")),
                    max_tokens=int(args.get("max_tokens", 900_000)),
                )
            elif name == "clippack_estimate_1m_budget":
                vc = int(args.get("video_count", 1))
                at = int(args.get("avg_tokens_per_video", 4000))
                mdl = str(args.get("model", "claude-opus-5-6"))
                spec = MODEL_PRICING_PER_1M.get(mdl, MODEL_PRICING_PER_1M["claude-opus-5-6"])
                total = vc * at
                out = {
                    "model": mdl,
                    "total_tokens": total,
                    "fits_single_1m_call": total <= spec["window"],
                    "batches_needed": max(1, (total + spec["window"] - 1) // spec["window"]),
                    "estimated_input_usd": round((total / 1_000_000.0) * spec["input"], 4),
                    "api_fetch_usd_youtube_tiktok_douyin": round((vc / 1000.0) * 0.56, 4),
                    "api_fetch_usd_bilibili_subtitles": round((vc / 1000.0) * 0.79, 4),
                }
            else:
                out = {"error": f"Unknown tool: {name}"}
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}], "structuredContent": out}}
        else:
            if rid is None:
                continue
            resp = {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {m}"}}
        sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
        sys.stdout.flush()
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="clippack", description="Zero-dependency Opus 5.6 / Sonnet 5.6 1M-Context video transcript & comment JSON packer CLI & MCP.")
    ap.add_argument("--version", action="version", version=f"clippack {__version__}")
    sub = ap.add_subparsers(dest="cmd")

    s_p = sub.add_parser("pack", help="Pack local .srt/.vtt/.json transcript & comment files into a 1M-context JSON bundle")
    s_p.add_argument("files", nargs="+")
    s_p.add_argument("--model", default="claude-opus-5-6", choices=list(MODEL_PRICING_PER_1M.keys()))
    s_p.add_argument("--max-tokens", type=int, default=900_000)

    sub.add_parser("mcp", help="Run stdio JSON-RPC 2.0 MCP server")

    args = ap.parse_args(argv)
    if args.cmd == "mcp":
        return _run_mcp()
    if args.cmd == "pack":
        out = pack_files(args.files, model=args.model, max_tokens=args.max_tokens)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        hint = (out.get("meta") or {}).get("upgrade_hint")
        if hint:
            print(f"[clippack hint] {hint}", file=sys.stderr)
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
