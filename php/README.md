# Crawlora Trustpilot API client for PHP (`crawlora/trustpilot`)

This PHP package calls Crawlora's hosted Trustpilot API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering business discovery, review summaries, reviews, and category rankings. It does not call or scrape Trustpilot directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-php-pricing)

## Install

```sh
composer require crawlora/trustpilot
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Trustpilot\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("trustpilot-business", ['slug' => 'www.ikea.com']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported Trustpilot API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-trustpilot/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/trustpilot/business-units/search` | `trustpilot-business-search` | Search Trustpilot business units |
| `GET` | `/trustpilot/business/{slug}` | `trustpilot-business` | Get Trustpilot business profile |
| `GET` | `/trustpilot/business/{slug}/latest-reviews` | `trustpilot-business-latest-reviews` | Get the newest Trustpilot reviews of a business |
| `GET` | `/trustpilot/business/{slug}/related` | `trustpilot-business-related` | Get Trustpilot related businesses |
| `GET` | `/trustpilot/business/{slug}/reviews` | `trustpilot-business-reviews` | Get Trustpilot business reviews |
| `GET` | `/trustpilot/business/{slug}/summary` | `trustpilot-business-summary` | Get a fast Trustpilot business summary |
| `GET` | `/trustpilot/categories` | `trustpilot-categories` | Get Trustpilot categories |
| `GET` | `/trustpilot/categories/search` | `trustpilot-category-search` | Search Trustpilot categories |
| `GET` | `/trustpilot/category/{slug}` | `trustpilot-category` | Get Trustpilot category detail |
| `GET` | `/trustpilot/reviews/{id}` | `trustpilot-review` | Get a Trustpilot review by id |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-trustpilot). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-trustpilot/blob/main/docs/usage.md).
