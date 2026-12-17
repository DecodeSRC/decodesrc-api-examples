🌐 [English](../README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · **Türkçe** · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md) · [فارسی](README.fa.md)

# DecodeSRC.com — Resmi REST API v1 Örnekleri

**[DecodeSRC.com](https://decodesrc.com/?lang=tr)** için resmi API istemci örnekleri — otomatik çevrimiçi PHP kod çözücü ve PHP 8 göç hizmeti.

- **Web Sitesi:** https://decodesrc.com/?lang=tr
- **API Belgeleri:** https://decodesrc.com/api?lang=tr
- **OpenAPI 3.0 Şeması:** https://decodesrc.com/openapi.json
- **Desteklenen Çözücüler (25+):** https://decodesrc.com/p/supported-php-decoders?lang=tr
- **Ücretsiz Dedektör:** https://decodesrc.com/tools/ioncube-version-detector?lang=tr
- **Ücretsiz Bash Deobfuscator:** https://decodesrc.com/tools/bash-deobfuscator?lang=tr

## Desteklenen Formatlar

- **Bytecode Kodlayıcılar:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler, Nu-Coder, phpSHIELD, Plesk.
- **Eklentiler ve Eski Formatlar:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender`, `phpBolt`.
- **Obfuscator'lar:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt! ve çok katmanlı `eval/base64/gzip`.
- **PHP 8 Göçü:** 10 CMS ön ayarı ile PHP `8.3` / `8.4` / `8.5` (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Kimlik Doğrulama

[DecodeSRC.com panelinizden](https://decodesrc.com/me?tab=key#apikeys) bir API anahtarı (`src_...`) oluşturun ve `Authorization` başlığında gönderin:

```http
Authorization: Bearer src_your_api_key_here
```

## API Uç Noktaları

| Metot | Uç Nokta | Açıklama | Maliyet |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Bakiye ve aktif pası kontrol et (`pass_files_left`) | Ücretsiz |
| `POST` | `/api/v1/detect` | Kodlayıcı ve PHP sürümünü tespit et (kaydedilmez) | Ücretsiz |
| `POST` | `/api/v1/upload` | `.php` (≤20 MB) veya `ZIP/TAR/RAR` (≤100 MB, 5.000 dosyaya kadar) yükle | Ücretsiz önizleme |
| `POST` | `/api/v1/files/{id}/decode` | Dosyayı çöz (`Idempotency-Key` destekler) | 1 jeton (hatada otomatik iade) |
| `GET` | `/api/v1/files/{id}?source=1` | Meta veriler, önizleme ve JSON kaynak kod | Ücretsiz |
| `GET` | `/api/v1/files/{id}/download` | Çözülen `.php` dosyasını indir (`text/plain`) | Ücretsiz |
| `POST` | `/api/v1/files/{id}/php8pre` | Ücretsiz PHP 8 ön kontrolü (`?target=8.4&cms=whmcs`) | Ücretsiz |
| `POST` | `/api/v1/files/{id}/php8` | PHP 8 uyarlamasını çalıştır (`?target=8.4&cms=whmcs`) | 1 jeton (düzenleme gerekmezse iade) |
| `GET` | `/api/v1/files/{id}/php8dl` | Göç sonucunu indir (`?what=code|diff|report`) | Ücretsiz |

## Hızlı Başlangıç Örnekleri

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
