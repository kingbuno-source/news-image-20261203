// News-image entry (Node 22, standard library only): the program's job is
// to write the front page this repository holds to /output/entry.png.
// The picture itself is drawn by build_frontpage.py (Python + Pillow) and
// checked in as entry.png; this file copies it byte-for-byte so both
// graded runs write identical bytes. Outside the grader's container,
// MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const DST = join(OUT_DIR, "entry.png");

if (!existsSync(SRC)) {
  console.error("main.ts: entry.png is missing from the repository root");
  process.exit(1);
}

const bytes = readFileSync(SRC);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (bytes.length < 24 || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  console.error("main.ts: entry.png is not a PNG (bad magic bytes)");
  process.exit(1);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (bytes.length > 1048576) {
  console.error(
    `main.ts: entry.png is ${bytes.length.toLocaleString("en-US")} bytes, over the 1 MiB cap`,
  );
  process.exit(1);
}
if (width > 1024 || height > 1024) {
  console.error(`main.ts: entry.png is ${width}x${height}, over the 1024x1024 cap`);
  process.exit(1);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DST);
const written = statSync(DST).size;
console.log(
  `main.ts: copied entry.png (${bytes.length.toLocaleString("en-US")} bytes, ${width}x${height}) to ${DST} (${written.toLocaleString("en-US")} bytes)`,
);
