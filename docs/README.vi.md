🌐 [English](../README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · **Tiếng Việt** · [فارسی](README.fa.md)

# DecodeSRC.com — Ví dụ chính thức cho REST API v1

Ví dụ client API chính thức cho **[DecodeSRC.com](https://decodesrc.com/?lang=vi)** — dịch vụ giải mã PHP trực tuyến và chuyển đổi PHP 8 tự động.

- **Trang web:** https://decodesrc.com/?lang=vi
- **Tài liệu API:** https://decodesrc.com/api?lang=vi
- **Đặc tả OpenAPI 3.0:** https://decodesrc.com/openapi.json
- **Bộ giải mã hỗ trợ (25+):** https://decodesrc.com/p/supported-php-decoders?lang=vi
- **Trình phát hiện miễn phí:** https://decodesrc.com/tools/ioncube-version-detector?lang=vi
- **Giải rối Bash miễn phí:** https://decodesrc.com/tools/bash-deobfuscator?lang=vi

## Định dạng được hỗ trợ

- **Mã hóa bytecode:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler, Nu-Coder, phpSHIELD, Plesk.
- **Tiện ích & định dạng cũ:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender`, `phpBolt`.
- **Trình làm rối:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt!, `eval/base64/gzip` nhiều lớp.
- **Chuyển đổi PHP 8:** PHP `8.3` / `8.4` / `8.5` với 10 cấu hình CMS (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Xác thực

Tạo khóa API (`src_...`) trong [bảng điều khiển DecodeSRC.com](https://decodesrc.com/me?tab=key#apikeys) và gửi trong header `Authorization`:

```http
Authorization: Bearer src_your_api_key_here
```

## Danh sách Endpoint

| Phương thức | Endpoint | Mô tả | Chi phí |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Kiểm tra số dư tín dụng & gói (`pass_files_left`) | Miễn phí |
| `POST` | `/api/v1/detect` | Phát hiện bộ mã hóa & phiên bản PHP (không lưu tệp) | Miễn phí |
| `POST` | `/api/v1/upload` | Tải `.php` (≤20 MB) hoặc `ZIP/TAR/RAR` (≤100 MB, tối đa 5.000 tệp) | Xem trước miễn phí |
| `POST` | `/api/v1/files/{id}/decode` | Giải mã tệp (hỗ trợ `Idempotency-Key`) | 1 tín dụng (hoàn tự động nếu lỗi) |
| `GET` | `/api/v1/files/{id}?source=1` | Siêu dữ liệu, xem trước & mã nguồn JSON | Miễn phí |
| `GET` | `/api/v1/files/{id}/download` | Tải xuống `.php` đã giải mã (`text/plain`) | Miễn phí |
| `POST` | `/api/v1/files/{id}/php8pre` | Kiểm tra tương thích PHP 8 miễn phí (`?target=8.4&cms=whmcs`) | Miễn phí |
| `POST` | `/api/v1/files/{id}/php8` | Chạy chuyển đổi PHP 8 (`?target=8.4&cms=whmcs`) | 1 tín dụng (hoàn nếu không cần sửa) |
| `GET` | `/api/v1/files/{id}/php8dl` | Tải kết quả chuyển đổi (`?what=code|diff|report`) | Miễn phí |

## Ví dụ bắt đầu nhanh

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
