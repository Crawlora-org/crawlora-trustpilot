import os

from crawlora_trustpilot import TrustpilotClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TrustpilotClient(api_key=api_key) as client:
    business = client.business(slug='www.ikea.com')
    print('business', business)
    business_reviews = client.business_reviews(slug='www.ikea.com', page=1)
    print('business_reviews', business_reviews)
