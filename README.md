# Trustpilot clients for Crawlora

Official Crawlora client packages for the hosted Trustpilot API. Access 10 API endpoints covering business discovery, review summaries, reviews, and category rankings from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Trustpilot locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Trustpilot or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/trustpilot`](javascript/README.md)
- Python: [`crawlora-trustpilot`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-trustpilot`](go.mod)
- Ruby: [`crawlora-trustpilot`](ruby/README.md)
- Java: [`net.crawlora:crawlora-trustpilot:0.1.0`](java/README.md)
- PHP: [`crawlora/trustpilot`](php/README.md)
- Rust: [`crawlora-trustpilot`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public Trustpilot API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
