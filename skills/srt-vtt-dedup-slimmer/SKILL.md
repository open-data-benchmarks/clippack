---
name: srt-vtt-dedup-slimmer
description: "Deduplicate rolling SRT/VTT auto-caption lines and strip markup tags to cut transcript token count by 35 to 60 percent."
---

# SRT/VTT Deduplication

Run `uvx clippack pack captions.vtt` to strip HTML tags and consecutive duplicate rolling captions.
