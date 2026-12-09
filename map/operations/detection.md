<!-- Generated file — do not edit; regenerated with the SDK. -->

# Detection — operations

Accessor: `client.detection` · Source: `sapling/apis/detection.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.detection.sapling_ai_detect

- **Route**: `POST /api/v1/aidetect`
- **Auth**: `bearer_auth` OR `oauth2`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_ai_detect(body: ApiV1AidetectRequestSaplingAiDetect | ApiV1AidetectRequestSaplingAiDetectDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1AidetectResponse`
- **Returns (raw)**: `ApiResult[ApiV1AidetectResponse, SaplingAiDetectErrorBody]`
- **Error**: `SaplingAiDetectErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 500, 503] · `PaymentRequired1` [402] · `PayloadTooLarge1` [413] · `RateLimited1` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1AidetectRequestSaplingAiDetect` | `sapling/models/unions/api_v1_aidetect_request_sapling_ai_detect.py` |
| `ApiV1AidetectRequestSaplingAiDetectDict` | `sapling/models/unions/api_v1_aidetect_request_sapling_ai_detect.py` |
| `ApiV1AidetectResponse` | `sapling/models/api_v1_aidetect_response.py` |
| `SaplingAiDetectErrorBody` | `sapling/errors/sapling_ai_detect_error.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |
| `PayloadTooLarge1` | `sapling/models/payload_too_large1.py` |
| `RateLimited1` | `sapling/models/rate_limited1.py` |

### client.detection.sapling_ai_detect_url

- **Route**: `POST /api/v1/url-aidetect`
- **Auth**: `bearer_auth` OR `oauth2`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_ai_detect_url(body: ApiV1UrlAidetectRequest | ApiV1UrlAidetectRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1UrlAidetectResponse`
- **Returns (raw)**: `ApiResult[ApiV1UrlAidetectResponse, SaplingAiDetectUrlErrorBody]`
- **Error**: `SaplingAiDetectUrlErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 422, 500, 502, 503] · `PaymentRequired1` [402] · `PayloadTooLarge1` [413] · `RateLimited1` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1UrlAidetectRequest` | `sapling/models/api_v1_url_aidetect_request.py` |
| `ApiV1UrlAidetectRequestDict` | `sapling/models/api_v1_url_aidetect_request.py` |
| `ApiV1UrlAidetectResponse` | `sapling/models/api_v1_url_aidetect_response.py` |
| `SaplingAiDetectUrlErrorBody` | `sapling/errors/sapling_ai_detect_url_error.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |
| `PayloadTooLarge1` | `sapling/models/payload_too_large1.py` |
| `RateLimited1` | `sapling/models/rate_limited1.py` |

### client.detection.sapling_aidetect_docx

- **Route**: `POST /api/v1/docx-aidetect`
- **Auth**: `bearer_auth`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_aidetect_docx(file: FileInput, *, return_usage_query: bool | None = False, key: str | None = None, json_params: FileInput | None = None, return_usage: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file`
- **Params**: `return_usage_query` — query `return_usageQuery` · `key` — query · `file` — multipart file · `json_params` — multipart file `jsonParams` · `return_usage` — multipart field
- **Returns (parsed)**: `ApiV1DocxAidetectResponse`
- **Returns (raw)**: `ApiResult[ApiV1DocxAidetectResponse, SaplingAidetectDocxErrorBody]`
- **Error**: `SaplingAidetectDocxErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV1FileExtract413Error1` [400, 413] · `Error` [401, 403, 429, 500] · `PaymentRequired1` [402] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1DocxAidetectResponse` | `sapling/models/api_v1_docx_aidetect_response.py` |
| `SaplingAidetectDocxErrorBody` | `sapling/errors/sapling_aidetect_docx_error.py` |
| `ApiV1FileExtract413Error1` | `sapling/models/api_v1_file_extract413_error1.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |

### client.detection.sapling_aidetect_file

- **Route**: `POST /api/v1/file-aidetect`
- **Auth**: `bearer_auth`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_aidetect_file(file: FileInput, *, return_usage_query: bool | None = False, key: str | None = None, json_params: FileInput | None = None, return_usage: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file`
- **Params**: `return_usage_query` — query `return_usageQuery` · `key` — query · `file` — multipart file · `json_params` — multipart file `jsonParams` · `return_usage` — multipart field
- **Returns (parsed)**: `ApiV1FileAidetectResponse`
- **Returns (raw)**: `ApiResult[ApiV1FileAidetectResponse, SaplingAidetectFileErrorBody]`
- **Error**: `SaplingAidetectFileErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV1FileExtract413Error1` [400, 413] · `Error` [401, 403, 429, 500] · `PaymentRequired1` [402] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1FileAidetectResponse` | `sapling/models/api_v1_file_aidetect_response.py` |
| `SaplingAidetectFileErrorBody` | `sapling/errors/sapling_aidetect_file_error.py` |
| `ApiV1FileExtract413Error1` | `sapling/models/api_v1_file_extract413_error1.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |

### client.detection.sapling_aidetect_pdf

- **Route**: `POST /api/v1/pdf-aidetect`
- **Auth**: `bearer_auth`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_aidetect_pdf(file: FileInput, *, return_usage_query: bool | None = False, key: str | None = None, json_params: FileInput | None = None, return_usage: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file`
- **Params**: `return_usage_query` — query `return_usageQuery` · `key` — query · `file` — multipart file · `json_params` — multipart file `jsonParams` · `return_usage` — multipart field
- **Returns (parsed)**: `ApiV1PdfAidetectResponse`
- **Returns (raw)**: `ApiResult[ApiV1PdfAidetectResponse, SaplingAidetectPdfErrorBody]`
- **Error**: `SaplingAidetectPdfErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV1FileExtract413Error1` [400, 413] · `Error` [401, 403, 429, 500] · `PaymentRequired1` [402] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1PdfAidetectResponse` | `sapling/models/api_v1_pdf_aidetect_response.py` |
| `SaplingAidetectPdfErrorBody` | `sapling/errors/sapling_aidetect_pdf_error.py` |
| `ApiV1FileExtract413Error1` | `sapling/models/api_v1_file_extract413_error1.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |

### client.detection.sapling_detect_language

- **Route**: `POST /api/v1/langdetect`
- **Auth**: `bearer_auth` OR `oauth2`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_detect_language(body: ApiV1LangdetectRequestSaplingDetectLanguage | ApiV1LangdetectRequestSaplingDetectLanguageDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1ClassifyResponse`
- **Returns (raw)**: `ApiResult[ApiV1ClassifyResponse, SaplingDetectLanguageErrorBody]`
- **Error**: `SaplingDetectLanguageErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 500, 503] · `PaymentRequired1` [402] · `RateLimited1` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1LangdetectRequestSaplingDetectLanguage` | `sapling/models/unions/api_v1_langdetect_request_sapling_detect_language.py` |
| `ApiV1LangdetectRequestSaplingDetectLanguageDict` | `sapling/models/unions/api_v1_langdetect_request_sapling_detect_language.py` |
| `ApiV1ClassifyResponse` | `sapling/models/api_v1_classify_response.py` |
| `SaplingDetectLanguageErrorBody` | `sapling/errors/sapling_detect_language_error.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |
| `RateLimited1` | `sapling/models/rate_limited1.py` |

### client.detection.sapling_detect_pii

- **Route**: `POST /api/v1/pii`
- **Auth**: `bearer_auth` OR `oauth2`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_detect_pii(body: ApiV1PiiRequest | ApiV1PiiRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1SentimentResponse`
- **Returns (raw)**: `ApiResult[ApiV1SentimentResponse, SaplingDetectPiiErrorBody]`
- **Error**: `SaplingDetectPiiErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 500, 502, 503] · `PaymentRequired1` [402] · `PayloadTooLarge1` [413] · `RateLimited1` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1PiiRequest` | `sapling/models/api_v1_pii_request.py` |
| `ApiV1PiiRequestDict` | `sapling/models/api_v1_pii_request.py` |
| `ApiV1SentimentResponse` | `sapling/models/api_v1_sentiment_response.py` |
| `SaplingDetectPiiErrorBody` | `sapling/errors/sapling_detect_pii_error.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |
| `PayloadTooLarge1` | `sapling/models/payload_too_large1.py` |
| `RateLimited1` | `sapling/models/rate_limited1.py` |

### client.detection.sapling_ner

- **Route**: `POST /api/v1/ner`
- **Auth**: `bearer_auth` OR `oauth2`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_ner(body: ApiV1NerRequestSaplingNer | ApiV1NerRequestSaplingNerDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1ClassifyResponse`
- **Returns (raw)**: `ApiResult[ApiV1ClassifyResponse, SaplingNerErrorBody]`
- **Error**: `SaplingNerErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 500, 502, 503] · `PaymentRequired1` [402] · `PayloadTooLarge1` [413] · `RateLimited1` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1NerRequestSaplingNer` | `sapling/models/unions/api_v1_ner_request_sapling_ner.py` |
| `ApiV1NerRequestSaplingNerDict` | `sapling/models/unions/api_v1_ner_request_sapling_ner.py` |
| `ApiV1ClassifyResponse` | `sapling/models/api_v1_classify_response.py` |
| `SaplingNerErrorBody` | `sapling/errors/sapling_ner_error.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |
| `PayloadTooLarge1` | `sapling/models/payload_too_large1.py` |
| `RateLimited1` | `sapling/models/rate_limited1.py` |

### client.detection.sapling_profanity

- **Route**: `POST /api/v1/profanity`
- **Auth**: `bearer_auth`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_profanity(body: ApiV1SentimentRequest | ApiV1SentimentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1ProfanityResponse`
- **Returns (raw)**: `ApiResult[ApiV1ProfanityResponse, SaplingProfanityErrorBody]`
- **Error**: `SaplingProfanityErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 500] · `PaymentRequired1` [402] · `RateLimited1` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1SentimentRequest` | `sapling/models/api_v1_sentiment_request.py` |
| `ApiV1SentimentRequestDict` | `sapling/models/api_v1_sentiment_request.py` |
| `ApiV1ProfanityResponse` | `sapling/models/api_v1_profanity_response.py` |
| `SaplingProfanityErrorBody` | `sapling/errors/sapling_profanity_error.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |
| `RateLimited1` | `sapling/models/rate_limited1.py` |

### client.detection.sapling_safety

- **Route**: `POST /api/v1/safety`
- **Auth**: `bearer_auth` OR `oauth2`, optional — sent without a credential when none is configured
- **Signature**: `def sapling_safety(body: ApiV1SafetyRequestSaplingSafety | ApiV1SafetyRequestSaplingSafetyDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV1ClassifyResponse`
- **Returns (raw)**: `ApiResult[ApiV1ClassifyResponse, SaplingSafetyErrorBody]`
- **Error**: `SaplingSafetyErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 500, 503] · `PaymentRequired1` [402] · `PayloadTooLarge1` [413] · `RateLimited1` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1SafetyRequestSaplingSafety` | `sapling/models/unions/api_v1_safety_request_sapling_safety.py` |
| `ApiV1SafetyRequestSaplingSafetyDict` | `sapling/models/unions/api_v1_safety_request_sapling_safety.py` |
| `ApiV1ClassifyResponse` | `sapling/models/api_v1_classify_response.py` |
| `SaplingSafetyErrorBody` | `sapling/errors/sapling_safety_error.py` |
| `Error` | `sapling/models/error.py` |
| `PaymentRequired1` | `sapling/models/payment_required1.py` |
| `PayloadTooLarge1` | `sapling/models/payload_too_large1.py` |
| `RateLimited1` | `sapling/models/rate_limited1.py` |

