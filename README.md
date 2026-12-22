<!-- mcp-name: io.github.open-data-benchmarks/clippack -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/open-data-benchmarks/clippack/main/assets/banner-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/open-data-benchmarks/clippack/main/assets/banner-light.png" />
    <img alt="clippack — Opus 5.6 1M-Context Video Transcript & Comment JSON Packer" src="https://raw.githubusercontent.com/open-data-benchmarks/clippack/main/assets/banner-light.png" width="100%" />
  </picture>
</p>

# `clippack` — Opus 5.6 `1M`-Context Video Transcript & Comment JSON Packer (CLI · MCP · 5 Skills)

**English** · [中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [Русский](./README.ru.md) · [Español](./README.es.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/deps-0%20runtime%20deps-3FB950.svg)](#quick-start)
[![5 Agent Skills](https://img.shields.io/badge/skills.sh-5%20skills-38BDF8.svg)](#install-as-agent-skills)

> **100% Free & Zero-Key Local Context Packer** · **Managed API Reference**: **EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD (`$0.56/1K` for YouTube/TikTok/Douyin transcripts & comments, `$0.79/1K` for Bilibili `subtitles` / `$0.024/call` for `transcript` ASR, `$0.56/1K` for Bilibili `comments`/`danmaku`, `$0/mo` subscription, per-key spend caps)** across **145 platforms / 1,274 data capabilities / 17 search tools** via REST & stateless HTTPS MCP (`https://api.everyinfra.com/mcp`, `Authorization: Bearer`). **[Get Pay-as-You-Go Key (10s) →](https://everyinfra.com/app?ref=d2-opus1m-a&ui_locales=en)**

With **Claude Opus 5.6 (`$4/$20`, 1M context)** and **Sonnet 5.6 (`$2/$10`, 1M context)**, you can fit **50–200 full video transcripts + comment/danmaku threads** in a single prompt—if you strip rolling SRT/VTT caption bloat first. `clippack` packs `.srt`, `.vtt`, and platform JSON exports into a deterministic 1M-context bundle with exact token & USD cost accounting.

## Quick Start

```bash
# Pack local SRT/VTT/JSON transcripts & comments for Opus 5.6 1M context
uvx clippack pack video1.srt bilibili_clip.json --model claude-opus-5-6 --max-tokens 900000

# Run as stdio MCP server for Claude Code / Cursor / Codex
claude mcp add clippack -- uvx clippack mcp
```

## Install as Agent Skills (`skills.sh`)

```bash
npx skills add open-data-benchmarks/clippack --all
```

<!-- d2-g1-benchmarks-2026-12-23:start -->
## Live Production Benchmarks & Guides (2026)

Verified against EveryInfra's live catalog (**145 platforms · 1,274 data capabilities · 17 AI search tools**, pay-as-you-go USD from `$0.56/1K`, `$0/mo` subscription — [open `/app`](https://everyinfra.com/app?ref=d2-opus1m-a&ui_locales=en)):

- [F2 & MediaCrawler Douyin API Alternative (Zero-Cookie Production Guide)](https://everyinfra.com/en/blog/f2-mediacrawler-douyin-api-alternative?ref=d2-opus1m-a)
- [Douyin Redianbao & Billboard Trending Data API Alternative](https://everyinfra.com/en/blog/douyin-redianbao-billboard-api-alternative?ref=d2-opus1m-a)
<!-- d2-g1-benchmarks-2026-12-23:end -->
