# Crawlora Trustpilot API client for Ruby (`crawlora-trustpilot`)

This Ruby gem calls Crawlora's hosted Trustpilot API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering business discovery, review summaries, reviews, and category rankings; it does not call or scrape Trustpilot directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-ruby-pricing)

## Install

```ruby
gem "crawlora-trustpilot"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/trustpilot"

client = Crawlora::Trustpilot::Client.new
result = client.request("trustpilot-business", JSON.parse("{\"slug\": \"www.ikea.com\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Trustpilot::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Trustpilot API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-trustpilot/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-trustpilot) for account setup, the API operation reference, and release history.
