import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class TrustpilotClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessSearch(params: OperationParamsMap["trustpilot-business-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  business(params: OperationParamsMap["trustpilot-business"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessLatestReviews(params: OperationParamsMap["trustpilot-business-latest-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessRelated(params: OperationParamsMap["trustpilot-business-related"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessReviews(params: OperationParamsMap["trustpilot-business-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessSummary(params: OperationParamsMap["trustpilot-business-summary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["trustpilot-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categorySearch(params: OperationParamsMap["trustpilot-category-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["trustpilot-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  review(params: OperationParamsMap["trustpilot-review"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessSearch(params: OperationParamsMap["trustpilot-business-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  business(params: OperationParamsMap["trustpilot-business"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessLatestReviews(params: OperationParamsMap["trustpilot-business-latest-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessRelated(params: OperationParamsMap["trustpilot-business-related"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessReviews(params: OperationParamsMap["trustpilot-business-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessSummary(params: OperationParamsMap["trustpilot-business-summary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["trustpilot-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categorySearch(params: OperationParamsMap["trustpilot-category-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["trustpilot-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  review(params: OperationParamsMap["trustpilot-review"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  businessSearch(...args: OperationRequestArgs<"trustpilot-business-search">): Promise<OperationResponseMap["trustpilot-business-search"]>;
  business(...args: OperationRequestArgs<"trustpilot-business">): Promise<OperationResponseMap["trustpilot-business"]>;
  businessLatestReviews(...args: OperationRequestArgs<"trustpilot-business-latest-reviews">): Promise<OperationResponseMap["trustpilot-business-latest-reviews"]>;
  businessRelated(...args: OperationRequestArgs<"trustpilot-business-related">): Promise<OperationResponseMap["trustpilot-business-related"]>;
  businessReviews(...args: OperationRequestArgs<"trustpilot-business-reviews">): Promise<OperationResponseMap["trustpilot-business-reviews"]>;
  businessSummary(...args: OperationRequestArgs<"trustpilot-business-summary">): Promise<OperationResponseMap["trustpilot-business-summary"]>;
  categories(...args: OperationRequestArgs<"trustpilot-categories">): Promise<OperationResponseMap["trustpilot-categories"]>;
  categorySearch(...args: OperationRequestArgs<"trustpilot-category-search">): Promise<OperationResponseMap["trustpilot-category-search"]>;
  category(...args: OperationRequestArgs<"trustpilot-category">): Promise<OperationResponseMap["trustpilot-category"]>;
  review(...args: OperationRequestArgs<"trustpilot-review">): Promise<OperationResponseMap["trustpilot-review"]>;
}
export { TrustpilotClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default TrustpilotClient;
