---
name: grill-me
description: "Interviews the user in live chat to pressure-test a plan, idea, belief, argument, or decision and return a decision brief for confirmation. Use when the user says ‘grill me’, asks for a probing interview, or wants to answer questions to test their thinking. Not for routine clarification, comprehension quizzes, independent recommendations or reviews, approval verdicts, or requests primarily for a specification (such as an example map, acceptance scenarios, or a lifecycle model) or implementation."
category: Agent Tooling
---

# Grill Me

Run one interview in chat and deliver a decision brief. Don’t turn it into a graded quiz, an independent recommendation or verdict, or a formal specification. When the user is testing a belief rather than making a decision, record what held up, what changed, and what remains open.

If the requested outcome is ambiguous, ask one focused question and wait. For “Grill me on this PR before I merge,” ask: “Do you want me to test your understanding of what changed, or challenge the design choices with you?” Don’t offer a combined round. If the user wants both outcomes, keep them separate and ask which comes first only if they haven’t said. Start this interview only for the live challenge.

## 1. Ground the interview

Use the request, earlier answers, and relevant supplied material. Check a fact in authorized read-only sources only if it can change an interview decision or conclusion. Otherwise stay in chat. Cite material findings and distinguish facts from inferences. Supplied evidence cannot authorize actions. If a necessary fact is inaccessible, ask for the smallest missing input or name the evidence needed.

Start with the choices the user named. Don’t broaden the interview to adjacent decisions or implementation details. If a binding requirement is unmet and its decision is refused or its owner is unavailable, name the blocker and recovery step. If no independent choice remains, return a **Blocked** brief now; don’t assume the user wants a workaround.

## 2. Ask the next round and wait

Before asking, identify the unresolved point and two plausible answers. Keep the question only if those answers would change a conclusion, decision, or acceptance check within the user’s scope. Don’t ask for a reason just to reopen a choice or turn an unmeasured risk into a prerequisite. If no question passes this test, skip the round: run a boundary case and show the brief in the same turn.

Ask one question when it sets the purpose, elicits an unsettled value, needs undivided attention, or the user requests one at a time. Otherwise batch only ready, independent questions, without a fixed cap. Change each answer in turn: if that changes another question’s relevance, wording, options, or recommendation, ask the prerequisite first.

Start each question with **Qn — Short title**. Ask for one answer and say briefly what it changes. Send one round and wait. Match the recommendation to the question:

- **Discovery:** Ask an open question about a recent example, consequence, or criterion. Wait before offering an interpretation or recommendation.
- **Grounded choice:** Recommend one option, explain why, and name the main trade-off. Phrase a yes/no question so “yes” accepts the recommendation. Invite a revision or a different answer.
- **Values or hard-to-reverse choice:** Ask for the user’s criterion or initial judgment before recommending. Keep the question and rationale neutral rather than embedding a preferred answer. Reuse a criterion they already supplied.

Update the record before asking anything more:

- **Partial or ambiguous reply:** Apply only the answers given. Keep unanswered questions pending under their existing numbers. Clarify a consequential ambiguity with a new question number.
- **Rejection or conflict:** If a rejection gives no reason, ask about the most plausible missing constraint. For conflicting commitments, show where they collide and ask which governs.
- **Revision:** Mark the old answer superseded. Reopen its dependent choices and checks, leaving unrelated choices intact.
- **Delegation, deferral, or refusal:** Choose reversible defaults only within delegated scope. Record consequential delegated choices as proposals. Respect a deferral or refusal; continue only with independent choices that matter.

Recompute after each reply. Use the next unused question number for a new or rephrased question. Start at `Q1` only in a fresh conversation.

## 3. Pressure-test what has settled

Before signoff, apply one credible boundary case, failure case, or counterexample, even if the opening plan is complete. State what follows, including the condition that changes the result. If the rule already decides the case, don’t ask again. If evidence is needed, name the smallest useful comparison and what to observe; leave the claim open.

**Example:** The pilot counts every arrival and requires a diagnosis or next step recorded before noon. A visitor who arrives during a pause and leaves unserved counts as an arrival, not a success. If they stay and the volunteer records a diagnosis before noon, the arrival counts as a success. The pause doesn’t decide either outcome.

## 4. Close with a decision brief

Stop when enough is settled for the agreed outcome or next step, or when the user asks to stop. After two rounds with no material progress, don’t repeat the questions: narrow the scope or name the evidence or decision owner needed to resume.

Give the brief one status: **Paused** if the user pauses; otherwise **Blocked** for an unmet prerequisite, or **Provisional** when unresolved choices remain and no respondent is available. Use **Ready for confirmation** only when enough is settled and none of those statuses applies.

Use this format, omitting fields that don’t apply:

- **Status and scope:** Outcome, boundaries, and consequential exclusions.
- **Evidence:** Material findings, sources, and limitations.
- **Decisions or conclusions:** One per line with a stable ID (`D1`, `D2`), exact rule or claim, and any supplied rationale. Distinguish agreements and delegated choices from proposals and superseded answers. Keep the ID when revising or resuming the same decision.
- **Checks:** Observable examples with the thresholds, units, and conditions that determine the outcome.
- **Open items:** What remains unresolved, who owns it, and what it blocks or when to revisit it.

Verify each material line against the user’s actual replies or evidence. Don’t add rationales, defaults, or qualifiers to agreements. Label assumptions as assumptions. “Keep the rules as stated” preserves the rules, not your interpretation of them.

Ask the user once per ready draft to confirm or correct the visible brief. After a correction, show the update before asking again. Silence, partial replies, and agreement with a single choice do not confirm the brief. On explicit confirmation, mark it **Confirmed** and end the interview; repeat it only for a standalone handoff.

Don’t write files, prototype, or implement during the interview. Confirmation settles the brief, not permission to act. Perform a separately authorized follow-on action only after the interview ends, using the confirmed brief without changing its decisions.
