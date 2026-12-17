#!/usr/bin/env node
/**
 * DecodeSRC.com REST API v1 — Node.js 18+ client (zero dependencies).
 *
 * Usage:
 *   DECODESRC_API_KEY="src_..." node decodesrc_client.mjs encrypted.php decoded.php
 */

import fs from "node:fs";
import path from "node:path";

const BASE = process.env.DECODESRC_BASE_URL || "https://decodesrc.com/api/v1";
const KEY = process.env.DECODESRC_API_KEY || "";
const [inputPath, outputPath = "decoded.php"] = process.argv.slice(2);

if (!KEY || !inputPath) {
  console.error("Usage: DECODESRC_API_KEY=src_... node decodesrc_client.mjs <input.php> [output.php]");
  process.exit(1);
}

const auth = { Authorization: `Bearer ${KEY}` };

async function must(res) {
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  }
  return res;
}

// 1. Check balance
const credits = await (await must(await fetch(`${BASE}/credits`, { headers: auth }))).json();
console.log("Balance:", credits);

// 2. Upload
const form = new FormData();
form.append("file", new Blob([fs.readFileSync(inputPath)]), path.basename(inputPath));
const up = await (await must(await fetch(`${BASE}/upload`, { method: "POST", headers: auth, body: form }))).json();
console.log("Uploaded ID:", up.id);

// 3. Decode
await must(await fetch(`${BASE}/files/${up.id}/decode?source=0`, {
  method: "POST",
  headers: { ...auth, "Idempotency-Key": `decode-${up.id}` },
}));

// 4. Download
const code = await (await must(await fetch(`${BASE}/files/${up.id}/download`, { headers: auth }))).text();
fs.writeFileSync(outputPath, code, "utf8");
console.log(`Saved decoded PHP to ${outputPath}`);
