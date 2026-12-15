import { TrustpilotClient } from "../src/index.js";

const client = new TrustpilotClient({ apiKey: "test-key" });
void client.businessSearch({"q": "sample"});
void client.request("trustpilot-business-search", {"q": "sample"});
const streamResponse: Promise<Response> = client.request("trustpilot-business-search", {"q": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("trustpilot-business-search", {"q": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.businessSearch({"q": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("trustpilot-business-search", {"q": "sample", "country": "sample", "page": 1, "page_size": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("trustpilot-business-search", {"q": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("trustpilot-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.businessSearch();
