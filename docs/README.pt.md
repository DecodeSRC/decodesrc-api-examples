🌐 [English](../README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md) · [فارسی](README.fa.md)

# DecodeSRC.com — Exemplos oficiais da API REST v1

Exemplos oficiais de clientes API para o **[DecodeSRC.com](https://decodesrc.com/?lang=pt)** — decodificador PHP online e migração automática para PHP 8.

- **Site:** https://decodesrc.com/?lang=pt
- **Documentação da API:** https://decodesrc.com/api?lang=pt
- **Especificação OpenAPI 3.0:** https://decodesrc.com/openapi.json
- **Decodificadores suportados (25+):** https://decodesrc.com/p/supported-php-decoders?lang=pt
- **Detector gratuito:** https://decodesrc.com/tools/ioncube-version-detector?lang=pt
- **Desofuscador Bash gratuito:** https://decodesrc.com/tools/bash-deobfuscator?lang=pt

## Formatos suportados

- **Codificadores bytecode:** ionCube 10–15 (`PHP 5.3–8.5`), SourceGuardian 8–17 (`PHP 5.5–8.5`), Zend Guard / Encoder 3–7 (`PHP 4.4, 5.3–5.6`), Swoole Compiler, Nu-Coder, phpSHIELD, Plesk.
- **Extensões e legados:** `php-beast`, `php_screw` / `ScrewIm`, `TonyEnc`, `Turck MMCache` / `eAccelerator`, `TrueBug`, `PHP Defender`, `phpBolt`.
- **Ofuscadores:** YAK Pro, EnPHP, PhpJiaMi, Mofang, FOPO, PHP LockIt! e camadas `eval/base64/gzip`.
- **Migração PHP 8:** PHP `8.3` / `8.4` / `8.5` com 10 presets CMS (`whmcs`, `opencart`, `wordpress`, `bitrix`, `prestashop`, `joomla`, `magento`, `drupal`, `laravel`, `codeigniter`).

## Autenticação

Gere uma chave API (`src_...`) no [painel do DecodeSRC.com](https://decodesrc.com/me?tab=key#apikeys) e envie no cabeçalho `Authorization`:

```http
Authorization: Bearer src_your_api_key_here
```

## Endpoints

| Método | Endpoint | Descrição | Custo |
|---|---|---|---|
| `GET` | `/api/v1/credits` | Consultar saldo e passe ativo (`pass_files_left`) | Grátis |
| `POST` | `/api/v1/detect` | Detectar codificador e versão PHP (não salva o arquivo) | Grátis |
| `POST` | `/api/v1/upload` | Enviar `.php` (≤20 MB) ou `ZIP/TAR/RAR` (≤100 MB, até 5.000 arquivos) | Prévia grátis |
| `POST` | `/api/v1/files/{id}/decode` | Decodificar arquivo (suporta `Idempotency-Key`) | 1 token (devolvido em erro) |
| `GET` | `/api/v1/files/{id}?source=1` | Metadados, prévia e código em JSON | Grátis |
| `GET` | `/api/v1/files/{id}/download` | Baixar `.php` decodificado (`text/plain`) | Grátis |
| `POST` | `/api/v1/files/{id}/php8pre` | Pré-verificação PHP 8 gratuita (`?target=8.4&cms=whmcs`) | Grátis |
| `POST` | `/api/v1/files/{id}/php8` | Executar migração PHP 8 (`?target=8.4&cms=whmcs`) | 1 token (devolvido se sem ajustes) |
| `GET` | `/api/v1/files/{id}/php8dl` | Baixar resultado (`?what=code|diff|report`) | Grátis |

## Exemplos rápidos

- **cURL / Bash:** [`curl/examples.sh`](../curl/examples.sh)
- **Python 3 (`requests`):** [`python/decodesrc_client.py`](../python/decodesrc_client.py)
- **PHP 8+ (`ext-curl`):** [`php/decodesrc_client.php`](../php/decodesrc_client.php)
- **Node.js 18+ (native `fetch`, zero deps):** [`node/decodesrc_client.mjs`](../node/decodesrc_client.mjs)

```bash
export DECODESRC_API_KEY="src_your_api_key_here"
python3 ../python/decodesrc_client.py encrypted.php decoded.php
```
