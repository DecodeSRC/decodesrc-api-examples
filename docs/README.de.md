🌐 [English](../README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md) · [فارسی](README.fa.md)

# DecodeSRC.com — Offizielle REST API v1 Beispiele

Offizielle API-Client-Beispiele für **[DecodeSRC.com](https://decodesrc.com/?lang=de)** — automatischer Online-PHP-Decoder & PHP-8-Migrationsdienst.

- **Website:** https://decodesrc.com/?lang=de
- **API-Dokumentation:** https://decodesrc.com/api?lang=de
- **OpenAPI 3.0 Spec:** https://decodesrc.com/openapi.json
- **Unterstützte Decoder (25+):** https://decodesrc.com/p/supported-php-decoders?lang=de
- **Kostenloser Detektor:** https://decodesrc.com/tools/ioncube-version-detector?lang=de
- **Kostenloser Bash-Deobfuskator:** https://decodesrc.com/tools/bash-deobfuscator?lang=de

## Unterstützte Formate

- **Bytecode-Encoder:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler, Nu-Coder, phpSHIELD, Plesk.
- **Erweiterungen & Legacy:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender (PDW-ENCODER)`, `phpBolt`.
- **Obfuskatoren:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt!, `eval/base64/gzip` u. v. m.
- **PHP-8-Migration:** PHP `8.3` / `8.4` / `8.5` mit 10 CMS-Presets (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Authentifizierung

Erstellen Sie einen API-Schlüssel (`src_...`) im [Dashboard](https://decodesrc.com/me?tab=key#apikeys) und senden Sie ihn im `Authorization`-Header:

```http
Authorization: Bearer src_your_api_key_here
```

## Endpunkte

| Methode | Endpunkt | Beschreibung | Kosten |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Guthaben & aktiven Pass abrufen (`pass_files_left`) | Kostenlos |
| `POST` | `/api/v1/detect` | Encoder & PHP-Version erkennen (keine Speicherung) | Kostenlos |
| `POST` | `/api/v1/upload` | `.php` (≤20 MB) oder `ZIP/TAR/RAR` (≤100 MB, bis 5.000 Dateien) hochladen | Kostenlose Vorschau |
| `POST` | `/api/v1/files/{id}/decode` | Datei dekodieren (`Idempotency-Key` unterstützt) | 1 Token (Rückerstattung bei Fehler) |
| `GET` | `/api/v1/files/{id}?source=1` | Metadaten, Vorschau & Quellcode als JSON | Kostenlos |
| `GET` | `/api/v1/files/{id}/download` | Dekodiertes `.php` herunterladen (`text/plain`) | Kostenlos |
| `POST` | `/api/v1/files/{id}/php8pre` | Kostenlose PHP-8-Vorprüfung (`?target=8.4&cms=whmcs`) | Kostenlos |
| `POST` | `/api/v1/files/{id}/php8` | PHP-8-Anpassung starten (`?target=8.4&cms=whmcs`) | 1 Token (Erstattung ohne Änderungen) |
| `GET` | `/api/v1/files/{id}/php8dl` | Migrationsergebnis laden (`?what=code|diff|report`) | Kostenlos |

## Schnellstart-Beispiele

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
