#!/usr/bin/env python3
"""DecodeSRC.com REST API v1 — Python 3 client example.

Usage:
    export DECODESRC_API_KEY="src_..."
    python3 decodesrc_client.py encrypted.php decoded.php [--php8 8.4 --cms whmcs]
"""

import argparse
import os
import sys
import requests

BASE_URL = os.getenv("DECODESRC_BASE_URL", "https://decodesrc.com/api/v1")


def check(resp: requests.Response) -> requests.Response:
    if not resp.ok:
        try:
            err = resp.json().get("error", resp.text)
        except ValueError:
            err = resp.text
        raise RuntimeError(f"HTTP {resp.status_code}: {err}")
    return resp


def main() -> None:
    p = argparse.ArgumentParser(description="Decode a PHP file via DecodeSRC.com API v1")
    p.add_argument("input", help="Path to encoded .php or .zip archive")
    p.add_argument("output", help="Path to save decoded .php")
    p.add_argument("--php8", default="", help="Optional target PHP 8 version (8.3, 8.4, 8.5)")
    p.add_argument("--cms", default="", help="Optional CMS preset (whmcs, opencart, wordpress, bitrix, prestashop, joomla, magento, drupal, laravel, codeigniter)")
    args = p.parse_args()

    api_key = os.getenv("DECODESRC_API_KEY")
    if not api_key:
        sys.exit("Error: set DECODESRC_API_KEY=src_...")

    headers = {"Authorization": f"Bearer {api_key}"}

    # 1. Check credits & pass
    bal = check(requests.get(f"{BASE_URL}/credits", headers=headers, timeout=15)).json()
    print("Balance:", bal)

    # 2. Free detect
    with open(args.input, "rb") as f:
        det = check(requests.post(f"{BASE_URL}/detect", headers=headers, files={"file": f}, timeout=30)).json()
    print("Detected:", det.get("encoder"), det.get("php_target"))

    # 3. Upload
    with open(args.input, "rb") as f:
        up = check(requests.post(f"{BASE_URL}/upload", headers=headers, files={"file": f}, timeout=60)).json()
    file_id = up["id"]
    print("Uploaded ID:", file_id)

    # 4. Decode (idempotent)
    dec_headers = {**headers, "Idempotency-Key": f"decode-{file_id}"}
    check(requests.post(f"{BASE_URL}/files/{file_id}/decode?source=0", headers=dec_headers, timeout=120))

    # 5. Download decoded PHP
    src = check(requests.get(f"{BASE_URL}/files/{file_id}/download", headers=headers, timeout=30)).text
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(src)
    print(f"Decoded PHP saved to {args.output}")

    # 6. Optional PHP 8 migration
    if args.php8:
        params = {"target": args.php8}
        if args.cms:
            params["cms"] = args.cms
        pre = check(requests.post(f"{BASE_URL}/files/{file_id}/php8pre", headers=headers, params=params, timeout=60)).json()
        print("PHP 8 pre-check:", pre)
        check(requests.post(f"{BASE_URL}/files/{file_id}/php8", headers=headers, params=params, timeout=180))
        migrated = check(requests.get(f"{BASE_URL}/files/{file_id}/php8dl", headers=headers, params={"what": "code"}, timeout=30)).text
        out8 = args.output.replace(".php", f".php{args.php8}.php")
        with open(out8, "w", encoding="utf-8") as f:
            f.write(migrated)
        print(f"PHP {args.php8} migrated code saved to {out8}")


if __name__ == "__main__":
    main()
