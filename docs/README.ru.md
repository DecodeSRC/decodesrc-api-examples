🌐 [English](../README.md) · **Русский** · [中文](README.zh.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md) · [فارسی](README.fa.md)

# DecodeSRC.com — Официальные примеры REST API v1

Официальные примеры клиентов для **[DecodeSRC.com](https://decodesrc.com/?lang=ru)** — автоматического онлайн-декодера PHP и адаптации кода под PHP 8.

- **Сайт:** https://decodesrc.com/?lang=ru
- **Документация API:** https://decodesrc.com/api?lang=ru
- **Спецификация OpenAPI 3.0:** https://decodesrc.com/openapi.json
- **Поддерживаемые декодеры (25+):** https://decodesrc.com/p/supported-php-decoders?lang=ru
- **Бесплатный детектор:** https://decodesrc.com/tools/ioncube-version-detector?lang=ru
- **Бесплатный Bash-деобфускатор:** https://decodesrc.com/tools/bash-deobfuscator?lang=ru

## Поддерживаемые форматы

- **Байткод-энкодеры:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Zend Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler v2/v3 (`PHP 7.4, 8.1, 8.2`), Nu-Coder, phpSHIELD, Plesk sw-loader.
- **Серверные модули и легаси:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender (PDW-ENCODER)`, `phpBolt`.
- **Обфускаторы:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt!, многослойные `eval/base64/gzip` и 20+ обфускаторов.
- **Адаптация под PHP 8:** автоматическая миграция на PHP `8.3` / `8.4` / `8.5` с 10 пресетами CMS (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Авторизация

Создайте отзываемый API-ключ (`src_...`) в [личном кабинете](https://decodesrc.com/me?tab=key#apikeys) и передавайте его в заголовке `Authorization`:

```http
Authorization: Bearer src_your_api_key_here
```

## Эндпоинты API

| Метод | Эндпоинт | Описание | Стоимость |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Баланс токенов и активный пасс (`pass_files_left`) | Бесплатно |
| `POST` | `/api/v1/detect` | Определить кодировщик и версию PHP (файл не сохраняется) | Бесплатно |
| `POST` | `/api/v1/upload` | Загрузить `.php` (≤20 МБ) или архив `ZIP/TAR/RAR` (≤100 МБ, до 5000 файлов) | Бесплатное превью |
| `POST` | `/api/v1/files/{id}/decode` | Декодировать файл (поддерживает `Idempotency-Key`) | 1 токен (автовозврат при ошибке) |
| `GET` | `/api/v1/files/{id}?source=1` | Метаданные, превью и исходный код в JSON | Бесплатно |
| `GET` | `/api/v1/files/{id}/download` | Скачать декодированный `.php` (`text/plain`) | Бесплатно |
| `POST` | `/api/v1/files/{id}/php8pre` | Бесплатная предпроверка PHP 8 (`?target=8.4&cms=whmcs`) | Бесплатно |
| `POST` | `/api/v1/files/{id}/php8` | Адаптация под PHP 8 (`?target=8.4&cms=whmcs&mysql8=1`) | 1 токен (возврат, если правки не нужны) |
| `GET` | `/api/v1/files/{id}/php8dl` | Скачать результат миграции (`?what=code|diff|report`) | Бесплатно |

## Примеры кода (быстрый старт)

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
