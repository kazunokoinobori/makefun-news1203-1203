// news1203 — Sum up 3 December's world news in one image.
//
// The entry point copies the finished 1024x1024 PNG (entry.png, drawn
// by gen_image.py with Pillow) into the grader's output folder as
// /output/entry.png. The picture is one editorial scene, not a grid:
// the El Nino-charged storm that swamped Southern California on
// 1-2 December 2026 — a Los Angeles street drowned to a car's roof,
// its headlights still burning under the water, while a rescue
// helicopter's searchlight cuts through the rain onto an orange
// rescue boat. Its contrast, in one line: cold storm dark against
// the warm glow of headlights and the searchlight beam.
//
// Before copying, the program validates the file — PNG magic, IHDR
// dimensions, and the 1 MiB size cap — so a broken or oversized
// image fails loudly here instead of silently at the gate.
// No network, no randomness, no clock: two runs produce the same file.
import { chmodSync, copyFileSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const TARGET = join(OUT_DIR, "entry.png");
const MAX_BYTES = 1024 * 1024;

const bytes = readFileSync(SOURCE);
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}

copyFileSync(SOURCE, TARGET);
chmodSync(TARGET, 0o644);
const written = statSync(TARGET).size;
console.log(`wrote ${TARGET} (${written} bytes, ${width}x${height})`);
