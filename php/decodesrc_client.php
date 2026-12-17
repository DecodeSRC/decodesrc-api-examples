<?php
declare(strict_types=1);

/**
 * DecodeSRC.com REST API v1 — PHP 8+ client example (ext-curl).
 *
 * Usage:
 *   DECODESRC_API_KEY="src_..." php decodesrc_client.php encrypted.php decoded.php
 */

$base = getenv('DECODESRC_BASE_URL') ?: 'https://decodesrc.com/api/v1';
$key  = getenv('DECODESRC_API_KEY') ?: '';
$in   = $argv[1] ?? '';
$out  = $argv[2] ?? 'decoded.php';

if ($key === '' || $in === '' || !is_file($in)) {
    fwrite(STDERR, "Usage: DECODESRC_API_KEY=src_... php decodesrc_client.php <input.php> [output.php]\n");
    exit(1);
}

function apiReq(string $method, string $url, string $key, ?array $postFields = null, array $extraHeaders = []): string {
    $ch = curl_init($url);
    $headers = array_merge(["Authorization: Bearer {$key}"], $extraHeaders);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CUSTOMREQUEST  => $method,
        CURLOPT_HTTPHEADER     => $headers,
        CURLOPT_TIMEOUT        => 120,
    ]);
    if ($postFields !== null) {
        curl_setopt($ch, CURLOPT_POSTFIELDS, $postFields);
    }
    $body = curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $err  = curl_error($ch);
    curl_close($ch);
    if ($body === false || $code >= 400) {
        throw new RuntimeException("HTTP {$code}: " . ($err ?: (string)$body));
    }
    return (string)$body;
}

// 1. Balance
echo "Balance: " . apiReq('GET', "{$base}/credits", $key) . "\n";

// 2. Upload
$up = json_decode(apiReq('POST', "{$base}/upload", $key, [
    'file' => new CURLFile($in, 'application/octet-stream', basename($in)),
]), true);
$id = $up['id'] ?? '';
if ($id === '') {
    throw new RuntimeException("Upload did not return file ID");
}
echo "Uploaded ID: {$id}\n";

// 3. Decode
apiReq('POST', "{$base}/files/{$id}/decode?source=0", $key, null, ["Idempotency-Key: decode-{$id}"]);

// 4. Download
$php = apiReq('GET', "{$base}/files/{$id}/download", $key);
file_put_contents($out, $php);
echo "Saved decoded PHP to {$out}\n";
