import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class TrustpilotClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-trustpilot-js/0.1.0" });
    this["businessSearch"] = (...args) => this.request("trustpilot-business-search", ...args);
    this["business"] = (...args) => this.request("trustpilot-business", ...args);
    this["businessLatestReviews"] = (...args) => this.request("trustpilot-business-latest-reviews", ...args);
    this["businessRelated"] = (...args) => this.request("trustpilot-business-related", ...args);
    this["businessReviews"] = (...args) => this.request("trustpilot-business-reviews", ...args);
    this["businessSummary"] = (...args) => this.request("trustpilot-business-summary", ...args);
    this["categories"] = (...args) => this.request("trustpilot-categories", ...args);
    this["categorySearch"] = (...args) => this.request("trustpilot-category-search", ...args);
    this["category"] = (...args) => this.request("trustpilot-category", ...args);
    this["review"] = (...args) => this.request("trustpilot-review", ...args);
  }
}

export { TrustpilotClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default TrustpilotClient;
