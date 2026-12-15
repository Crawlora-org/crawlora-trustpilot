<?php

declare(strict_types=1);

namespace Crawlora\Trustpilot;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'trustpilot';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["trustpilot-business", "trustpilot-business-latest-reviews", "trustpilot-business-related", "trustpilot-business-reviews", "trustpilot-business-search", "trustpilot-business-summary", "trustpilot-categories", "trustpilot-category", "trustpilot-category-search", "trustpilot-review"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"trustpilot-business": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business", "method": "GET", "params": [{"description": "Trustpilot business slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "openai.com"}], "path": "/trustpilot/business/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "trustpilot-business-latest-reviews": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-latest-reviews", "method": "GET", "params": [{"description": "Trustpilot business slug (the business domain)", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "wise.com"}, {"description": "Comma-separated star ratings from 1 to 5", "in": "query", "name": "stars", "type": "string", "x-example": "1,2"}, {"description": "Comma-separated two-letter lowercase ISO 639-1 review languages", "in": "query", "name": "language", "type": "string", "x-example": "en,de"}, {"default": 20, "description": "Number of newest reviews, 1 to 100", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/trustpilot/business/{slug}/latest-reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "stars", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "trustpilot-business-related": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-related", "method": "GET", "params": [{"description": "Trustpilot business slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "openai.com"}], "path": "/trustpilot/business/{slug}/related", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "trustpilot-business-reviews": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-reviews", "method": "GET", "params": [{"description": "Trustpilot business slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "openai.com"}, {"description": "1-based page number; defaults to 1, maximum 10", "in": "query", "maximum": 10, "minimum": 1, "name": "page", "type": "integer", "x-example": 1}, {"description": "Filter by star rating from 1 to 5", "in": "query", "maximum": 5, "minimum": 1, "name": "stars", "type": "integer", "x-example": 1}, {"description": "Filter to verified reviews", "in": "query", "name": "verified", "type": "boolean"}, {"description": "Filter to reviews with business replies", "in": "query", "name": "replied", "type": "boolean"}, {"description": "Review language code used by Trustpilot", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Text search within reviews", "in": "query", "name": "q", "type": "string", "x-example": "refund"}, {"description": "Date range start in YYYY-MM-DD; currently rejected by upstream", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-03-01"}, {"description": "Date range end in YYYY-MM-DD; currently rejected by upstream", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-03-30"}], "path": "/trustpilot/business/{slug}/reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "stars", "type": "integer"}, {"in": "query", "name": "verified", "type": "boolean"}, {"in": "query", "name": "replied", "type": "boolean"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}], "security": ["ApiKeyAuth"]}, "trustpilot-business-search": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "openai"}, {"description": "Two-letter country code; defaults to US", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "1-based page number; defaults to 1", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page; defaults to 20, maximum 100", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer", "x-example": 5}], "path": "/trustpilot/business-units/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "trustpilot-business-summary": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-summary", "method": "GET", "params": [{"description": "Trustpilot business slug (the business domain)", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "wise.com"}], "path": "/trustpilot/business/{slug}/summary", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "trustpilot-categories": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-categories", "method": "GET", "params": [], "path": "/trustpilot/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "trustpilot-category": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-category", "method": "GET", "params": [{"description": "Trustpilot category slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "software_company"}, {"description": "1-based page number; defaults to 1", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 1}], "path": "/trustpilot/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "trustpilot-category-search": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-category-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "openai"}, {"description": "Two-letter country code; defaults to US", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Locale in ll-CC format; defaults to en-US", "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Maximum number of categories; defaults to 20", "in": "query", "maximum": 100, "minimum": 1, "name": "size", "type": "integer", "x-example": 3}], "path": "/trustpilot/categories/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "trustpilot-review": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-review", "method": "GET", "params": [{"description": "Trustpilot review id, 24 hexadecimal characters", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "6b17626857362075e74a7be2"}], "path": "/trustpilot/reviews/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-trustpilot-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function business_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-business-search", $params, $responseType);
    }
    public function business(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-business", $params, $responseType);
    }
    public function business_latest_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-business-latest-reviews", $params, $responseType);
    }
    public function business_related(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-business-related", $params, $responseType);
    }
    public function business_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-business-reviews", $params, $responseType);
    }
    public function business_summary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-business-summary", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-categories", $params, $responseType);
    }
    public function category_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-category-search", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-category", $params, $responseType);
    }
    public function review(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("trustpilot-review", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
