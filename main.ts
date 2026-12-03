// News-image entry v2 (Node 22, standard library only). The front page
// itself is drawn by build_frontpage.py (Python + Pillow) and checked in
// as entry.png; this file copies it to /output/entry.png byte-for-byte so
// both graded runs write identical bytes. It first checks the PNG magic,
// the 1 MiB size cap and the 1024x1024 dimension cap, and refuses to copy
// anything that fails a check. Outside the grader's container,
// MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const DST = join(OUT_DIR, "entry.png");

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576; // 1 MiB cap from the bounty rules
const MAX_DIM = 1024; // 1024x1024 cap from the bounty rules

function fail(message) {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

if (!existsSync(SRC)) {
  fail("entry.png is missing from the repository root");
}

const bytes = readFileSync(SRC);
if (bytes.length < 24 || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  fail("entry.png is not a PNG (bad magic bytes)");
}
if (bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length.toLocaleString("en-US")} bytes, over the 1 MiB cap`);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== MAX_DIM || height !== MAX_DIM) {
  // The entry is built as a square 1024x1024 front page; anything else
  // means the checked-in image is stale or was built wrong.
  fail(`entry.png is ${width}x${height}, expected exactly 1024x1024`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DST);
const written = statSync(DST).size;
if (written !== bytes.length) {
  fail(`copied ${written} bytes but entry.png is ${bytes.length} bytes`);
}
console.log(
  `main.ts: copied entry.png (${bytes.length.toLocaleString("en-US")} bytes, ${width}x${height}) to ${DST}`,
);
