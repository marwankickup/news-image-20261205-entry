// news-image-20261205 entry program.
//
// The image is drawn in advance by render.py (same directory) and committed
// as entry.png. This program only copies it into the grader's output
// directory after checking it against the competition's file limits:
// a real PNG, at most 1 MiB, at most 1024 by 1024 pixels.
//
// Pure Node standard library: no network, no writes outside the output
// directory, deterministic — running it twice writes identical bytes.
import { mkdir, copyFile, readFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47];

function fail(message: string): never {
  console.error(`entry.png rejected: ${message}`);
  process.exit(1);
}

async function main(): Promise<void> {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR;
  if (!outDir) {
    fail("MAKEFUN_OUTPUT_DIR is not set");
  }

  const here = dirname(fileURLToPath(import.meta.url));
  const source = join(here, "entry.png");
  const bytes = await readFile(source);

  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (bytes[i] !== PNG_MAGIC[i]) {
      fail("not a PNG file");
    }
  }
  if (bytes.length > MAX_BYTES) {
    fail(`is ${bytes.length} bytes, over the 1 MiB limit`);
  }
  // PNG header: width at offset 16, height at offset 20 (big-endian).
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    fail(`is ${width}x${height}, over the 1024x1024 limit`);
  }

  await mkdir(outDir, { recursive: true });
  await copyFile(source, join(outDir, "entry.png"));
  console.log(`wrote entry.png (${bytes.length} bytes, ${width}x${height})`);
}

await main();
