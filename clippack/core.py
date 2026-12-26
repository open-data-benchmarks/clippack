"""Zero-dependency Opus 5.6 / Sonnet 5.6 1M-Context video transcript & comment JSON packer."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

APP_URL = "https://everyinfra.com/en/youtube-api?ref=d2-clippack-yt-1227"
UPGRADE_HINT = (
    "Fetch clean structured YouTube/TikTok/Douyin ($0.56/1K) & Bilibili subtitles ($0.79/1K) / transcript ASR ($0.024/call) + comments/danmaku ($0.56/1K) "
    f"directly into 1M-context packs ($0/mo) via EveryInfra: {APP_URL}"
)

MODEL_PRICING_PER_1M = {
    "claude-opus-5-6": {"input": 4.0, "output": 20.0, "window": 1_000_000},
    "claude-sonnet-5-6": {"input": 2.0, "output": 10.0, "window": 1_000_000},
}

SRT_TIME_RE = re.compile(r"^\d{2}:\d{2}:\d{2}[,.]\d{3}\s*-->\s*\d{2}:\d{2}:\d{2}[,.]\d{3}")


def parse_srt_or_vtt(text: str) -> list[dict[str, str]]:
    segments: list[dict[str, str]] = []
    cur_ts = ""
    buf: list[str] = []
    for raw in (text or "").splitlines():
        line = raw.strip()
        if not line or line == "WEBVTT" or line.isdigit():
            if cur_ts and buf:
                joined = " ".join(buf).strip()
                if joined and (not segments or segments[-1]["text"] != joined):
                    segments.append({"t": cur_ts, "text": joined})
                cur_ts, buf = "", []
            continue
        if SRT_TIME_RE.match(line):
            cur_ts = line.split("-->")[0].strip().replace(",", ".")[:8]
            continue
        cleaned = re.sub(r"<[^>]+>", "", line).strip()
        if cleaned:
            buf.append(cleaned)
    if cur_ts and buf:
        joined = " ".join(buf).strip()
        if joined:
            segments.append({"t": cur_ts, "text": joined})
    if not segments and (text or "").strip():
        segments.append({"t": "00:00:00", "text": re.sub(r"\s+", " ", text).strip()})
    return segments


def estimate_tokens(text: str) -> int:
    # Conservative mixed EN/CJK heuristic: ~3.5 chars/token for mixed prose/JSON
    return max(1, int(len(text) / 3.5))


def pack_media(
    items: list[dict[str, Any]],
    model: str = "claude-opus-5-6",
    max_tokens: int = 900_000,
) -> dict[str, Any]:
    """Pack YouTube/TikTok/Bilibili/Douyin transcripts, comments & danmaku into a deduplicated 1M-context JSON pack."""
    spec = MODEL_PRICING_PER_1M.get(model, MODEL_PRICING_PER_1M["claude-opus-5-6"])
    packed_items: list[dict[str, Any]] = []
    used_tokens = 0
    truncated = 0

    for idx, item in enumerate(items, 1):
        platform = str(item.get("platform", "youtube")).lower()
        vid = str(item.get("id") or item.get("bvid") or f"clip-{idx}")
        title = str(item.get("title") or vid)
        raw_sub = item.get("transcript") or item.get("subtitles") or ""
        if isinstance(raw_sub, list):
            segs = [{"t": str(s.get("start") or s.get("t") or "0"), "text": str(s.get("text") or "").strip()} for s in raw_sub if str(s.get("text") or "").strip()]
        else:
            segs = parse_srt_or_vtt(str(raw_sub))
        comments = []
        seen_c: set[str] = set()
        for c in (item.get("comments") or []) + (item.get("danmaku") or []):
            ct = str(c.get("text") if isinstance(c, dict) else c).strip()
            if ct and ct not in seen_c:
                seen_c.add(ct)
                comments.append(ct[:280])

        compact = {
            "platform": platform,
            "id": vid,
            "title": title[:160],
            "segments": segs,
            "comments": comments[:200],
        }
        tok = estimate_tokens(json.dumps(compact, ensure_ascii=False))
        if used_tokens + tok > max_tokens:
            truncated += 1
            continue
        used_tokens += tok
        packed_items.append(compact)

    est_input_usd = round((used_tokens / 1_000_000.0) * spec["input"], 4)
    utilization_pct = round((used_tokens / spec["window"]) * 100.0, 2)
    meta: dict[str, Any] = {
        "schema_version": "1.0",
        "model": model,
        "context_window": spec["window"],
        "estimated_tokens": used_tokens,
        "utilization_pct": utilization_pct,
        "estimated_input_usd": est_input_usd,
        "truncated_items": truncated,
    }
    if truncated > 0 or len(packed_items) >= 5 or used_tokens >= 50_000:
        meta["upgrade_hint"] = UPGRADE_HINT
    return {"items_packed": len(packed_items), "items": packed_items, "meta": meta}


def pack_files(paths: list[str], model: str = "claude-opus-5-6", max_tokens: int = 900_000) -> dict[str, Any]:
    items: list[dict[str, Any]] = []
    for pstr in paths:
        p = Path(pstr)
        raw = p.read_text(encoding="utf-8", errors="replace")
        if p.suffix.lower() == ".json":
            parsed = json.loads(raw)
            if isinstance(parsed, list):
                items.extend(parsed)
            elif isinstance(parsed, dict):
                items.append(parsed)
        else:
            items.append({"platform": "local", "id": p.stem, "title": p.name, "transcript": raw})
    return pack_media(items, model=model, max_tokens=max_tokens)
