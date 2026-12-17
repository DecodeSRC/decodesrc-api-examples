#!/usr/bin/env bash
# DecodeSRC.com REST API v1 — cURL examples
# Usage: DECODESRC_API_KEY="src_..." ./examples.sh encrypted.php
set -euo pipefail

BASE="https://decodesrc.com/api/v1"
KEY="${DECODESRC_API_KEY:?Set DECODESRC_API_KEY=src_...}"
FILE="${1:-encrypted.php}"

echo "==> 1. Balance & active pass"
curl -sS -H "Authorization: Bearer $KEY" "$BASE/credits" && echo

echo "==> 2. Free encoder detection (file not stored)"
curl -sS -H "Authorization: Bearer $KEY" -F "file=@$FILE" "$BASE/detect" && echo

echo "==> 3. Upload file & get free preview"
UP=$(curl -sS -H "Authorization: Bearer $KEY" -F "file=@$FILE" "$BASE/upload")
echo "$UP"
ID=$(printf '%s' "$UP" | sed -n 's/.*"id":"\([^"]*\)".*/\1/p')
[ -n "$ID" ] || { echo "Upload failed"; exit 1; }

echo "==> 4. Decode file (1 credit; auto-refunded on failure)"
curl -sS -X POST -H "Authorization: Bearer $KEY" \
  -H "Idempotency-Key: decode-$ID" \
  "$BASE/files/$ID/decode?source=0" && echo

echo "==> 5. Download decoded PHP"
curl -sS -H "Authorization: Bearer $KEY" "$BASE/files/$ID/download" -o decoded.php
echo "Saved to decoded.php"

echo "==> 6. Optional: Free PHP 8.4 compatibility pre-check (CMS preset)"
curl -sS -X POST -H "Authorization: Bearer $KEY" \
  "$BASE/files/$ID/php8pre?target=8.4&cms=whmcs" && echo
