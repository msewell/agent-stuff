# Backend Error Messages Guide — Part 2: Error Codes, Messages, Validation, and Retryability

_Adapted from the source gist and reorganized for progressive disclosure in the skill._

## Table of Contents

- [5. Stable, machine-readable error codes](#5-stable-machine-readable-error-codes)
- [6. Writing the human-readable message](#6-writing-the-human-readable-message)
- [7. Field-level and validation errors](#7-field-level-and-validation-errors)
- [8. Error taxonomy: transient vs. permanent](#8-error-taxonomy-transient-vs-permanent)

---
## 5. Stable, machine-readable error codes

Status codes are too coarse. Human strings are too fragile (they change with copy edits; they're localized). You need a third identifier: a **stable, namespaced, machine-readable error code** that clients can branch on without parsing English.

### Naming conventions

- **Namespace by domain.** `billing.card_declined`, `auth.token_expired`, `validation.email.invalid_format`. Dots or underscores are fine; pick one and stick with it.
- **`snake_case` or `SCREAMING_SNAKE_CASE`.** Not `camelCase`, not `kebab-case`. Codes are identifiers, not URLs.
- **Verb-object or noun-adjective.** `card_declined`, `token_expired`, `quota_exhausted`. Avoid generic words like `error` or `fail` in the code itself — that's what the field _is_.
- **Stable forever.** Once a code is published, renaming it is a breaking change. Add new codes; never rename.
- **Specific, not generic.** `user_not_found` is better than `not_found`. Callers frequently need to distinguish `user_not_found` from `organization_not_found`.

### Good vs. bad

| Good                                  | Bad                          | Why                                                                                  |
| ------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------ |
| `billing.card_declined`               | `card error`                 | Machine-parseable, namespaced, specific                                              |
| `auth.token_expired`                  | `unauthorized`               | Distinguishes expired-token from wrong-token without leaking _which_                 |
| `validation.email.invalid_format`     | `VALIDATION`                 | Identifies the field, the kind of violation                                          |
| `rate_limit.exceeded`                 | `429`                        | The status code isn't the error code                                                 |
| `inventory.item.out_of_stock`         | `out of stock`               | Snake case, namespaced                                                               |

### Layering: status + code + type

```text
status 429   ─────┐
code   rate_limit.per_user_exceeded  ─────┐
type   https://api.example.com/errors/rate-limit-per-user
title  "Rate limit exceeded"
detail "You may make at most 100 requests per minute; got 143."
retry_after_ms 24000
```

The status code classifies the _category_. The code classifies the _specific problem_. The type gives a URL where developers can read more. All three are stable; all three are part of your API contract.

### A note on `ErrorInfo` (Google AIP-193)

If you ship gRPC or care about interop with Google-style tooling, also emit an `ErrorInfo` payload inside `details`:

```text
ErrorInfo {
  reason:   "CARD_DECLINED"          // ≈ your error code, SCREAMING_SNAKE_CASE
  domain:   "billing.example.com"     // who owns this error
  metadata: {
    "last4":        "4242",
    "decline_code": "insufficient_funds"
  }
}
```

`ErrorInfo.reason` is the stable identifier; `domain` scopes it; `metadata` carries any dynamic values that appeared in the human message. AIP-193 is explicit: **every dynamic value in the message must also appear in `metadata`**, so clients don't have to parse English to extract them.

---

## 6. Writing the human-readable message

Jakob Nielsen's usability heuristic #9 — "Help users recognize, diagnose, and recover from errors" — applies to API error copy too. An error message should follow these rules:

### The four writing principles

1. **Describe what happened, in the user's terms.** "Card declined" not "Payment processor returned ISO-8583 code 05."
2. **Explain what to do next.** “Use a different card or contact your bank” for a confirmed decline. If the charge may already have gone through, say so and direct the caller to check its status, not to submit another payment.
3. **Don't blame the user.** "Invalid email" is fine; "You entered a bad email" is not.
4. **Be specific but concise.** A single sentence per slot (`title`, `detail`) is usually enough. Reserve depth for the linked documentation.

### Voice and style

- **Reading level ≈ 7th–8th grade** (Flesch–Kincaid). Aim for active voice, short sentences, no jargon.
- **Preserve the caller's input when echoing.** If you reject `quantity = -3`, include `-3` in the detail so the client can match the error to the offending field. But never echo secrets, tokens, or PII that the client might not want logged.
- **No system-speak.** Avoid "null", "undefined", "exception", "handler", "middleware", "transaction rolled back".
- **Titles are stable; details are specific.** `title` ("Validation failed") should be identical for every validation failure. `detail` changes with each occurrence.
- **Localize detail, stabilize code.** If you localize, localize the human `title`/`detail`; keep the machine `code` ASCII and unchanged. Use `Content-Language` or a `locale` extension.

### Good vs. bad messages

| Bad                             | Good                                                                          |
| ------------------------------- | ----------------------------------------------------------------------------- |
| "Something went wrong."         | "We couldn’t confirm your payment. Check its status before trying again."    |
| "Error."                        | "Your session expired. Sign in again to continue."                            |
| "Invalid input."                | "`quantity` must be between 1 and 100; got 143."                              |
| "Access denied."                | "You don't have permission to edit this project."                             |
| "500 Internal Server Error"     | "We hit an unexpected problem. Our team has been notified. Ref: 7f3c…"        |
| "NullPointerException at …"     | (never shown to clients — that goes in the log only)                          |

### The "fix-it" test

Before shipping any error, ask: **if I were the developer or user who received this, would I know what to do next?** If the answer is "no" or "open a support ticket", rewrite.

Choose the next action that the evidence supports:

1. **Fix your request** — include enough detail that the fix is unambiguous.
2. **Retry when safe** — say how long to wait and what must remain unchanged.
3. **Check the operation’s status** — if a write may already have applied, do not ask the caller to submit it again.
4. **Contact support** — only when nothing else works, and always include the `trace_id`.

---

## 7. Field-level and validation errors

Validation is where bad error design hurts the most. A request with 5 bad fields that returns only the first error forces 5 round trips. Don't do that.

### Rules

- **Return _all_ failing fields in one response.** It's a nicer dev experience and cheaper for your server.
- **Identify the field with a JSON Pointer** (`#/items/0/quantity`), not a free-form string. Pointers are machine-parseable and survive nested structures.
- **Each field error gets its own code.** `validation.email.invalid_format` is different from `validation.email.disposable_not_allowed`.
- **Include the constraint that failed**, when available: `{ "min": 1, "max": 100 }`.
- **Distinguish field errors from global errors.** A missing required field is a field error; "request signature doesn't match" is a global error.

### Shape

```json
{
  "type":   "https://api.example.com/errors/validation-failed",
  "title":  "Validation failed",
  "status": 422,
  "code":   "validation.failed",
  "detail": "The request contains 2 validation errors.",
  "trace_id": "7f3c…",
  "errors": [
    {
      "pointer": "#/email",
      "code":    "validation.email.invalid_format",
      "message": "Must be a valid email address.",
      "value":   "a@@b.com"
    },
    {
      "pointer":    "#/items/0/quantity",
      "code":       "validation.quantity.out_of_range",
      "message":    "Must be between 1 and 100.",
      "value":      143,
      "constraint": { "min": 1, "max": 100 }
    }
  ]
}
```

### Special cases

- **Multiple errors on the same field.** Allow it. Return both, distinguished by `code`.
- **Cross-field validation.** Use a pointer that points to the common ancestor (`#/address`) and a code like `validation.address.zip_city_mismatch`.
- **Schema-level errors** (e.g. JSON Schema `additionalProperties` violations). Point to the offending key and use a code like `validation.unknown_field`.

### Pseudocode: collecting field errors

```text
errors = []
if not isEmail(req.email):
    errors.append(fieldError("#/email", "validation.email.invalid_format",
                             "Must be a valid email address.", req.email))
if not (1 <= req.quantity <= 100):
    errors.append(fieldError("#/quantity", "validation.quantity.out_of_range",
                             "Must be between 1 and 100.", req.quantity,
                             constraint={ min: 1, max: 100 }))
if errors.length > 0:
    throw ValidationError(errors)   # single throw, all errors captured
```

Don't short-circuit at the first failure. Collect; then throw.

---

## 8. Error taxonomy: transient vs. permanent

Classify the failure and the operation’s effect separately. A short-lived outage can still leave a write’s outcome unknown.

| Situation | Example | Safe next action |
| --- | --- | --- |
| Request rejected | `validation.email.invalid_format` | Correct the input; do not retry unchanged. |
| Transient failure before execution | `service.unavailable` with confirmed nonapplication | Retry within the budget with backoff and jitter. |
| Version conflict | `conflict.version_mismatch` | Read current state. Recompute only if the operation is still valid and preserves the original intent; otherwise require a new decision. Do not retry the stale request. |
| Throttled | `rate_limit.per_user_exceeded` | Respect `Retry-After` if retry is otherwise safe; a hint does not resolve an earlier attempt. |
| Write outcome unknown | `billing.charge_outcome_unknown` after a processor timeout | Check the original operation’s status or escalate. Do not resubmit unless safe replay is verified. |

### Signalling retryability to clients

You have three tools:

1. **Status codes hint at failure class.** A `504`, gRPC `DEADLINE_EXCEEDED`, or transport timeout does not say whether a mutation applied.
2. **`is_transient` describes the failure.** It does not authorize replay. Use a distinct documented code for an unknown outcome so clients can check status without parsing prose.
3. **`Retry-After` (HTTP) or `RetryInfo` (gRPC) gives a minimum wait for a permitted retry.** It does not prove nonapplication. Prefer seconds for HTTP; use `google.protobuf.Duration` for gRPC.

### The client-side retry contract

Document this contract _once_, publicly, and link it from your docs:

> **Example retry contract.** Retry only transient failures, with proof that earlier attempts did not apply and cannot still apply, or with verified safe replay. A protected replay uses the original identity, payload, and preconditions. For deduplication, verify scope and that the replay will be processed within retention, including queue delay. If the effect remains unknown and replay is unproven, check status or escalate. Use exponential backoff with jitter and a shared attempt budget. Treat `Retry-After` as a minimum wait; skip the retry if the budget or deadline cannot accommodate it.

### Pseudocode: a client's error classifier

```text
function mayRetry(operation, response, attemptHistory):
    if not isTransientUnderContract(operation, response):
        return false
    return provenNoEffectAndNoPendingAttempt(attemptHistory)
        or verifiedSafeReplay(operation, attemptHistory)

# Call only after mayRetry; a timing hint never grants permission to resend.
function retryDelay(resp, retryIndex, attemptsLeft, timeLeft, minAttemptTime):
    if attemptsLeft <= 0:
        return DO_NOT_RETRY
    base = min(100ms * 2 ** retryIndex, 30s)  # retryIndex starts at zero
    backoff = base * uniform(0.8, 1.2)
    # Accept delay-seconds or an HTTP date; ignore an invalid or missing value.
    serverDelay = parseRetryAfter(resp.headers["Retry-After"]) ?? 0s
    delay = max(backoff, serverDelay)
    if delay + minAttemptTime > timeLeft:
        return DO_NOT_RETRY
    return delay
```

### Special cases for retry classification

- **502 vs 504 vs 503.** These encode _where_ the failure is. `502` = upstream returned garbage; `504` = upstream timed out; `503` = we're knowingly degraded. Keep them distinct so dashboards can split failure domains.
- **429 without `Retry-After` is user-hostile.** Always include the header.
- **Check the operation’s actual guarantees.** A verb, key header, or precondition alone is not proof of safe replay.
- **Retry budgets.** Even transient errors shouldn't be retried infinitely. Document a retry-budget limit in your client SDK and in your server's rate limiter so both sides agree on the ceiling.

---
