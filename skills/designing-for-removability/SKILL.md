---
name: designing-for-removability
description: Designs software features to be removable and reviews architecture proposals or code changes for deletability. Rehearses the future removal of one behavior to recommend feature boundaries, dependency direction, explicit wiring, and lifecycle ownership. Use when designing for removability, sketching a future removal diff, or reviewing whether an optional feature can be removed without breaking surviving behavior. Not for executing a retirement or general pull request review.
category: Modular Design
---

# Designing for removability

Ask one question throughout: **If we stopped offering this behavior, what would we have to change, and what would still have to work?** Apply the removal test to the proposal or to the diff and its surrounding code and configuration. Keep the removal hypothetical. Inspect and recommend; do not edit the implementation, write a report file, post a review, or change deployed state.

## Run the removal test

1. **Name what goes and what stays.** Choose one behavior the team might realistically retire and identify its owner. Describe the surviving contracts in observable terms (for example, on-demand downloads still enforce tenant scope and return the same CSV). If no implementation exists, work from the proposed responsibilities. If the choice of behavior or surviving contract would change the recommendation and cannot be inferred, ask a focused question.
2. **Trace from entry points to dependencies.** Draw arrows `caller → capability it needs to work`. Inspect beyond imports: check relevant route and job registrations, deployment manifests, flag keys, published clients, event subscriptions, and data readers or writers. In a review, follow the feature’s wiring outside the changed files where available. Separate assets exclusive to the feature, capabilities shared by surviving behaviors, and dependencies from survivors into the feature. Resolve the last kind first; the feature’s own use of a stable capability is not a reason to delete that capability. Mark evidence as observed in the supplied material, proposed, or unverified. Missing references are not proof of no runtime callers.
3. **Sketch the smallest removal diff.** Name the registrations, implementation, and dedicated assets that could go, plus any required edits to surviving code. Use those edits to improve the design: keep feature-specific orchestration in one owned slice, wire entry points at named composition points, and point dependencies from the feature toward stable capabilities. Share durable rules through a narrow, owned contract; keep workflows local if they change for different reasons. Don’t duplicate required policy or split a real transactional invariant for a smaller diff. Prefer a module boundary unless independent deployment or isolation is needed.
4. **Find what outlives the code.** For relevant assets and contracts, identify who owns them and whether to migrate, drain, retain, or remove them. Don’t infer owners from file paths. Account for supported client and rollback versions, data promises, and runtime work where relevant. Plan to stop intake, settle accepted work, and close replay before removing a worker. Give temporary flags and compatibility code an owner and a cleanup condition up front. Name what must clear before code removal and what can legitimately remain afterward with an owner and a verifiable expiry or release condition.
5. **Specify how to prove the survivors work.** Propose checking the supported disabled state, then building or starting without the implementation and exercising representative surviving contracts. Disabling registration alone can leave imports and other dependencies resolvable. Name separate checks for runtime dependencies the build cannot see, such as a deployed timer, a published client, or a replay route. In review, distinguish checks actually run from checks to add. In design, state what would constitute proof; do not present a proposed test as a result.

## Make the review call

- **Blocker:** Cite an observed or explicitly proposed dependency from a survivor into the feature without a credible exit plan, or an explicit retirement obligation left without an owner or release condition. An exit plan names the change, who can make it, and how to verify the surviving contract. A new recommendation is not an exit plan already in place. If policy placement is unspecified, recommend an owned boundary without assuming the policy lives inside the feature.
- **Suggestion:** Recommend the smallest change that materially reduces unrelated edits, effort to establish safe absence, or long-lived coordination. Don’t block on ordinary cleanup friction, code that merely looks similar, or planned retention with a workable owner and release condition.
- **Unverified:** State what evidence would resolve a material unknown. If an excerpt omits an owner, job target, or retention rule, say “not shown”; don’t guess or recommend changing unseen configuration. A CronJob manifest shows a configured entry point, not what’s deployed. If no obligation is visible, say “none identified from the supplied evidence,” not “none exist.” Scope “no blocker found” to the evidence reviewed; it is not merge or production approval.

## Return a removal sketch

Use the five labels below. Keep the sketch under 300 words unless more detail is needed for distinct blockers or obligations. List each blocker once and give at most two suggestions, highest impact first.

- **Remove / preserve:** Behavior, owner, and surviving contracts.
- **Removal diff:** Registrations and code that go, shared capabilities that stay, and any surviving paths that would need edits. Qualify the sketch if the wiring is incomplete.
- **What outlives the code:** Last known production dependency or obligation, its owner and release condition; state material unknowns.
- **Findings / recommendation:** Label blockers and suggestions; give the smallest concrete boundary or wiring change that addresses the highest-impact finding. Cite the design choice or file and line when available.
- **Verification:** What the supplied evidence establishes, what was actually checked, and the pass criteria for checks still to run. Don’t predict a passing result as fact.

## Example

**Input:** Reporting proposes a scheduled-export module with its own timer, worker, and authorization reader. On-demand downloads also use that reader; no exit plan is specified. Reporting will drain accepted runs before unsubscribing. Data Lifecycle owns the objects until the last promised signed URL expires; links go straight to object storage.

**Remove / preserve:** Remove scheduled CSV exports (Reporting). Preserve on-demand downloads, including tenant checks and CSV output.

**Removal diff:** Remove the timer registration and worker after the drain. The proposed on-demand handler would need an edit because it calls the reader inside the same slice.

**What outlives the code:** Signed links and their objects stay until the last promised link expires. Data Lifecycle owns that obligation; it doesn’t require keeping the module live.

**Findings / recommendation:** **Blocker:** The proposed module owns a reader required by on-demand downloads, with no exit plan. Put the reader in Reporting’s stable capability and let both workflows call it. Keep scheduling and delivery private to the feature.

**Verification:** Proposal only; no tests run. Build without scheduling and verify the download’s tenant checks and CSV output. Separately verify replay is closed before unsubscribing and promised links work without the module.

Source: [Designing code for deletability](https://gist.githubusercontent.com/msewell/1648a857154d41d943d1e4eb53180470/raw/4bc2a82be3d9f7b612dc6a2c9666b4bf68f34fe6/design-for-deletability.md).
