🌐 [English](../README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md) · **فارسی**

# DecodeSRC.com — نمونه‌های رسمی REST API v1

نمونه‌های رسمی کلاینت API برای **[DecodeSRC.com](https://decodesrc.com/?lang=fa)** — سرویس آنلاین خودکار دیکد PHP و مهاجرت به PHP 8.

- **وب‌سایت:** https://decodesrc.com/?lang=fa
- **مستندات API:** https://decodesrc.com/api?lang=fa
- **مشخصات OpenAPI 3.0:** https://decodesrc.com/openapi.json
- **دیکدرهای پشتیبانی‌شده (+25):** https://decodesrc.com/p/supported-php-decoders?lang=fa
- **تشخیص رایگان انکدر:** https://decodesrc.com/tools/ioncube-version-detector?lang=fa
- **ابزار رایگان Bash:** https://decodesrc.com/tools/bash-deobfuscator?lang=fa

## فرمت‌های پشتیبانی‌شده

- **انکدرهای بایت‌کد:** ionCube 10–15 (`PHP 5.3–8.5`)، SourceGuardian 8–17 (`PHP 5.5–8.5`)، Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`)، Swoole Compiler، Nu-Coder، phpSHIELD، Plesk.
- **افزونه‌ها و فرمت‌های قدیمی:** `php-beast`، `php_screw` / `ScrewIm`، `TonyEnc`، `Turck MMCache` / `eAccelerator`، `TrueBug`، `PHP Defender`، `phpBolt`.
- **مبهم‌سازها:** YAK Pro، EnPHP، PhpJiaMi، Mofang، FOPO، PHP LockIt! و لایه‌های `eval/base64/gzip`.
- **مهاجرت PHP 8:** ارتقا به PHP `8.3` / `8.4` / `8.5` با ۱۰ پیش‌تنظیم CMS (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## احراز هویت

یک کلید API (`src_...`) در [پنل DecodeSRC.com](https://decodesrc.com/me?tab=key#apikeys) بسازید و در هدر `Authorization` ارسال کنید:

```http
Authorization: Bearer src_your_api_key_here
```

## اندپوینت‌های API

| متد | مسیر | توضیح | هزینه |
|---|---|---|---|
| `GET` | `/api/v1/credits` | بررسی موجودی توکن و پاس فعال (`pass_files_left`) | رایگان |
| `POST` | `/api/v1/detect` | تشخیص انکدر و نسخه PHP (فایل ذخیره نمی‌شود) | رایگان |
| `POST` | `/api/v1/upload` | بارگذاری `.php` (≤20 MB) یا آرشیو `ZIP/TAR/RAR` (≤100 MB، تا ۵۰۰۰ فایل) | پیش‌نمایش رایگان |
| `POST` | `/api/v1/files/{id}/decode` | دیکد فایل (با پشتیبانی `Idempotency-Key`) | ۱ توکن (بازگشت خودکار در خطا) |
| `GET` | `/api/v1/files/{id}?source=1` | دریافت متادیتا، پیش‌نمایش و سورس JSON | رایگان |
| `GET` | `/api/v1/files/{id}/download` | دانلود فایل `.php` دیکدشده (`text/plain`) | رایگان |
| `POST` | `/api/v1/files/{id}/php8pre` | پیش‌بررسی رایگان سازگاری PHP 8 (`?target=8.4&cms=whmcs`) | رایگان |
| `POST` | `/api/v1/files/{id}/php8` | اجرای مهاجرت خودکار PHP 8 (`?target=8.4&cms=whmcs`) | ۱ توکن (بازگشت در صورت عدم نیاز به تغییر) |
| `GET` | `/api/v1/files/{id}/php8dl` | دانلود نتیجه مهاجرت (`?what=code|diff|report`) | رایگان |

## نمونه‌های شروع سریع

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
