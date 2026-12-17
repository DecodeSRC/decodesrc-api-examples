🌐 [English](../README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [Türkçe](README.tr.md) · **Bahasa Indonesia** · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md) · [فارسی](README.fa.md)

# DecodeSRC.com — Contoh Resmi REST API v1

Contoh klien API resmi untuk **[DecodeSRC.com](https://decodesrc.com/?lang=id)** — layanan dekoder PHP online otomatis dan migrasi PHP 8.

- **Situs Web:** https://decodesrc.com/?lang=id
- **Dokumentasi API:** https://decodesrc.com/api?lang=id
- **Spesifikasi OpenAPI 3.0:** https://decodesrc.com/openapi.json
- **Dekoder Didukung (25+):** https://decodesrc.com/p/supported-php-decoders?lang=id
- **Detektor Gratis:** https://decodesrc.com/tools/ioncube-version-detector?lang=id
- **Deobfuscator Bash Gratis:** https://decodesrc.com/tools/bash-deobfuscator?lang=id

## Format yang Didukung

- **Encoder Bytecode:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler, Nu-Coder, phpSHIELD, Plesk.
- **Ekstensi & Format Lama:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender`, `phpBolt`.
- **Obfuscator:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt!, dan `eval/base64/gzip` berlapis.
- **Migrasi PHP 8:** PHP `8.3` / `8.4` / `8.5` dengan 10 preset CMS (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Autentikasi

Buat kunci API (`src_...`) di [dasbor DecodeSRC.com](https://decodesrc.com/me?tab=key#apikeys) dan kirim di header `Authorization`:

```http
Authorization: Bearer src_your_api_key_here
```

## Daftar Endpoint

| Metode | Endpoint | Deskripsi | Biaya |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Cek saldo token & pass aktif (`pass_files_left`) | Gratis |
| `POST` | `/api/v1/detect` | Deteksi encoder & versi PHP (file tidak disimpan) | Gratis |
| `POST` | `/api/v1/upload` | Unggah `.php` (≤20 MB) atau `ZIP/TAR/RAR` (≤100 MB, maks 5.000 file) | Pratinjau gratis |
| `POST` | `/api/v1/files/{id}/decode` | Dekode file (mendukung `Idempotency-Key`) | 1 token (kembali otomatis jika gagal) |
| `GET` | `/api/v1/files/{id}?source=1` | Metadata, pratinjau & kode sumber JSON | Gratis |
| `GET` | `/api/v1/files/{id}/download` | Unduh `.php` hasil dekode (`text/plain`) | Gratis |
| `POST` | `/api/v1/files/{id}/php8pre` | Pra-cek kompatibilitas PHP 8 gratis (`?target=8.4&cms=whmcs`) | Gratis |
| `POST` | `/api/v1/files/{id}/php8` | Jalankan adaptasi PHP 8 (`?target=8.4&cms=whmcs`) | 1 token (dikembalikan jika tanpa perubahan) |
| `GET` | `/api/v1/files/{id}/php8dl` | Unduh hasil migrasi (`?what=code|diff|report`) | Gratis |

## Contoh Cepat

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
