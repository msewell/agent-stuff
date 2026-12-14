---
name: designing-system-of-record-write-back
description: Designs a write-back contract for one entity type in one external system of record with other writers. Defines ownership, durable commands, conflict and retry rules, and acceptance scenarios. Use when designing how portal edits, creates, or deletes reach an upstream system, including the write side of bidirectional sync. Not for read-only projections, multi-source fan-out, code review, or release approval.
category: System Architecture
---

# Design system-of-record write-back

Produce a decision-led Markdown contract, not implementation code or a claim that the design is safe to enable. Scope it to one source instance, one entity type, and the operations the user requests. The portal sends requests and reflects what the source last reported; it does not own the source’s state. Do not query or change live systems. If the task spans sources or entity types, ask which slice to design first.

## 1. Set the authority and evidence boundary

- Identify the source, other writers, operations, and binding business promises. For each field or invariant group, name who decides its value, whether the portal can request a change, and which source operation and fields that request can affect. Keep portal-only fields local and source read-only fields out of outbound changes. Separate local command metadata from the wire payload; send only fields the source contract permits. Flag unconfirmed mappings and permissions rather than guessing. Require source-side enforcement of business rules and authorization.
- Label material source guarantees **observed**, **claimed**, or **unknown**, scoped to the operation, environment, and failure tested. A read returning a version token or a current-version success does not demonstrate stale-write rejection. A test double verifies portal behavior, not source guarantees; a sandbox result does not establish production configuration.
- Ask only for a missing fact that would change the design and cannot be handled by stating what stays disabled. For each unverified prerequisite, name the blocked path, the observable condition that would unblock it, and who can verify it. State the condition, not a menu of proposed source features. Keep dispatch, replay, and outcome resolution separate: evidence that permits one path does not permit the others.

## 2. Specify one durable command path

- Turn explicit user requests into commands, never mirror diffs or echoes. Keep confirmed source state, pending intent, and portal-owned data separate. Commit the command and any portal-owned changes from the same save in one local transaction before calling the source. A local outbox does not make the local save and source mutation atomic; surface partial success or block the design if the business requires both to succeed together.
- Store the stable target (local entity key until a create binds the source key), operation, allowlisted changes, base values, version witness, request identity, and actor. The base values and opaque version witness describe the source state the user saw, not the state at dispatch. Persist the in-flight claim before the external call; hold no local transaction across it. If the worker crashes or its claim expires after possible dispatch, the command is **unknown**, not pending again.
- Hold later commands for the same record behind an unresolved command; let unrelated records proceed. When the hold lifts, check the queued command against its **own original witness**. Do not substitute the previous command’s returned version. If stale, use the conflict rule below. Coalesce duplicate create submissions for the same local entity onto the existing command; after success return its source binding instead of dispatching another create.
- Return a truthful status. Local save or broker acknowledgment means recorded or queued, not source-applied. Default to asynchronous command processing; a short synchronous wait, if needed, observes the same command and does not enqueue a fallback copy. Use confirmed source data from the operation response or a re-read to refresh the mirror; do not copy intent into it as fact.

## 3. Decide how each operation is protected

- **Update or delete:** Require an atomic source-side version precondition when the business forbids lost updates or unintended deletes. Enforce it in the supported source mutation alongside business checks and audit; a re-read plus a local lock is not compare-and-set. Default to targeted changes. If only full replacement is supported, leave it disabled unless the contract preserves unchanged and unmapped fields under the same precondition. Do not recreate a deleted record through update or bypass a source procedure’s rules to add a predicate.
- **Conflict:** Compare the base values, requested changes, and current source values. Preserve the user’s input. Default to a new decision with a current witness. Auto-rebase only if policy permits, the first edit is known not to have applied, the changes are disjoint, and no invariant group spans them. Recheck current rules and send only the targeted changes. Exact-revision approval, deletion, and overlapping edits require explicit resolution, not auto-rebase.
- **Create:** Prefer a source-enforced unique **business identity**. For a cross-writer uniqueness gate, use this pass condition: **Two create requests with different request IDs or references for the same business identity, including through different creation channels, cannot create a second record or overwrite the first.** A request idempotency token protects retries of one request and does not satisfy this gate. If the business requires that guarantee and it is unverified, block initial automatic dispatch. Accept local intake without promising upstream completion; use assisted completion only if the source owner’s process meets the same promise.

## 4. Map outcomes to decisions

| Source outcome | Portal decision |
| --- | --- |
| Applied | Confirm from evidence of the intended source effect. Guard mirror updates against older observations; re-read if the response cannot be ordered against confirmed state. |
| Conflict | Preserve the user’s edit and follow the conflict rule above. A failed precondition does not by itself identify what changed. |
| Rejected | Surface a documented business refusal without unchanged retry. Corrected intent is a new command. |
| Retryable | Back off within a budget for a transient failure only with proof of nonapplication or safe replay. A generic 5xx, missing broker ack, or missing dispatch proof is not proof of nonapplication. Do not retry a business refusal or conflict unchanged. |
| Unknown | Persist uncertainty, show “checking,” and block later writes on that record. Seek a correlated source outcome or probe by durable identity. If ambiguous, escalate with the evidence; do not turn timeout into failure or success. |

For **unknown**, choose **no resend** unless the supplied evidence already supports an exception. When replay evidence is missing, state the missing guarantee; omit speculative replay branches, even as test examples. Use these checks to assess evidence, not as options to offer:

| Proposed evidence | What it must rule out |
| --- | --- |
| Current state or version still equals the base; search is empty | The first attempt may still be executing or waiting in a queue. Only authoritative evidence that it did not apply **and cannot still apply** permits resending on this basis. A point-in-time read does not establish finality. |
| Replay is sent within a deduplication window | An unbounded queue can deliver it after expiry. Require proof the replay will **process** inside the verified scope and window. Do not invent a safe time margin. Dedup need not return the original result. |
| The source rejects a stale version | The first operation might not advance the version, or a stale attempt might still have side effects. Prove atomic check-and-advance to a non-reused version and no side effects on failure, or do not rely on the witness for replay safety. |

Use the original identity, payload, and witness on safe replay. A new rejection on replay does not settle the earlier outcome. Resolve from a uniquely correlated, authoritative result, not a matching field value or nearby audit timestamp. A mismatch may follow an applied command and a later edit. Let a late correlated reply resolve only the original command, without replacing newer confirmed state or rewriting the witness of queued commands. Never use a fresh key or witness to bypass an unresolved attempt.

## 5. Deliver and check the contract

Use four short sections: **Decision and open gates**, **Field ownership and mapping**, **Command and outcomes**, **Acceptance scenarios**. Include only details that change a decision or test. Do not invent SLOs, retry limits, or approvals. Mark checks not run as proposed. Return the contract without commentary about the skill.

For each scenario, give the starting state, stimulus, expected source effect, and visible portal outcome. Cover success once dispatch prerequisites are verified, an out-of-scope field, a concurrent source edit for update/delete, and a lost outcome. If relying on replay protection, test a covered replay and one that might process after expiry. If replay is blocked, assert that the portal sends nothing even after prolonged uncertainty; do not prescribe a speculative replay or predict its source effect. Use a test double for crash and ordering; propose authorized source-side checks for source guarantees.

Before returning, trace the same gates through the decision, outcome rules, and scenarios. If a check fails or evidence is missing, narrow the contract or keep that path disabled. For a lost outcome, play both histories: the write already applied, or it is still pending. If they cannot be distinguished and replay is unproven, both stay unknown with no resend.

**Example — late reply releases a hold, not a witness.** Two priority edits were made against version 7. The first reply arrives late and confirms version 8. Resolve the first command and release the hold on the second. Its witness is still 7. The source must not apply it at version 8 without a fresh decision; the portal preserves the edit and displays a conflict.

**Example — replay-safe is not duplicate-free.** A portal and a batch loader submit the same legal supplier with different request tokens. A service that deduplicates each token can still create two suppliers. Leave automatic dispatch blocked until the source enforces uniqueness across both creation channels.
