// Doppio poster entry for make.fun competition
// u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401
//
// The entry is the X post itself. This program's only job is to hand the
// house the post's address: it copies POST.json from the repository root
// to /output/POST.json, where the gate reads it. The house then reads the
// post's public counts through FxTwitter; nothing written here is scored.
//
// Run locally to check it:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const botDir = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outputDir, { recursive: true });

const source = join(botDir, "POST.json");
const target = join(outputDir, "POST.json");

try {
  copyFileSync(source, target);
  console.log(`Copied ${source} -> ${target}`);
} catch (error) {
  console.error(`Could not copy POST.json from ${botDir}: ${(error as Error).message}`);
  process.exit(1);
}
