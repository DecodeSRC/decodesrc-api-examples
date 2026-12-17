🌐 [English](../README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · **Bahasa Melayu** · [Tiếng Việt](README.vi.md) · [فارسی](README.fa.md)

# DecodeSRC.com — Contoh Rasmi REST API v1

Contoh klien API rasmi untuk **[DecodeSRC.com](https://decodesrc.com/?lang=ms)** — penyahkod PHP dalam talian automatik & migrasi PHP 8.

- **Laman Web:** https://decodesrc.com/?lang=ms
- **Dokumentasi API:** https://decodesrc.com/api?lang=ms
- **Spesifikasi OpenAPI 3.0:** https://decodesrc.com/openapi.json
- **Penyahkod Disokong (25+):** https://decodesrc.com/p/supported-php-decoders?lang=ms
- **Pengesan Percuma:** https://decodesrc.com/tools/ioncube-version-detector?lang=ms
- **Deobfuscator Bash Percuma:** https://decodesrc.com/tools/bash-deobfuscator?lang=ms

## Format Disokong

- **Pengekod Bytecode:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler, Nu-Coder, phpSHIELD, Plesk.
- **Sambungan & Legasi:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender`, `phpBolt`.
- **Pengabur:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt!, dan `eval/base64/gzip`.
- **Migrasi PHP 8:** PHP `8.3` / `8.4` / `8.5` dengan 10 praset CMS (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Pengesahan

Jana kunci API (`src_...`) di [papan pemuka DecodeSRC.com](https://decodesrc.com/me?tab=key#apikeys) dan hantar melalui pengepala `Authorization`:

```http
Authorization: Bearer src_your_api_key_here
```

## Ringkasan Endpoint

| Kaedah | Endpoint | Penerangan | Kos |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Semak baki token & pas aktif (`pass_files_left`) | Percuma |
| `POST` | `/api/v1/detect` | Kesan pengekod & versi PHP (fail tidak disimpan) | Percuma |
| `POST` | `/api/v1/upload` | Muat naik `.php` (≤20 MB) atau `ZIP/TAR/RAR` (≤100 MB, hingga 5,000 fail) | Pratonton percuma |
| `POST` | `/api/v1/files/{id}/decode` | Nyahkod fail (menyokong `Idempotency-Key`) | 1 token (dipulangkan jika gagal) |
| `GET` | `/api/v1/files/{id}?source=1` | Metadata, pratonton & kod sumber JSON | Percuma |
| `GET` | `/api/v1/files/{id}/download` | Muat turun `.php` dinyahkod (`text/plain`) | Percuma |
| `POST` | `/api/v1/files/{id}/php8pre` | Prasemakan PHP 8 percuma (`?target=8.4&cms=whmcs`) | Percuma |
| `POST` | `/api/v1/files/{id}/php8` | Jalankan penyesuaian PHP 8 (`?target=8.4&cms=whmcs`) | 1 token (dipulangkan jika tiada suntingan) |
| `GET` | `/api/v1/files/{id}/php8dl` | Muat turun hasil migrasi (`?what=code|diff|report`) | Percuma |

## Contoh Pantas

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
