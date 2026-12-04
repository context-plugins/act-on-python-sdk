<!-- Generated file — do not edit; regenerated with the SDK. -->

# Subscription — operations

Accessor: `client.subscription` · Source: `act_on/apis/subscription.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.subscription.get_subscription_categories

- **Route**: `GET /api/1/subscription/category`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_subscription_categories(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.subscription.get_subscription_opt_outs_by_category

- **Route**: `GET /api/1/subscription/optout`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_subscription_opt_outs_by_category(*, category: str | None = None, count: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `category` — query · `count` — query · `offset` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.subscription.set_multiple_subscriptions_by_email_address

- **Route**: `PUT /api/1/subscription/setcategories`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def set_multiple_subscriptions_by_email_address(*, body: Api1SubscriptionSetcategoriesRequest | Api1SubscriptionSetcategoriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1SubscriptionSetcategoriesRequest` | `act_on/models/api1_subscription_setcategories_request.py` |
| `Api1SubscriptionSetcategoriesRequestDict` | `act_on/models/api1_subscription_setcategories_request.py` |

### client.subscription.update_subscription_by_email

- **Route**: `PUT /api/1/subscription/optout`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_subscription_by_email(*, body: Api1SubscriptionOptoutRequest | Api1SubscriptionOptoutRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1SubscriptionOptoutRequest` | `act_on/models/api1_subscription_optout_request.py` |
| `Api1SubscriptionOptoutRequestDict` | `act_on/models/api1_subscription_optout_request.py` |

