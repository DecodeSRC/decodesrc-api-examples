🌐 [English](../README.md) · [Русский](README.ru.md) · **中文** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md) · [فارسی](README.fa.md)

# DecodeSRC.com — 官方 REST API v1 示例

**[DecodeSRC.com](https://decodesrc.com/?lang=zh)** 官方 API 客户端示例 — 自动化在线 PHP 解码与 PHP 8 迁移服务。

- **官网:** https://decodesrc.com/?lang=zh
- **API 文档:** https://decodesrc.com/api?lang=zh
- **OpenAPI 3.0 规范:** https://decodesrc.com/openapi.json
- **支持的解码器 (25+):** https://decodesrc.com/p/supported-php-decoders?lang=zh
- **免费编码器检测:** https://decodesrc.com/tools/ioncube-version-detector?lang=zh
- **免费 Bash 反混淆工具:** https://decodesrc.com/tools/bash-deobfuscator?lang=zh

## 支持的格式

- **字节码编码器：** ionCube 10–15 (`PHP 5.3–8.5`)、SourceGuardian 8–17 (`PHP 5.5–8.5`)、Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`)、Swoole Compiler v2/v3 (`PHP 7.4, 8.1, 8.2`)、Nu-Coder、phpSHIELD、Plesk。
- **扩展与经典格式：** `php-beast`、`php_screw` / `ScrewIm`、`TonyEnc`、`Turck MMCache` / `eAccelerator`、`TrueBug`、`PHP Defender (PDW-ENCODER)`、`phpBolt`。
- **混淆器：** YAK Pro、EnPHP、PhpJiaMi、Mofang 魔方加密、FOPO、PHP LockIt! 及多层 `eval/base64/gzip`。
- **PHP 8 迁移：** 自动升级至 PHP `8.3` / `8.4` / `8.5`，支持 10 种 CMS 预设（`whmcs`、`opencart`、`wordpress`、`bitrix`、`prestashop`、`joomla`、`magento`、`drupal`、`laravel`、`codeigniter`）。

## 身份认证

在 [DecodeSRC.com 控制台](https://decodesrc.com/me?tab=key#apikeys) 生成可撤销的 API 密钥（`src_...`），并在请求头 `Authorization` 中传递：

```http
Authorization: Bearer src_your_api_key_here
```

## API 接口一览

| 方法 | 路径 | 说明 | 费用 |
|---|---|---|---|
| `GET` | `/api/v1/credits` | 查询点数余额与套餐 (`pass_files_left`) | 免费 |
| `POST` | `/api/v1/detect` | 识别编码器与 PHP 版本（不保存文件） | 免费 |
| `POST` | `/api/v1/upload` | 上传 `.php`（≤20 MB）或 `ZIP/TAR/RAR`（≤100 MB，最多 5000 文件） | 免费预览 |
| `POST` | `/api/v1/files/{id}/decode` | 解码文件（支持 `Idempotency-Key` 防重） | 1 点数（失败自动退回） |
| `GET` | `/api/v1/files/{id}?source=1` | 获取元数据、预览与 JSON 格式源码 | 免费 |
| `GET` | `/api/v1/files/{id}/download` | 下载解码后的 `.php` (`text/plain`) | 免费 |
| `POST` | `/api/v1/files/{id}/php8pre` | 免费 PHP 8 兼容性预检 (`?target=8.4&cms=whmcs`) | 免费 |
| `POST` | `/api/v1/files/{id}/php8` | 运行自动 PHP 8 适配 (`?target=8.4&cms=whmcs&mysql8=1`) | 1 点数（无需修改则自动退回） |
| `GET` | `/api/v1/files/{id}/php8dl` | 下载迁移结果 (`?what=code|diff|report`) | 免费 |

## 快速开始示例

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
