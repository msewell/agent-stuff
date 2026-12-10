---
name: communicating-feature-lifecycles
description: "Drafts a shared product–engineering lifecycle spec for one business object. Chooses a state diagram or transition table to show allowed events and observable outcomes. Use when asked to decide or document feature states, status transitions, or state-dependent behavior as requirements. Not for rendering an already specified model, writing acceptance scenarios, implementing a state machine, or drawing a UI flow."
category: Product & Planning
---

# Communicate a feature lifecycle

Produce **one primary artifact** that lets product and engineering predict the same outcome without someone narrating it. Optimize for what the reader needs to find, not for documenting every possible detail.

## Workflow

1. **Set the boundary.** Name one business object, its initial state, and any known terminal states. Keep screen states and independent lifecycles separate. Use the team’s names; define a state only if readers could misread it. If the object is unclear, ask one focused question before drafting.
2. **Find the transitions.** For each relevant event, record the current state, next state, and any actor, condition, or observable result the reader needs. Include relevant clock or external events and meaningful refusals or same-state outcomes. Don’t turn an event label into a condition: “Escalate” doesn’t establish a time threshold. If the notes describe just one rule with no lifecycle distinction, state the rule plainly and stop.
3. **Choose one format.** Use a **transition table** if readers need to look up events by current state, resolve an open outcome, or read any transition-specific detail beyond `Current state | Event | Next state`. A single extra condition is enough; a uniform rule stated once doesn’t count. Otherwise use a **state diagram** if the reader can follow each arrow and label without tracing crossing lines or consulting a legend. If not, use a table. If both formats are explicitly requested for the spec, make the table authoritative and the diagram an overview.
4. **Write for a quick scan.**
   - **Table:** Group rows by current state. Add `Actor or source` when actors differ, `Condition` when a row is conditional, and `Observable result` when effects are specified or explicitly in dispute. State only genuinely uniform rules above the table. Leave an unspecified effect as `—`, not `None`. An exhaustive list makes unlisted state changes impossible, not open decisions. A failed condition or terminal state doesn’t specify how an attempt is handled; add a row for the attempt only if the notes describe it or ask about it.
   - **Diagram:** Default to text; use the requested rendered format if the destination supports it. Mark the initial and terminal states and use one labeled arrow per transition. Put branches and returns on separate lines with both endpoints named; don’t rely on vertical alignment.
5. **Check and fix privately.** Trace one ordinary path and the most consequential exception against the notes. Restore missing events or qualifications and remove invented rules. Preserve distinctions such as “the first” versus “only the first.” For an unresolved case, make sure no resolved row also matches it; an `Open` row is not an implicit override. At a cutoff, exclude the tie from the ordinary expiry without changing its effective time.
6. **Return the handoff.** Give the object and boundary, any uniform rules, and the artifact, in that order. Follow it only with focused questions for conflicting or missing outcomes the spec must settle. Mark them `Open`. Don’t ask about unspecified feedback outside scope. Don’t add acceptance scenarios unless requested. Omit checks, restated paths, and implementation notes.

## Format examples

**Follow a path.** A library copy starts Available, can be checked out and returned, or can be retired while Available. Use a diagram:

```text
Start → Available ──Check out──→ On loan
On loan ──Return──→ Available
Available ──Retire──→ Retired (terminal)
```

**Compare outcomes.** A membership starts in Trial. The member can activate it to move to Active, or cancel from either state. Canceled is terminal; only cancellation from Active sends an email. Use a table:

**Membership lifecycle.** Starts in Trial; Canceled is terminal. The member triggers each event.

| Current state | Event | Next state | Observable result |
| --- | --- | --- | --- |
| Trial | Activate | Active | — |
| Trial | Cancel | Canceled | No cancellation email |
| Active | Cancel | Canceled | Send a cancellation email |

**Keep a cutoff case distinct.** An import can finish before its deadline; an unfinished import expires at the deadline. The team hasn’t agreed what wins if the import finishes at that instant. Write non-overlapping conditions:

| Current state | Event | Condition | Next state |
| --- | --- | --- | --- |
| Running | Import finishes | Before the deadline | Complete |
| Running | Deadline reached | At the deadline, no simultaneous completion | Expired |
| Running | Import finishes and deadline is reached | Both at the deadline | Open |

Ask: If the import finishes exactly at the deadline, is it Complete or Expired?
