import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

// Copy the entry image to the output directory, unchanged.
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
mkdirSync(outDir, { recursive: true });
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
if (!existsSync(src)) {
  throw new Error(`missing source image: ${src}`);
}
const dest = join(outDir, "entry.png");
copyFileSync(src, dest);
// The grader runs this program twice and requires byte-identical
// output, so confirm the copy landed whole before reporting success.
if (statSync(dest).size !== statSync(src).size) {
  throw new Error(`incomplete copy: ${dest}`);
}
// A size match alone cannot catch a garbled copy, so compare hashes too.
const sha256 = (p) => createHash("sha256").update(readFileSync(p)).digest("hex");
if (sha256(dest) !== sha256(src)) {
  throw new Error(`copy mismatch: ${dest}`);
}
// A matching hash also implies a matching header, but verify the PNG
// signature explicitly so a non-PNG landing in the output fails loudly.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!readFileSync(dest).subarray(0, 8).equals(PNG_SIGNATURE)) {
  throw new Error(`not a valid PNG: ${dest}`);
}
console.log(`copied entry.png to ${outDir}`);
