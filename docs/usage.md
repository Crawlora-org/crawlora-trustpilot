# Trustpilot API endpoint reference and client usage

This reference lists all 10 public Trustpilot API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/trustpilot`, `crawlora-trustpilot`, and `crawlora-trustpilot` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Trustpilot locally; Crawlora is independent from and not endorsed by Trustpilot or its owners.

The package tracks the public API contract revision `sha256:f620e092846a44bd6aa3e0e151c97e99a169948579c23ed81ed0a74d764ae267` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `trustpilot`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `business` | `business` | `trustpilot.business` | `GET /trustpilot/business/{slug}` | `slug` (path, required) | Get Trustpilot business profile |
| `businessLatestReviews` | `business_latest_reviews` | `trustpilot.business_latest_reviews` | `GET /trustpilot/business/{slug}/latest-reviews` | `slug` (path, required), `stars` (query, optional), `language` (query, optional), `limit` (query, optional) | Get the newest Trustpilot reviews of a business |
| `businessRelated` | `business_related` | `trustpilot.business_related` | `GET /trustpilot/business/{slug}/related` | `slug` (path, required) | Get Trustpilot related businesses |
| `businessReviews` | `business_reviews` | `trustpilot.business_reviews` | `GET /trustpilot/business/{slug}/reviews` | `slug` (path, required), `page` (query, optional), `stars` (query, optional), `verified` (query, optional), `replied` (query, optional), `language` (query, optional), `q` (query, optional), `date_from` (query, optional), `date_to` (query, optional) | Get Trustpilot business reviews |
| `businessSearch` | `business_search` | `trustpilot.business_search` | `GET /trustpilot/business-units/search` | `q` (query, required), `country` (query, optional), `page` (query, optional), `page_size` (query, optional) | Search Trustpilot business units |
| `businessSummary` | `business_summary` | `trustpilot.business_summary` | `GET /trustpilot/business/{slug}/summary` | `slug` (path, required) | Get a fast Trustpilot business summary |
| `categories` | `categories` | `trustpilot.categories` | `GET /trustpilot/categories` | — | Get Trustpilot categories |
| `category` | `category` | `trustpilot.category` | `GET /trustpilot/category/{slug}` | `slug` (path, required), `page` (query, optional) | Get Trustpilot category detail |
| `categorySearch` | `category_search` | `trustpilot.category_search` | `GET /trustpilot/categories/search` | `q` (query, required), `country` (query, optional), `locale` (query, optional), `size` (query, optional) | Search Trustpilot categories |
| `review` | `review` | `trustpilot.review` | `GET /trustpilot/reviews/{id}` | `id` (path, required) | Get a Trustpilot review by id |

## Client forms

- JavaScript: import `TrustpilotClient` (also exported as `Client`) from `@crawlora-org/trustpilot`; use `new TrustpilotClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `TrustpilotClient` (also exported as `Client`) from `crawlora_trustpilot`; use `with TrustpilotClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncTrustpilotClient`, used with `async with` and `await`.
- Rust: add `crawlora-trustpilot` with Cargo; import `Client` and the generated operation parameter struct, then call `client.trustpilot.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-trustpilot/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
