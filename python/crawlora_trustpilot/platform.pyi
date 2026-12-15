from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelTrustpilotReviewResponseDoc = TypedDict('ModelTrustpilotReviewResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotReviewResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotReviewResponse = TypedDict('ModelTrustpilotReviewResponse', {
    'business': NotRequired[ModelTrustpilotReviewBusinessRef],
    'extras': NotRequired[dict[str, Any]],
    'review': NotRequired[ModelTrustpilotBusinessReviewItem],
}, total=False)

ModelTrustpilotBusinessReviewItem = TypedDict('ModelTrustpilotBusinessReviewItem', {
    'author_country': NotRequired[str],
    'author_name': NotRequired[str],
    'author_review_count': NotRequired[int],
    'body': NotRequired[str],
    'company_reply': NotRequired[ModelTrustpilotBusinessCompanyReply],
    'experienced_at_text': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'invited': NotRequired[bool],
    'labels': NotRequired[ModelTrustpilotBusinessReviewLabels],
    'published_at_text': NotRequired[str],
    'rating': NotRequired[int],
    'title': NotRequired[str],
    'updated_at_text': NotRequired[str],
    'verified': NotRequired[bool],
}, total=False)

ModelTrustpilotBusinessReviewLabels = TypedDict('ModelTrustpilotBusinessReviewLabels', {
    'filtered': NotRequired[bool],
    'merged': NotRequired[str],
    'pending': NotRequired[bool],
    'review_source': NotRequired[str],
    'verification_level': NotRequired[str],
    'verification_source': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessCompanyReply = TypedDict('ModelTrustpilotBusinessCompanyReply', {
    'message': NotRequired[str],
    'published_at_text': NotRequired[str],
    'updated_at_text': NotRequired[str],
}, total=False)

ModelTrustpilotReviewBusinessRef = TypedDict('ModelTrustpilotReviewBusinessRef', {
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'trustpilot_url': NotRequired[str],
}, total=False)

ModelTrustpilotCategoryResponseDoc = TypedDict('ModelTrustpilotCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotCategoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotCategoryResponse = TypedDict('ModelTrustpilotCategoryResponse', {
    'breadcrumbs': NotRequired[list[ModelTrustpilotCategoryLink]],
    'country': NotRequired[str],
    'items': NotRequired[list[ModelTrustpilotCategoryBusiness]],
    'name': NotRequired[str],
    'newest_companies': NotRequired[list[ModelTrustpilotCategoryBusiness]],
    'page': NotRequired[int],
    'pagination': NotRequired[ModelTrustpilotCategoryPagination],
    'recently_reviewed_companies': NotRequired[list[ModelTrustpilotCategoryBusiness]],
    'related_categories': NotRequired[list[ModelTrustpilotCategoryLink]],
    'slug': NotRequired[str],
    'sort': NotRequired[str],
    'trustpilot_url': NotRequired[str],
}, total=False)

ModelTrustpilotCategoryLink = TypedDict('ModelTrustpilotCategoryLink', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTrustpilotCategoryBusiness = TypedDict('ModelTrustpilotCategoryBusiness', {
    'business_unit_id': NotRequired[str],
    'categories': NotRequired[list[ModelTrustpilotCategoryBusinessTag]],
    'display_name': NotRequired[str],
    'email': NotRequired[str],
    'identifying_name': NotRequired[str],
    'location': NotRequired[ModelTrustpilotCategoryBusinessLocation],
    'logo_url': NotRequired[str],
    'phone': NotRequired[str],
    'recommended': NotRequired[bool],
    'review_count': NotRequired[int],
    'stars': NotRequired[float],
    'trust_score': NotRequired[float],
    'trustpilot_url': NotRequired[str],
    'website_url': NotRequired[str],
}, total=False)

ModelTrustpilotCategoryBusinessLocation = TypedDict('ModelTrustpilotCategoryBusinessLocation', {
    'address': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'zip_code': NotRequired[str],
}, total=False)

ModelTrustpilotCategoryBusinessTag = TypedDict('ModelTrustpilotCategoryBusinessTag', {
    'category_id': NotRequired[str],
    'display_name': NotRequired[str],
    'is_predicted': NotRequired[bool],
    'is_primary': NotRequired[bool],
}, total=False)

ModelTrustpilotCategoryPagination = TypedDict('ModelTrustpilotCategoryPagination', {
    'has_next_page': NotRequired[bool],
    'next_page': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'total_hits': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelTrustpilotCategorySearchResponseDoc = TypedDict('ModelTrustpilotCategorySearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotCategorySearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotCategorySearchResponse = TypedDict('ModelTrustpilotCategorySearchResponse', {
    'categories': NotRequired[list[ModelTrustpilotCategorySearchResult]],
    'country': NotRequired[str],
    'locale': NotRequired[str],
    'query': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

ModelTrustpilotCategorySearchResult = TypedDict('ModelTrustpilotCategorySearchResult', {
    'category_id': NotRequired[str],
    'display_name': NotRequired[str],
    'top_level_category_id': NotRequired[str],
}, total=False)

ModelTrustpilotCategoriesResponseDoc = TypedDict('ModelTrustpilotCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotCategoriesResponse = TypedDict('ModelTrustpilotCategoriesResponse', {
    'groups': NotRequired[list[ModelTrustpilotCategoryGroup]],
}, total=False)

ModelTrustpilotCategoryGroup = TypedDict('ModelTrustpilotCategoryGroup', {
    'items': NotRequired[list[ModelTrustpilotCategoryLink]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessSummaryResponseDoc = TypedDict('ModelTrustpilotBusinessSummaryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotSummaryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotSummaryResponse = TypedDict('ModelTrustpilotSummaryResponse', {
    'business_unit_id': NotRequired[str],
    'country_code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'locations': NotRequired[list[ModelTrustpilotSummaryLocation]],
    'name': NotRequired[str],
    'rating': NotRequired[float],
    'rating_histogram': NotRequired[ModelTrustpilotBusinessRatingHistogram],
    'rating_label': NotRequired[str],
    'review_count': NotRequired[int],
    'slug': NotRequired[str],
    'topics': NotRequired[list[ModelTrustpilotSummaryTopic]],
    'trust_score': NotRequired[float],
    'trustpilot_url': NotRequired[str],
    'website_url': NotRequired[str],
}, total=False)

ModelTrustpilotSummaryTopic = TypedDict('ModelTrustpilotSummaryTopic', {
    'key': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessRatingHistogram = TypedDict('ModelTrustpilotBusinessRatingHistogram', {
    'five': NotRequired[int],
    'four': NotRequired[int],
    'one': NotRequired[int],
    'three': NotRequired[int],
    'total': NotRequired[int],
    'two': NotRequired[int],
}, total=False)

ModelTrustpilotSummaryLocation = TypedDict('ModelTrustpilotSummaryLocation', {
    'address': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url_name': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessReviewsResponseDoc = TypedDict('ModelTrustpilotBusinessReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotBusinessReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessReviewsResponse = TypedDict('ModelTrustpilotBusinessReviewsResponse', {
    'applied_filters': NotRequired[ModelTrustpilotBusinessReviewsAppliedFilters],
    'business': NotRequired[ModelTrustpilotBusinessHeader],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelTrustpilotBusinessReviewItem]],
    'pagination': NotRequired[ModelTrustpilotBusinessReviewsPagination],
}, total=False)

ModelTrustpilotBusinessReviewsPagination = TypedDict('ModelTrustpilotBusinessReviewsPagination', {
    'has_next_page': NotRequired[bool],
    'next_page': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'total_pages': NotRequired[int],
    'total_reviews': NotRequired[int],
}, total=False)

ModelTrustpilotBusinessHeader = TypedDict('ModelTrustpilotBusinessHeader', {
    'claimed': NotRequired[bool],
    'name': NotRequired[str],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'slug': NotRequired[str],
    'trust_score': NotRequired[float],
    'trustpilot_url': NotRequired[str],
    'website_url': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessReviewsAppliedFilters = TypedDict('ModelTrustpilotBusinessReviewsAppliedFilters', {
    'language': NotRequired[str],
    'query': NotRequired[str],
    'replied': NotRequired[bool],
    'stars': NotRequired[int],
    'verified': NotRequired[bool],
}, total=False)

ModelTrustpilotBusinessRelatedResponseDoc = TypedDict('ModelTrustpilotBusinessRelatedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotBusinessRelatedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessRelatedResponse = TypedDict('ModelTrustpilotBusinessRelatedResponse', {
    'business': NotRequired[ModelTrustpilotBusinessHeader],
    'items': NotRequired[list[ModelTrustpilotRelatedBusiness]],
}, total=False)

ModelTrustpilotRelatedBusiness = TypedDict('ModelTrustpilotRelatedBusiness', {
    'business_unit_id': NotRequired[str],
    'display_name': NotRequired[str],
    'identifying_name': NotRequired[str],
    'logo_url': NotRequired[str],
    'review_count': NotRequired[int],
    'source': NotRequired[str],
    'stars': NotRequired[float],
    'trust_score': NotRequired[float],
    'trustpilot_url': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessLatestReviewsResponseDoc = TypedDict('ModelTrustpilotBusinessLatestReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotLatestReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotLatestReviewsResponse = TypedDict('ModelTrustpilotLatestReviewsResponse', {
    'applied_filters': NotRequired[ModelTrustpilotLatestReviewFilters],
    'business': NotRequired[ModelTrustpilotWidgetBusiness],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelTrustpilotLatestReviewItem]],
}, total=False)

ModelTrustpilotLatestReviewItem = TypedDict('ModelTrustpilotLatestReviewItem', {
    'author_country': NotRequired[str],
    'author_location': NotRequired[str],
    'author_name': NotRequired[str],
    'body': NotRequired[str],
    'company_reply': NotRequired[ModelTrustpilotLatestReviewReply],
    'experienced_at_text': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'is_snippet': NotRequired[bool],
    'language': NotRequired[str],
    'published_at_text': NotRequired[str],
    'rating': NotRequired[int],
    'review_source': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'verification_level': NotRequired[str],
    'verification_source': NotRequired[str],
    'verified': NotRequired[bool],
    'verified_at_text': NotRequired[str],
}, total=False)

ModelTrustpilotLatestReviewReply = TypedDict('ModelTrustpilotLatestReviewReply', {
    'message': NotRequired[str],
    'published_at_text': NotRequired[str],
}, total=False)

ModelTrustpilotWidgetBusiness = TypedDict('ModelTrustpilotWidgetBusiness', {
    'business_unit_id': NotRequired[str],
    'country_code': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'rating': NotRequired[float],
    'rating_histogram': NotRequired[ModelTrustpilotBusinessRatingHistogram],
    'rating_label': NotRequired[str],
    'review_count': NotRequired[int],
    'slug': NotRequired[str],
    'trust_score': NotRequired[float],
    'trustpilot_url': NotRequired[str],
    'website_url': NotRequired[str],
}, total=False)

ModelTrustpilotLatestReviewFilters = TypedDict('ModelTrustpilotLatestReviewFilters', {
    'language': NotRequired[list[str]],
    'limit': NotRequired[int],
    'stars': NotRequired[list[int]],
}, total=False)

ModelTrustpilotBusinessProfileResponseDoc = TypedDict('ModelTrustpilotBusinessProfileResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotBusinessResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessResponse = TypedDict('ModelTrustpilotBusinessResponse', {
    'about': NotRequired[ModelTrustpilotBusinessAbout],
    'breadcrumbs': NotRequired[list[ModelTrustpilotBusinessBreadcrumb]],
    'categories': NotRequired[list[ModelTrustpilotBusinessCategory]],
    'claimed': NotRequired[bool],
    'company_activity': NotRequired[ModelTrustpilotBusinessActivity],
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'page_meta': NotRequired[ModelTrustpilotBusinessPageMeta],
    'paid_subscription': NotRequired[bool],
    'rating': NotRequired[float],
    'rating_histogram': NotRequired[ModelTrustpilotBusinessRatingHistogram],
    'reply_metrics': NotRequired[ModelTrustpilotBusinessReplyMetrics],
    'review_count': NotRequired[int],
    'review_summary': NotRequired[ModelTrustpilotBusinessReviewSummary],
    'review_topics': NotRequired[list[ModelTrustpilotBusinessReviewTopic]],
    'slug': NotRequired[str],
    'trust_score': NotRequired[float],
    'trustpilot_url': NotRequired[str],
    'website_url': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessReviewTopic = TypedDict('ModelTrustpilotBusinessReviewTopic', {
    'model_version': NotRequired[str],
    'order': NotRequired[int],
    'summary': NotRequired[str],
    'topic': NotRequired[str],
    'updated_at': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessReviewSummary = TypedDict('ModelTrustpilotBusinessReviewSummary', {
    'model_version': NotRequired[str],
    'status': NotRequired[str],
    'summary': NotRequired[str],
    'updated_at': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessReplyMetrics = TypedDict('ModelTrustpilotBusinessReplyMetrics', {
    'average_days_to_reply': NotRequired[float],
    'last_reply_to_negative_review': NotRequired[str],
    'negative_reviews_with_replies': NotRequired[int],
    'reply_percentage': NotRequired[float],
    'total_negative_reviews': NotRequired[int],
}, total=False)

ModelTrustpilotBusinessPageMeta = TypedDict('ModelTrustpilotBusinessPageMeta', {
    'canonical_url': NotRequired[str],
    'domain': NotRequired[str],
    'languages': NotRequired[list[ModelTrustpilotBusinessPageLanguage]],
    'locale': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessPageLanguage = TypedDict('ModelTrustpilotBusinessPageLanguage', {
    'iso_language': NotRequired[str],
    'language_code': NotRequired[str],
    'locale': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessActivity = TypedDict('ModelTrustpilotBusinessActivity', {
    'claimed_date': NotRequired[str],
    'has_business_unit_merge_history': NotRequired[bool],
    'has_subscription': NotRequired[bool],
    'is_asking_for_reviews': NotRequired[bool],
    'is_claimed': NotRequired[bool],
    'is_using_ai_responses': NotRequired[bool],
    'is_using_paid_features': NotRequired[bool],
    'previously_claimed': NotRequired[bool],
    'verification': NotRequired[ModelTrustpilotBusinessVerification],
}, total=False)

ModelTrustpilotBusinessVerification = TypedDict('ModelTrustpilotBusinessVerification', {
    'verified_by_google': NotRequired[bool],
    'verified_payment_method': NotRequired[bool],
    'verified_user_identity': NotRequired[bool],
}, total=False)

ModelTrustpilotBusinessCategory = TypedDict('ModelTrustpilotBusinessCategory', {
    'cardinality': NotRequired[int],
    'id': NotRequired[str],
    'is_primary': NotRequired[bool],
    'name': NotRequired[str],
    'rank': NotRequired[int],
}, total=False)

ModelTrustpilotBusinessBreadcrumb = TypedDict('ModelTrustpilotBusinessBreadcrumb', {
    'id': NotRequired[str],
    'level': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessAbout = TypedDict('ModelTrustpilotBusinessAbout', {
    'business_country_code': NotRequired[str],
    'contact': NotRequired[ModelTrustpilotBusinessContact],
    'description_html': NotRequired[str],
    'description_text': NotRequired[str],
    'facebook_url': NotRequired[str],
    'has_company_elements': NotRequired[bool],
    'information_source': NotRequired[str],
    'promotion_points': NotRequired[list[str]],
    'promotion_title': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessContact = TypedDict('ModelTrustpilotBusinessContact', {
    'address': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'email': NotRequired[str],
    'phone': NotRequired[str],
    'zip_code': NotRequired[str],
}, total=False)

ModelTrustpilotBusinessSearchResponseDoc = TypedDict('ModelTrustpilotBusinessSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelTrustpilotSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelTrustpilotSearchResponse = TypedDict('ModelTrustpilotSearchResponse', {
    'country': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelTrustpilotSearchResult]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'query': NotRequired[str],
    'search_mode': NotRequired[str],
    'total_hits': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelTrustpilotSearchResult = TypedDict('ModelTrustpilotSearchResult', {
    'address': NotRequired[ModelTrustpilotSearchAddress],
    'business_unit_id': NotRequired[str],
    'categories': NotRequired[list[ModelTrustpilotSearchCategory]],
    'country_code': NotRequired[str],
    'display_name': NotRequired[str],
    'email': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'identifying_name': NotRequired[str],
    'logo_url': NotRequired[str],
    'phone': NotRequired[str],
    'predicted_top_category': NotRequired[ModelTrustpilotSearchCategory],
    'review_count': NotRequired[int],
    'stars': NotRequired[float],
    'trust_score': NotRequired[float],
    'trustpilot_url': NotRequired[str],
    'verified': NotRequired[bool],
    'website_url': NotRequired[str],
}, total=False)

ModelTrustpilotSearchCategory = TypedDict('ModelTrustpilotSearchCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'primary': NotRequired[bool],
}, total=False)

ModelTrustpilotSearchAddress = TypedDict('ModelTrustpilotSearchAddress', {
    'approximate_area': NotRequired[ModelTrustpilotSearchAreaBounds],
    'city': NotRequired[str],
    'coordinates': NotRequired[ModelTrustpilotSearchCoordinates],
    'country': NotRequired[str],
    'country_code': NotRequired[str],
    'postcode': NotRequired[str],
    'street': NotRequired[str],
}, total=False)

ModelTrustpilotSearchCoordinates = TypedDict('ModelTrustpilotSearchCoordinates', {
    'lat': NotRequired[float],
    'lon': NotRequired[float],
}, total=False)

ModelTrustpilotSearchAreaBounds = TypedDict('ModelTrustpilotSearchAreaBounds', {
    'north_west': NotRequired[ModelTrustpilotSearchCoordinates],
    'south_east': NotRequired[ModelTrustpilotSearchCoordinates],
}, total=False)

TrustpilotBusinessSearchResponse = ModelTrustpilotBusinessSearchResponseDoc
TrustpilotBusinessSearchParams = TypedDict('TrustpilotBusinessSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

TrustpilotBusinessResponse = ModelTrustpilotBusinessProfileResponseDoc
TrustpilotBusinessParams = TypedDict('TrustpilotBusinessParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessLatestReviewsResponse = ModelTrustpilotBusinessLatestReviewsResponseDoc
TrustpilotBusinessLatestReviewsParams = TypedDict('TrustpilotBusinessLatestReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'stars': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

TrustpilotBusinessRelatedResponse = ModelTrustpilotBusinessRelatedResponseDoc
TrustpilotBusinessRelatedParams = TypedDict('TrustpilotBusinessRelatedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessReviewsResponse = ModelTrustpilotBusinessReviewsResponseDoc
TrustpilotBusinessReviewsParams = TypedDict('TrustpilotBusinessReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'stars': NotRequired[int],
    'verified': NotRequired[bool],
    'replied': NotRequired[bool],
    'language': NotRequired[str],
    'q': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
}, total=False)

TrustpilotBusinessSummaryResponse = ModelTrustpilotBusinessSummaryResponseDoc
TrustpilotBusinessSummaryParams = TypedDict('TrustpilotBusinessSummaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

TrustpilotCategoriesResponse = ModelTrustpilotCategoriesResponseDoc
TrustpilotCategoriesParams = TypedDict('TrustpilotCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TrustpilotCategorySearchResponse = ModelTrustpilotCategorySearchResponseDoc
TrustpilotCategorySearchParams = TypedDict('TrustpilotCategorySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'country': NotRequired[str],
    'locale': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

TrustpilotCategoryResponse = ModelTrustpilotCategoryResponseDoc
TrustpilotCategoryParams = TypedDict('TrustpilotCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

TrustpilotReviewResponse = ModelTrustpilotReviewResponseDoc
TrustpilotReviewParams = TypedDict('TrustpilotReviewParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

class TrustpilotGroup:
    @overload
    def business_search(self, **params: Unpack[TrustpilotBusinessSearchStreamParams]) -> BinaryIO: ...
    @overload
    def business_search(self, **params: Unpack[TrustpilotBusinessSearchTextResponseParams]) -> str: ...
    @overload
    def business_search(self, **params: Unpack[TrustpilotBusinessSearchDefaultParams]) -> TrustpilotBusinessSearchResponse: ...
    @overload
    def business(self, **params: Unpack[TrustpilotBusinessStreamParams]) -> BinaryIO: ...
    @overload
    def business(self, **params: Unpack[TrustpilotBusinessTextResponseParams]) -> str: ...
    @overload
    def business(self, **params: Unpack[TrustpilotBusinessDefaultParams]) -> TrustpilotBusinessResponse: ...
    @overload
    def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsTextResponseParams]) -> str: ...
    @overload
    def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsDefaultParams]) -> TrustpilotBusinessLatestReviewsResponse: ...
    @overload
    def business_related(self, **params: Unpack[TrustpilotBusinessRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def business_related(self, **params: Unpack[TrustpilotBusinessRelatedTextResponseParams]) -> str: ...
    @overload
    def business_related(self, **params: Unpack[TrustpilotBusinessRelatedDefaultParams]) -> TrustpilotBusinessRelatedResponse: ...
    @overload
    def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsDefaultParams]) -> TrustpilotBusinessReviewsResponse: ...
    @overload
    def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryTextResponseParams]) -> str: ...
    @overload
    def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryDefaultParams]) -> TrustpilotBusinessSummaryResponse: ...
    @overload
    def categories(self, **params: Unpack[TrustpilotCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[TrustpilotCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[TrustpilotCategoriesDefaultParams]) -> TrustpilotCategoriesResponse: ...
    @overload
    def category_search(self, **params: Unpack[TrustpilotCategorySearchStreamParams]) -> BinaryIO: ...
    @overload
    def category_search(self, **params: Unpack[TrustpilotCategorySearchTextResponseParams]) -> str: ...
    @overload
    def category_search(self, **params: Unpack[TrustpilotCategorySearchDefaultParams]) -> TrustpilotCategorySearchResponse: ...
    @overload
    def category(self, **params: Unpack[TrustpilotCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[TrustpilotCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[TrustpilotCategoryDefaultParams]) -> TrustpilotCategoryResponse: ...
    @overload
    def review(self, **params: Unpack[TrustpilotReviewStreamParams]) -> BinaryIO: ...
    @overload
    def review(self, **params: Unpack[TrustpilotReviewTextResponseParams]) -> str: ...
    @overload
    def review(self, **params: Unpack[TrustpilotReviewDefaultParams]) -> TrustpilotReviewResponse: ...

OperationId = Literal[
    'trustpilot-business-search',
    'trustpilot-business',
    'trustpilot-business-latest-reviews',
    'trustpilot-business-related',
    'trustpilot-business-reviews',
    'trustpilot-business-summary',
    'trustpilot-categories',
    'trustpilot-category-search',
    'trustpilot-category',
    'trustpilot-review',
]

class CrawloraClient:
    trustpilot: TrustpilotGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-business-search'],
        params: TrustpilotBusinessSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-business'],
        params: TrustpilotBusinessParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-business-latest-reviews'],
        params: TrustpilotBusinessLatestReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessLatestReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-business-related'],
        params: TrustpilotBusinessRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessRelatedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-business-reviews'],
        params: TrustpilotBusinessReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-business-summary'],
        params: TrustpilotBusinessSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessSummaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-categories'],
        params: TrustpilotCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-category-search'],
        params: TrustpilotCategorySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotCategorySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-category'],
        params: TrustpilotCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['trustpilot-review'],
        params: TrustpilotReviewParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotReviewResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-business-search'],
        params: TrustpilotBusinessSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-business'],
        params: TrustpilotBusinessParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-business-latest-reviews'],
        params: TrustpilotBusinessLatestReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessLatestReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-business-related'],
        params: TrustpilotBusinessRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessRelatedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-business-reviews'],
        params: TrustpilotBusinessReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-business-summary'],
        params: TrustpilotBusinessSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotBusinessSummaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-categories'],
        params: TrustpilotCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-category-search'],
        params: TrustpilotCategorySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotCategorySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-category'],
        params: TrustpilotCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['trustpilot-review'],
        params: TrustpilotReviewParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TrustpilotReviewResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class TrustpilotClient(CrawloraClient):
    def __enter__(self) -> TrustpilotClient: ...
    @overload
    def business_search(self, **params: Unpack[TrustpilotBusinessSearchStreamParams]) -> BinaryIO: ...
    @overload
    def business_search(self, **params: Unpack[TrustpilotBusinessSearchTextResponseParams]) -> str: ...
    @overload
    def business_search(self, **params: Unpack[TrustpilotBusinessSearchDefaultParams]) -> TrustpilotBusinessSearchResponse: ...
    @overload
    def business(self, **params: Unpack[TrustpilotBusinessStreamParams]) -> BinaryIO: ...
    @overload
    def business(self, **params: Unpack[TrustpilotBusinessTextResponseParams]) -> str: ...
    @overload
    def business(self, **params: Unpack[TrustpilotBusinessDefaultParams]) -> TrustpilotBusinessResponse: ...
    @overload
    def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsTextResponseParams]) -> str: ...
    @overload
    def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsDefaultParams]) -> TrustpilotBusinessLatestReviewsResponse: ...
    @overload
    def business_related(self, **params: Unpack[TrustpilotBusinessRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def business_related(self, **params: Unpack[TrustpilotBusinessRelatedTextResponseParams]) -> str: ...
    @overload
    def business_related(self, **params: Unpack[TrustpilotBusinessRelatedDefaultParams]) -> TrustpilotBusinessRelatedResponse: ...
    @overload
    def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsDefaultParams]) -> TrustpilotBusinessReviewsResponse: ...
    @overload
    def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryTextResponseParams]) -> str: ...
    @overload
    def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryDefaultParams]) -> TrustpilotBusinessSummaryResponse: ...
    @overload
    def categories(self, **params: Unpack[TrustpilotCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[TrustpilotCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[TrustpilotCategoriesDefaultParams]) -> TrustpilotCategoriesResponse: ...
    @overload
    def category_search(self, **params: Unpack[TrustpilotCategorySearchStreamParams]) -> BinaryIO: ...
    @overload
    def category_search(self, **params: Unpack[TrustpilotCategorySearchTextResponseParams]) -> str: ...
    @overload
    def category_search(self, **params: Unpack[TrustpilotCategorySearchDefaultParams]) -> TrustpilotCategorySearchResponse: ...
    @overload
    def category(self, **params: Unpack[TrustpilotCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[TrustpilotCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[TrustpilotCategoryDefaultParams]) -> TrustpilotCategoryResponse: ...
    @overload
    def review(self, **params: Unpack[TrustpilotReviewStreamParams]) -> BinaryIO: ...
    @overload
    def review(self, **params: Unpack[TrustpilotReviewTextResponseParams]) -> str: ...
    @overload
    def review(self, **params: Unpack[TrustpilotReviewDefaultParams]) -> TrustpilotReviewResponse: ...

class AsyncTrustpilotClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncTrustpilotClient: ...
    trustpilot: _AsyncTrustpilotGroup
    @overload
    async def business_search(self, **params: Unpack[TrustpilotBusinessSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def business_search(self, **params: Unpack[TrustpilotBusinessSearchTextResponseParams]) -> str: ...
    @overload
    async def business_search(self, **params: Unpack[TrustpilotBusinessSearchDefaultParams]) -> TrustpilotBusinessSearchResponse: ...
    @overload
    async def business(self, **params: Unpack[TrustpilotBusinessStreamParams]) -> BinaryIO: ...
    @overload
    async def business(self, **params: Unpack[TrustpilotBusinessTextResponseParams]) -> str: ...
    @overload
    async def business(self, **params: Unpack[TrustpilotBusinessDefaultParams]) -> TrustpilotBusinessResponse: ...
    @overload
    async def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsTextResponseParams]) -> str: ...
    @overload
    async def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsDefaultParams]) -> TrustpilotBusinessLatestReviewsResponse: ...
    @overload
    async def business_related(self, **params: Unpack[TrustpilotBusinessRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def business_related(self, **params: Unpack[TrustpilotBusinessRelatedTextResponseParams]) -> str: ...
    @overload
    async def business_related(self, **params: Unpack[TrustpilotBusinessRelatedDefaultParams]) -> TrustpilotBusinessRelatedResponse: ...
    @overload
    async def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    async def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsDefaultParams]) -> TrustpilotBusinessReviewsResponse: ...
    @overload
    async def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryTextResponseParams]) -> str: ...
    @overload
    async def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryDefaultParams]) -> TrustpilotBusinessSummaryResponse: ...
    @overload
    async def categories(self, **params: Unpack[TrustpilotCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[TrustpilotCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[TrustpilotCategoriesDefaultParams]) -> TrustpilotCategoriesResponse: ...
    @overload
    async def category_search(self, **params: Unpack[TrustpilotCategorySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def category_search(self, **params: Unpack[TrustpilotCategorySearchTextResponseParams]) -> str: ...
    @overload
    async def category_search(self, **params: Unpack[TrustpilotCategorySearchDefaultParams]) -> TrustpilotCategorySearchResponse: ...
    @overload
    async def category(self, **params: Unpack[TrustpilotCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[TrustpilotCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[TrustpilotCategoryDefaultParams]) -> TrustpilotCategoryResponse: ...
    @overload
    async def review(self, **params: Unpack[TrustpilotReviewStreamParams]) -> BinaryIO: ...
    @overload
    async def review(self, **params: Unpack[TrustpilotReviewTextResponseParams]) -> str: ...
    @overload
    async def review(self, **params: Unpack[TrustpilotReviewDefaultParams]) -> TrustpilotReviewResponse: ...

class _AsyncTrustpilotGroup:
    @overload
    async def business_search(self, **params: Unpack[TrustpilotBusinessSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def business_search(self, **params: Unpack[TrustpilotBusinessSearchTextResponseParams]) -> str: ...
    @overload
    async def business_search(self, **params: Unpack[TrustpilotBusinessSearchDefaultParams]) -> TrustpilotBusinessSearchResponse: ...
    @overload
    async def business(self, **params: Unpack[TrustpilotBusinessStreamParams]) -> BinaryIO: ...
    @overload
    async def business(self, **params: Unpack[TrustpilotBusinessTextResponseParams]) -> str: ...
    @overload
    async def business(self, **params: Unpack[TrustpilotBusinessDefaultParams]) -> TrustpilotBusinessResponse: ...
    @overload
    async def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsTextResponseParams]) -> str: ...
    @overload
    async def business_latest_reviews(self, **params: Unpack[TrustpilotBusinessLatestReviewsDefaultParams]) -> TrustpilotBusinessLatestReviewsResponse: ...
    @overload
    async def business_related(self, **params: Unpack[TrustpilotBusinessRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def business_related(self, **params: Unpack[TrustpilotBusinessRelatedTextResponseParams]) -> str: ...
    @overload
    async def business_related(self, **params: Unpack[TrustpilotBusinessRelatedDefaultParams]) -> TrustpilotBusinessRelatedResponse: ...
    @overload
    async def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    async def business_reviews(self, **params: Unpack[TrustpilotBusinessReviewsDefaultParams]) -> TrustpilotBusinessReviewsResponse: ...
    @overload
    async def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryTextResponseParams]) -> str: ...
    @overload
    async def business_summary(self, **params: Unpack[TrustpilotBusinessSummaryDefaultParams]) -> TrustpilotBusinessSummaryResponse: ...
    @overload
    async def categories(self, **params: Unpack[TrustpilotCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[TrustpilotCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[TrustpilotCategoriesDefaultParams]) -> TrustpilotCategoriesResponse: ...
    @overload
    async def category_search(self, **params: Unpack[TrustpilotCategorySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def category_search(self, **params: Unpack[TrustpilotCategorySearchTextResponseParams]) -> str: ...
    @overload
    async def category_search(self, **params: Unpack[TrustpilotCategorySearchDefaultParams]) -> TrustpilotCategorySearchResponse: ...
    @overload
    async def category(self, **params: Unpack[TrustpilotCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[TrustpilotCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[TrustpilotCategoryDefaultParams]) -> TrustpilotCategoryResponse: ...
    @overload
    async def review(self, **params: Unpack[TrustpilotReviewStreamParams]) -> BinaryIO: ...
    @overload
    async def review(self, **params: Unpack[TrustpilotReviewTextResponseParams]) -> str: ...
    @overload
    async def review(self, **params: Unpack[TrustpilotReviewDefaultParams]) -> TrustpilotReviewResponse: ...

TrustpilotBusinessSearchDefaultParams = TypedDict('TrustpilotBusinessSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

TrustpilotBusinessSearchTextResponseParams = TypedDict('TrustpilotBusinessSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

TrustpilotBusinessSearchStreamParams = TypedDict('TrustpilotBusinessSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'country': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

TrustpilotBusinessDefaultParams = TypedDict('TrustpilotBusinessDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessTextResponseParams = TypedDict('TrustpilotBusinessTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessStreamParams = TypedDict('TrustpilotBusinessStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessLatestReviewsDefaultParams = TypedDict('TrustpilotBusinessLatestReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'stars': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

TrustpilotBusinessLatestReviewsTextResponseParams = TypedDict('TrustpilotBusinessLatestReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'stars': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

TrustpilotBusinessLatestReviewsStreamParams = TypedDict('TrustpilotBusinessLatestReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'stars': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

TrustpilotBusinessRelatedDefaultParams = TypedDict('TrustpilotBusinessRelatedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessRelatedTextResponseParams = TypedDict('TrustpilotBusinessRelatedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessRelatedStreamParams = TypedDict('TrustpilotBusinessRelatedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessReviewsDefaultParams = TypedDict('TrustpilotBusinessReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'stars': NotRequired[int],
    'verified': NotRequired[bool],
    'replied': NotRequired[bool],
    'language': NotRequired[str],
    'q': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
}, total=False)

TrustpilotBusinessReviewsTextResponseParams = TypedDict('TrustpilotBusinessReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'stars': NotRequired[int],
    'verified': NotRequired[bool],
    'replied': NotRequired[bool],
    'language': NotRequired[str],
    'q': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
}, total=False)

TrustpilotBusinessReviewsStreamParams = TypedDict('TrustpilotBusinessReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'stars': NotRequired[int],
    'verified': NotRequired[bool],
    'replied': NotRequired[bool],
    'language': NotRequired[str],
    'q': NotRequired[str],
    'date_from': NotRequired[str],
    'date_to': NotRequired[str],
}, total=False)

TrustpilotBusinessSummaryDefaultParams = TypedDict('TrustpilotBusinessSummaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessSummaryTextResponseParams = TypedDict('TrustpilotBusinessSummaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

TrustpilotBusinessSummaryStreamParams = TypedDict('TrustpilotBusinessSummaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

TrustpilotCategoriesDefaultParams = TypedDict('TrustpilotCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TrustpilotCategoriesTextResponseParams = TypedDict('TrustpilotCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TrustpilotCategoriesStreamParams = TypedDict('TrustpilotCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TrustpilotCategorySearchDefaultParams = TypedDict('TrustpilotCategorySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'country': NotRequired[str],
    'locale': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

TrustpilotCategorySearchTextResponseParams = TypedDict('TrustpilotCategorySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'country': NotRequired[str],
    'locale': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

TrustpilotCategorySearchStreamParams = TypedDict('TrustpilotCategorySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'country': NotRequired[str],
    'locale': NotRequired[str],
    'size': NotRequired[int],
}, total=False)

TrustpilotCategoryDefaultParams = TypedDict('TrustpilotCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

TrustpilotCategoryTextResponseParams = TypedDict('TrustpilotCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

TrustpilotCategoryStreamParams = TypedDict('TrustpilotCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
}, total=False)

TrustpilotReviewDefaultParams = TypedDict('TrustpilotReviewDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TrustpilotReviewTextResponseParams = TypedDict('TrustpilotReviewTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TrustpilotReviewStreamParams = TypedDict('TrustpilotReviewStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)
