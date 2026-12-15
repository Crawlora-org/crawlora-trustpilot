require "json"
require "net/http"
require "uri"

module Crawlora
  module Trustpilot
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"trustpilot-business": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business", "method": "GET", "params": [{"description": "Trustpilot business slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "openai.com"}], "path": "/trustpilot/business/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "trustpilot-business-latest-reviews": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-latest-reviews", "method": "GET", "params": [{"description": "Trustpilot business slug (the business domain)", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "wise.com"}, {"description": "Comma-separated star ratings from 1 to 5", "in": "query", "name": "stars", "type": "string", "x-example": "1,2"}, {"description": "Comma-separated two-letter lowercase ISO 639-1 review languages", "in": "query", "name": "language", "type": "string", "x-example": "en,de"}, {"default": 20, "description": "Number of newest reviews, 1 to 100", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/trustpilot/business/{slug}/latest-reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "stars", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "trustpilot-business-related": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-related", "method": "GET", "params": [{"description": "Trustpilot business slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "openai.com"}], "path": "/trustpilot/business/{slug}/related", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "trustpilot-business-reviews": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-reviews", "method": "GET", "params": [{"description": "Trustpilot business slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "openai.com"}, {"description": "1-based page number; defaults to 1, maximum 10", "in": "query", "maximum": 10, "minimum": 1, "name": "page", "type": "integer", "x-example": 1}, {"description": "Filter by star rating from 1 to 5", "in": "query", "maximum": 5, "minimum": 1, "name": "stars", "type": "integer", "x-example": 1}, {"description": "Filter to verified reviews", "in": "query", "name": "verified", "type": "boolean"}, {"description": "Filter to reviews with business replies", "in": "query", "name": "replied", "type": "boolean"}, {"description": "Review language code used by Trustpilot", "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "Text search within reviews", "in": "query", "name": "q", "type": "string", "x-example": "refund"}, {"description": "Date range start in YYYY-MM-DD; currently rejected by upstream", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-03-01"}, {"description": "Date range end in YYYY-MM-DD; currently rejected by upstream", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-03-30"}], "path": "/trustpilot/business/{slug}/reviews", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "stars", "type": "integer"}, {"in": "query", "name": "verified", "type": "boolean"}, {"in": "query", "name": "replied", "type": "boolean"}, {"in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}], "security": ["ApiKeyAuth"]}, "trustpilot-business-search": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "openai"}, {"description": "Two-letter country code; defaults to US", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "1-based page number; defaults to 1", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page; defaults to 20, maximum 100", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer", "x-example": 5}], "path": "/trustpilot/business-units/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "trustpilot-business-summary": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-business-summary", "method": "GET", "params": [{"description": "Trustpilot business slug (the business domain)", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "wise.com"}], "path": "/trustpilot/business/{slug}/summary", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "trustpilot-categories": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-categories", "method": "GET", "params": [], "path": "/trustpilot/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "trustpilot-category": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-category", "method": "GET", "params": [{"description": "Trustpilot category slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "software_company"}, {"description": "1-based page number; defaults to 1", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 1}], "path": "/trustpilot/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "trustpilot-category-search": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-category-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "openai"}, {"description": "Two-letter country code; defaults to US", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Locale in ll-CC format; defaults to en-US", "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}, {"description": "Maximum number of categories; defaults to 20", "in": "query", "maximum": 100, "minimum": 1, "name": "size", "type": "integer", "x-example": 3}], "path": "/trustpilot/categories/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "trustpilot-review": {"bodyParam": null, "bodyRequired": false, "id": "trustpilot-review", "method": "GET", "params": [{"description": "Trustpilot review id, 24 hexadecimal characters", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "6b17626857362075e74a7be2"}], "path": "/trustpilot/reviews/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["trustpilot-business", "trustpilot-business-latest-reviews", "trustpilot-business-related", "trustpilot-business-reviews", "trustpilot-business-search", "trustpilot-business-summary", "trustpilot-categories", "trustpilot-category", "trustpilot-category-search", "trustpilot-review"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-trustpilot-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('business_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-business-search', params, response_type: response_type)
      end
      define_method('business') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-business', params, response_type: response_type)
      end
      define_method('business_latest_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-business-latest-reviews', params, response_type: response_type)
      end
      define_method('business_related') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-business-related', params, response_type: response_type)
      end
      define_method('business_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-business-reviews', params, response_type: response_type)
      end
      define_method('business_summary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-business-summary', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-categories', params, response_type: response_type)
      end
      define_method('category_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-category-search', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-category', params, response_type: response_type)
      end
      define_method('review') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('trustpilot-review', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
