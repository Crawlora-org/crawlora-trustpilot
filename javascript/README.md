# @crawlora-org/trustpilot — Trustpilot API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Trustpilot API.
It exposes 10 API endpoints for business discovery, review summaries, reviews, and category rankings through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-javascript-homepage). It does not run a browser or scrape Trustpilot locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Trustpilot or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-javascript-pricing)

## Install

```sh
npm install @crawlora-org/trustpilot
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=trustpilot-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { TrustpilotClient } from "@crawlora-org/trustpilot";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TrustpilotClient({ apiKey });
const result1 = await client.business({ slug: "www.ikea.com" });
console.log(result1);
const result2 = await client.businessReviews({ slug: "www.ikea.com", page: 1 });
console.log(result2);
```

The client also exports `Client` as an alias for `TrustpilotClient`. Operation
methods are available directly in camelCase and through the `trustpilot`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-trustpilot/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-trustpilot/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Trustpilot API endpoints

This package exposes each route below as a direct method and through the `trustpilot` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-trustpilot/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
