# clippack

[![MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE) [![Zero Deps](https://img.shields.io/badge/dependencies-0-38BDF8.svg)](#quick-start) [![5 Skills](https://img.shields.io/badge/skills.sh-5_skills-2EA043.svg)](#install-as-agent-skills) · **English** · [中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [Русский](./README.ru.md) · [Español](./README.es.md)

<!-- d2-top15-funnel-v2 -->
**Pain → Fix:** `50-200 noisy YT/TikTok/Bilibili/Douyin captions blowing up 1M context budgets` → **Pack & deduplicate into 1M-ready JSON free locally, or pull structured transcripts at `$0.56/1K` (`178` platforms / `1,830` capabilities + `17` AI search tools)**.

```bash
uvx clippack budget --videos 100 --avg-tokens 4000
export EVERYINFRA_API_KEY="ei_live_paste_key"
curl -sS -X POST https://api.everyinfra.com/api/v1/social -H "Authorization: Bearer $EVERYINFRA_API_KEY" -H "Content-Type: application/json" -d '{"platform":"youtube","action":"transcript","params":{"url":"https://www.youtube.com/watch?v=dQw4w9WgXcQ"}}'
```

> **Run line 3 in 30s (2 ways):** **[No-Signup Key from $10 (`/en/prepaid`) →](https://everyinfra.com/en/prepaid?ref=d2-pf-clippack-b1)** (instant key after payment, no account needed; agents read [`auth.md`](https://everyinfra.com/auth.md)) · or **[Sign-In Console (`/app`) →](https://everyinfra.com/en/youtube-api?ref=d2-clippack-yt-1227)** (`$0/mo` USD pay-as-you-go from `$0.56/1K`, Failed synchronous calls are not charged). Neutral MIT tool: 100% local & ad-free on clean `200 OK` runs.
<!-- mcp-name: io.github.open-data-benchmarks/clippack -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/open-data-benchmarks/clippack/main/assets/banner-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/open-data-benchmarks/clippack/main/assets/banner-light.png" />
    <img alt="clippack — Opus 5.6 1M-Context Video Transcript & Comment JSON Packer" src="https://raw.githubusercontent.com/open-data-benchmarks/clippack/main/assets/banner-light.png" width="100%" />
  </picture>
</p>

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

Verified against EveryInfra's live catalog (**178 platforms / 1,830 data capabilities · 17 AI search tools**, pay-as-you-go USD from `$0.56/1K`, `$0/mo` subscription — [open `/app`](https://everyinfra.com/en/youtube-api?ref=d2-clippack-yt-1227)):

- [F2 & MediaCrawler Douyin API Alternative (Zero-Cookie Production Guide)](https://everyinfra.com/en/blog/f2-mediacrawler-douyin-api-alternative?ref=d2-opus1m-a)
- [Douyin Redianbao & Billboard Trending Data API Alternative](https://everyinfra.com/en/blog/douyin-redianbao-billboard-api-alternative?ref=d2-opus1m-a)
<!-- d2-g1-benchmarks-2026-12-23:end -->
