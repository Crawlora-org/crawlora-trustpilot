# Crawlora Trustpilot API client for Java

The official Java client for Crawlora's hosted Trustpilot API. It exposes 10 endpoints covering business discovery, review summaries, reviews, and category rankings. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-trustpilot</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-java-console) to get an API key.

```java
import net.crawlora.trustpilot.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.business(Map.ofEntries(Map.entry("slug", "www.ikea.com")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Trustpilot API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-trustpilot/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-trustpilot)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-java-api-docs)
