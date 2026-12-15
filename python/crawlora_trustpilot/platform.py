"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class TrustpilotClient(CrawloraClient):
    """Synchronous Trustpilot API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-trustpilot-python/0.1.0')
        super().__init__(*args, **kwargs)

    def business_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-business-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def business(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-business', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_latest_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-business-latest-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_related(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-business-related', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-business-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-business-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def category_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-category-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def category(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-category', params, response_type=response_type, timeout=timeout, headers=headers)

    def review(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('trustpilot-review', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncTrustpilotClient(AsyncCrawloraClient):
    """Asynchronous Trustpilot API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-trustpilot-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def business_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-business-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-business', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_latest_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-business-latest-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_related(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-business-related', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-business-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-business-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def category_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-category-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def category(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-category', params, response_type=response_type, timeout=timeout, headers=headers)

    async def review(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('trustpilot-review', params, response_type=response_type, timeout=timeout, headers=headers)
