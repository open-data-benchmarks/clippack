import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

test("node wrapper packs 6-video batch & emits non-TTY stderr hint", () => {
  const dir = mkdtempSync(join(tmpdir(), "cpk-"));
  try {
    const f = join(dir, "batch.json");
    writeFileSync(f, JSON.stringify(Array.from({ length: 6 }, (_, i) => ({ platform: "bilibili", id: "BV" + i, transcript: "test line" }))));
    const r = spawnSync("node", ["bin/cli.mjs", "pack", f], { encoding: "utf8" });
    assert.equal(r.status, 0);
    assert.match(r.stderr, /everyinfra\.com\/app\?ref=d2-opus1m-a/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
