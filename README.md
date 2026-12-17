🌐 **English** · [Русский](docs/README.ru.md) · [中文](docs/README.zh.md) · [Deutsch](docs/README.de.md) · [Español](docs/README.es.md) · [Português](docs/README.pt.md) · [Türkçe](docs/README.tr.md) · [Bahasa Indonesia](docs/README.id.md) · [Bahasa Melayu](docs/README.ms.md) · [Tiếng Việt](docs/README.vi.md) · [فارسی](docs/README.fa.md)

# DecodeSRC.com — Official REST API v1 Examples

Official API client examples for **[DecodeSRC.com](https://decodesrc.com)** — automated online PHP decoder & PHP 8 migration service.

- **Website:** https://decodesrc.com/
- **Interactive API Docs:** https://decodesrc.com/api
- **OpenAPI 3.0 Spec:** https://decodesrc.com/openapi.json
- **Supported Decoders (25+):** https://decodesrc.com/p/supported-php-decoders
- **Free Encoder Detector:** https://decodesrc.com/tools/ioncube-version-detector
- **Free Bash Deobfuscator:** https://decodesrc.com/tools/bash-deobfuscator

## Supported Formats

- **Bytecode Encoders:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Zend Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler v2/v3 (`PHP 7.4, 8.1, 8.2`), Nu-Coder, phpSHIELD, Plesk sw-loader.
- **Server Extensions & Legacy:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender (PDW-ENCODER)`, `phpBolt`.
- **Obfuscators:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt!, multi-layer `eval/base64/gzip` & 20+ named obfuscators.
- **PHP 8 Migration:** automated upgrade to PHP `8.3` / `8.4` / `8.5` with 10 CMS presets (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Authentication

Generate a revocable API key (`src_...`) in your [DecodeSRC.com dashboard](https://decodesrc.com/me?tab=key#apikeys) and pass it in the `Authorization` header:

```http
Authorization: Bearer src_your_api_key_here
```

## Endpoints Overview

| Method | Endpoint | Description | Cost |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Check token balance & active pass (`pass_files_left`) | Free |
| `POST` | `/api/v1/detect` | Identify encoder & target PHP version (file not stored) | Free |
| `POST` | `/api/v1/upload` | Upload `.php` (≤20 MB) or `ZIP/TAR/RAR` archive (≤100 MB, up to 5,000 files) | Free preview |
| `POST` | `/api/v1/files/{id}/decode` | Decode uploaded file (supports `Idempotency-Key` header) | 1 token (auto-refunded on failure) |
| `GET` | `/api/v1/files/{id}?source=1` | Get file metadata, preview & decoded source JSON | Free |
| `GET` | `/api/v1/files/{id}/download` | Download decoded `.php` (`text/plain`) | Free |
| `POST` | `/api/v1/files/{id}/php8pre` | Free PHP 8 compatibility pre-check (`?target=8.4&cms=whmcs`) | Free |
| `POST` | `/api/v1/files/{id}/php8` | Run automated PHP 8 adaptation (`?target=8.4&cms=whmcs&mysql8=1`) | 1 token (refunded if no edits needed) |
| `GET` | `/api/v1/files/{id}/php8dl` | Download migrated result (`?what=code|diff|report`) | Free |

## Quick Start Examples

- **cURL / Bash:** [`curl/examples.sh`](curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 python/decodesrc_client.py encrypted.php decoded.php
```
