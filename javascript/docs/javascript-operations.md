# Crawlora Trustpilot JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| trustpilot | `trustpilot.businessSearch` | `trustpilot-business-search` | `GET /trustpilot/business-units/search` | `q` (query string required)<br>`country` (query string)<br>`page` (query number)<br>`page_size` (query number) | `ApiKeyAuth` | `TrustpilotBusinessSearchResponse` |  |
| trustpilot | `trustpilot.business` | `trustpilot-business` | `GET /trustpilot/business/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `TrustpilotBusinessResponse` |  |
| trustpilot | `trustpilot.businessLatestReviews` | `trustpilot-business-latest-reviews` | `GET /trustpilot/business/{slug}/latest-reviews` | `slug` (path string required)<br>`stars` (query string)<br>`language` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `TrustpilotBusinessLatestReviewsResponse` |  |
| trustpilot | `trustpilot.businessRelated` | `trustpilot-business-related` | `GET /trustpilot/business/{slug}/related` | `slug` (path string required) | `ApiKeyAuth` | `TrustpilotBusinessRelatedResponse` |  |
| trustpilot | `trustpilot.businessReviews` | `trustpilot-business-reviews` | `GET /trustpilot/business/{slug}/reviews` | `slug` (path string required)<br>`page` (query number)<br>`stars` (query number)<br>`verified` (query boolean)<br>`replied` (query boolean)<br>`language` (query string)<br>`q` (query string)<br>`date_from` (query string)<br>`date_to` (query string) | `ApiKeyAuth` | `TrustpilotBusinessReviewsResponse` |  |
| trustpilot | `trustpilot.businessSummary` | `trustpilot-business-summary` | `GET /trustpilot/business/{slug}/summary` | `slug` (path string required) | `ApiKeyAuth` | `TrustpilotBusinessSummaryResponse` |  |
| trustpilot | `trustpilot.categories` | `trustpilot-categories` | `GET /trustpilot/categories` | none | `ApiKeyAuth` | `TrustpilotCategoriesResponse` |  |
| trustpilot | `trustpilot.categorySearch` | `trustpilot-category-search` | `GET /trustpilot/categories/search` | `q` (query string required)<br>`country` (query string)<br>`locale` (query string)<br>`size` (query number) | `ApiKeyAuth` | `TrustpilotCategorySearchResponse` |  |
| trustpilot | `trustpilot.category` | `trustpilot-category` | `GET /trustpilot/category/{slug}` | `slug` (path string required)<br>`page` (query number) | `ApiKeyAuth` | `TrustpilotCategoryResponse` |  |
| trustpilot | `trustpilot.review` | `trustpilot-review` | `GET /trustpilot/reviews/{id}` | `id` (path string required) | `ApiKeyAuth` | `TrustpilotReviewResponse` |  |
