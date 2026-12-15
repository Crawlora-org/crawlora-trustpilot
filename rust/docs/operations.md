# Crawlora Trustpilot Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| trustpilot | `trustpilot.business_search` | `trustpilot-business-search` | `GET /trustpilot/business-units/search` | `q` (query String required)<br>`country` (query String)<br>`page` (query i64)<br>`page_size` (query i64) | `ApiKeyAuth` | `TrustpilotBusinessSearchResponse` |  |
| trustpilot | `trustpilot.business` | `trustpilot-business` | `GET /trustpilot/business/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `TrustpilotBusinessResponse` |  |
| trustpilot | `trustpilot.business_latest_reviews` | `trustpilot-business-latest-reviews` | `GET /trustpilot/business/{slug}/latest-reviews` | `slug` (path String required)<br>`stars` (query String)<br>`language` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `TrustpilotBusinessLatestReviewsResponse` |  |
| trustpilot | `trustpilot.business_related` | `trustpilot-business-related` | `GET /trustpilot/business/{slug}/related` | `slug` (path String required) | `ApiKeyAuth` | `TrustpilotBusinessRelatedResponse` |  |
| trustpilot | `trustpilot.business_reviews` | `trustpilot-business-reviews` | `GET /trustpilot/business/{slug}/reviews` | `slug` (path String required)<br>`page` (query i64)<br>`stars` (query i64)<br>`verified` (query bool)<br>`replied` (query bool)<br>`language` (query String)<br>`q` (query String)<br>`date_from` (query String)<br>`date_to` (query String) | `ApiKeyAuth` | `TrustpilotBusinessReviewsResponse` |  |
| trustpilot | `trustpilot.business_summary` | `trustpilot-business-summary` | `GET /trustpilot/business/{slug}/summary` | `slug` (path String required) | `ApiKeyAuth` | `TrustpilotBusinessSummaryResponse` |  |
| trustpilot | `trustpilot.categories` | `trustpilot-categories` | `GET /trustpilot/categories` | none | `ApiKeyAuth` | `TrustpilotCategoriesResponse` |  |
| trustpilot | `trustpilot.category_search` | `trustpilot-category-search` | `GET /trustpilot/categories/search` | `q` (query String required)<br>`country` (query String)<br>`locale` (query String)<br>`size` (query i64) | `ApiKeyAuth` | `TrustpilotCategorySearchResponse` |  |
| trustpilot | `trustpilot.category` | `trustpilot-category` | `GET /trustpilot/category/{slug}` | `slug` (path String required)<br>`page` (query i64) | `ApiKeyAuth` | `TrustpilotCategoryResponse` |  |
| trustpilot | `trustpilot.review` | `trustpilot-review` | `GET /trustpilot/reviews/{id}` | `id` (path String required) | `ApiKeyAuth` | `TrustpilotReviewResponse` |  |
