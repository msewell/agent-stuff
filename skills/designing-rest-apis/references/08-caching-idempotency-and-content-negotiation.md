## Table of Contents

- [Caching](#16-caching)
- [Idempotency](#17-idempotency)
- [Content Negotiation](#18-content-negotiation)

## 16. Caching

### Cache-Control

```
# Immutable asset (versioned URL)
Cache-Control: public, max-age=31536000, immutable

# Frequently changing data — cache briefly, revalidate
Cache-Control: private, max-age=60

# Never cache (sensitive data)
Cache-Control: no-store
```

| Directive | Meaning |
|-----------|---------|
| `public` | Any cache (CDN, proxy) may store the response |
| `private` | Only the end client may cache (used when response contains user-specific data) |
| `max-age=N` | Fresh for N seconds without revalidation |
| `s-maxage=N` | Overrides `max-age` for shared caches (CDN/proxy) |
| `no-cache` | Cache may store but must revalidate before every use |
| `no-store` | Never store the response anywhere |
| `immutable` | Response will never change — no revalidation needed |

### ETags and conditional requests

ETags act as a "fingerprint" for a resource version. Combine with `Cache-Control` for
efficient revalidation:

```
# First request
GET /products/42

HTTP/1.1 200 OK
ETag: "a1b2c3d4"
Cache-Control: private, max-age=300

{ "id": 42, "name": "Widget", "price": 9.99 }
```

```
# Subsequent request (after max-age expires) — conditional
GET /products/42
If-None-Match: "a1b2c3d4"

HTTP/1.1 304 Not Modified
ETag: "a1b2c3d4"
```

The `304` response has no body, saving bandwidth and server processing.

### Optimistic concurrency with ETags

Use `If-Match` to prevent lost updates:

```
PUT /products/42
If-Match: "a1b2c3d4"
Content-Type: application/json

{ "id": 42, "name": "Widget", "price": 12.99 }
```

If the resource has been modified since the ETag was issued:

```
HTTP/1.1 412 Precondition Failed
```

This prevents silent overwrites only if the server atomically enforces the version precondition with the mutation. Re-read and evaluate the conflict; do not retry an old edit by substituting the latest ETag.

### Caching strategy by resource type

| Resource type | Strategy |
|---------------|----------|
| Static config / reference data | `public, max-age=86400` + ETag |
| User-specific data | `private, max-age=60` + ETag |
| Real-time data (prices, inventory) | `no-cache` + ETag (revalidate every time) |
| Sensitive data (tokens, PII) | `no-store` |

---

## 17. Idempotency

### Why it matters

Networks are unreliable. Clients *will* retry requests. Without idempotency
guarantees, retries can create duplicate records, double charges, or inconsistent
state.

### HTTP method idempotency

GET, PUT, and DELETE are idempotent by specification: repeating the same request has the same intended effect. That does not protect a write from intervening edits or prove an earlier attempt’s outcome. POST and PATCH are not idempotent by default.

### Idempotency keys (for POST and non-idempotent operations)

The client generates a unique key (UUID v4) per logical operation and sends it in a
header:

```
POST /payments
Idempotency-Key: 550e8400-e29b-41d4-a716-446655440000
Content-Type: application/json

{
  "amount": 5000,
  "currency": "usd",
  "customer_id": "cust_123"
}
```

**Server behavior:**

1. **First request:** Atomically claim the key in the authorized operation scope before executing. Bind it to a fingerprint of the target, payload, and preconditions.
2. **Duplicate (same key and fingerprint):** Never start the effect again. Return its recorded outcome, or report pending/unknown and how to check status.
3. **Key reuse with a different fingerprint:** Reject it (for example, with `422 Unprocessable Content`).

### Implementation best practices

| Practice | Rationale |
|----------|-----------|
| Commit a local mutation and its outcome record atomically | A crash after the mutation must not leave the key looking unused. |
| Keep a durable in-flight or unknown record for external effects | A local transaction cannot cover the external effect. Reconcile by operation identity rather than executing again. |
| Treat response caching separately from effect tracking | A `500` or lost reply can follow an applied mutation. Drop or omit a response body if needed, but retain the claim and effect state. |
| Document retention, scope, and behavior after expiry | Bound retention using the supported processing and recovery horizon. Do not treat expiry as evidence that an earlier attempt did not apply. |

Clients should keep the original key, payload, and preconditions on a permitted replay. If an unknown outcome is not covered by verified replay protection, check status or escalate. A different key must not be used to retry an unresolved intent.

---

## 18. Content Negotiation

### Request format

Clients specify desired format via the `Accept` header:

```
GET /users/42
Accept: application/json
```

The server responds with the matching format and declares it:

```
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
```

If the server cannot produce the requested format:

```
HTTP/1.1 406 Not Acceptable
```

### Compression

Support content encoding to reduce payload size:

```
GET /users
Accept-Encoding: br, gzip

HTTP/1.1 200 OK
Content-Encoding: br
```

**Prefer Brotli (`br`)** over gzip when clients support it — Brotli achieves 15–25%
better compression ratios for JSON payloads.

### Language and locale

```
GET /products/42
Accept-Language: fr-FR, en;q=0.5
```

Use the `Content-Language` response header to confirm the language served.

---

