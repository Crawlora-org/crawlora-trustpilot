"""Typed Trustpilot client for the Crawlora hosted API."""

from .platform import TrustpilotClient, AsyncTrustpilotClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = TrustpilotClient
AsyncClient = AsyncTrustpilotClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Trustpilot'
PLATFORM = 'trustpilot'
CONTRACT_REVISION = 'sha256:f620e092846a44bd6aa3e0e151c97e99a169948579c23ed81ed0a74d764ae267'

__all__ = [
    "TrustpilotClient", "AsyncTrustpilotClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
