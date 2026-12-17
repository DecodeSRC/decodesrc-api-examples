🌐 [English](../README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md) · [فارسی](README.fa.md)

# DecodeSRC.com — Ejemplos oficiales de la API REST v1

Ejemplos oficiales de clientes API para **[DecodeSRC.com](https://decodesrc.com/?lang=es)** — decodificador PHP online y migración automática a PHP 8.

- **Sitio web:** https://decodesrc.com/?lang=es
- **Documentación API:** https://decodesrc.com/api?lang=es
- **Especificación OpenAPI 3.0:** https://decodesrc.com/openapi.json
- **Decodificadores compatibles (25+):** https://decodesrc.com/p/supported-php-decoders?lang=es
- **Detector gratuito:** https://decodesrc.com/tools/ioncube-version-detector?lang=es
- **Desofuscador Bash gratuito:** https://decodesrc.com/tools/bash-deobfuscator?lang=es

## Formatos compatibles

- **Codificadores bytecode:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler, Nu-Coder, phpSHIELD, Plesk.
- **Extensiones y clásicos:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender`, `phpBolt`.
- **Ofuscadores:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt! y capas `eval/base64/gzip`.
- **Migración a PHP 8:** PHP `8.3` / `8.4` / `8.5` con 10 presets CMS (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Autenticación

Genera una clave API (`src_...`) en tu [panel de DecodeSRC.com](https://decodesrc.com/me?tab=key#apikeys) y envíala en el encabezado `Authorization`:

```http
Authorization: Bearer src_your_api_key_here
```

## Endpoints

| Método | Endpoint | Descripción | Costo |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Consultar saldo y pase activo (`pass_files_left`) | Gratis |
| `POST` | `/api/v1/detect` | Detectar codificador y versión PHP (no guarda el archivo) | Gratis |
| `POST` | `/api/v1/upload` | Subir `.php` (≤20 MB) o `ZIP/TAR/RAR` (≤100 MB, hasta 5.000 archivos) | Vista previa gratis |
| `POST` | `/api/v1/files/{id}/decode` | Decodificar archivo (soporta `Idempotency-Key`) | 1 token (devuelto si falla) |
| `GET` | `/api/v1/files/{id}?source=1` | Metadatos, vista previa y código JSON | Gratis |
| `GET` | `/api/v1/files/{id}/download` | Descargar `.php` decodificado (`text/plain`) | Gratis |
| `POST` | `/api/v1/files/{id}/php8pre` | Pre-chequeo gratuito PHP 8 (`?target=8.4&cms=whmcs`) | Gratis |
| `POST` | `/api/v1/files/{id}/php8` | Ejecutar migración PHP 8 (`?target=8.4&cms=whmcs`) | 1 token (reembolso si no requiere cambios) |
| `GET` | `/api/v1/files/{id}/php8dl` | Descargar resultado (`?what=code|diff|report`) | Gratis |

## Ejemplos de inicio rápido

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
