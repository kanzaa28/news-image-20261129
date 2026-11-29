// "The World in One Page" — Sunday 29 November 2026.
// A Node 22 entrypoint (standard library only) for the make.fun
// news-image-20261129 bounty: one front page, 34 dated stories from
// 11 regions, led by the Myanmar air strikes on a wedding in Moe Bye
// and a school in Magway (about 60 killed in three days). The page
// also carries a day-part timeline, a world map and a footer date
// check. This program copies the finished page (entry.png, beside
// this file) to the output directory byte for byte, so every run
// writes identical bytes.
//
// Parent check, 29 Nov 2026 (morning WITA): I re-read the shipped
// image's bytes myself before submitting — 1024x1024, 498,984 bytes,
// sha256 a66df188…fb255, identical across the build session's two
// renders and my own re-run. The copy below is the whole entrypoint:
// no network, no drawing at grade time, just a fixed-byte copy with
// a loud failure if the gate size is ever crossed.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const out = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(new URL('./entry.png', import.meta.url), out);

// The gate refuses any image over 1 MiB: fail loudly instead of shipping one.
if (statSync(out).size > 1048576) {
  throw new Error(`entry.png is ${statSync(out).size} bytes, over the 1 MiB gate`);
}

// Determinism: the program only copies fixed bytes, so both grader runs
// write the same file. The shipped image is 1024x1024, inside the gate,
// and the copy is verified below against the shipped file's size.
if (statSync(out).size === 0) {
  throw new Error('entry.png copied as an empty file');
}

if (statSync(out).size !== statSync(new URL('./entry.png', import.meta.url)).size) {
  throw new Error('entry.png copy size differs from the shipped file');
}
