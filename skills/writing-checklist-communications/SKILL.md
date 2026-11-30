---
name: writing-checklist-communications
description: "Writes and improves professional communications that need a checklist to execute or verify work. Use when an action request needs separately checkable tasks, a handoff transfers ownership, a meeting agenda or follow-up tracks actions, or a runbook needs executable steps. Not for an ordinary one-step request or announcement that does not need a checklist."
category: Writing & Communication
---

# Writing Checklist Communications

## Workflow

1. **Identify the checklist type** from the user's request or existing draft:

   | Type | Use when |
   |---|---|
   | Request for Action | Giving someone tasks they need to complete or verify individually |
   | Handoff | Transferring ownership of work completely |
   | Meeting Agenda / Follow-Up | Making meetings produce decisions and actions |
   | Process Runbook | Enabling first-attempt execution of a repeatable process |

   If the type is ambiguous but the reader needs a checklist to execute or verify the work, default to Request for Action.

2. **Read the template and guidance** for that type in [references/01-checklist-types-and-templates.md](references/01-checklist-types-and-templates.md).

3. **Produce the checklist communication.** Use supplied or verified facts. Apply the item-writing rules to every item. Ask about any missing fact that blocks safe execution before presenting the checklist as usable. If the user requests a provisional checklist, label it and mark unresolved fields. Omit template fields that do not apply.

4. **Validate the output** against the anti-patterns and meta-checklist in [references/02-anti-patterns-and-validation.md](references/02-anti-patterns-and-validation.md). Fix any issues before presenting.

## READ-DO vs DO-CONFIRM

| Type | How it works | When to use |
|---|---|---|
| **READ-DO** | Read each item, then perform it immediately. | Unfamiliar processes, new team members, high-stakes sequential procedures. |
| **DO-CONFIRM** | Perform from memory, then verify with the checklist. | Experienced practitioners, routine tasks, post-completion verification. |

Most professional communication checklists are DO-CONFIRM. Label the type explicitly in runbooks and process checklists.

## Item-writing rules

Every checklist item follows this formula:

```
[Action verb] + [specific object] + [completion criteria or destination]
```

Nine rules for every item:

1. **One item = one action.** Never combine two tasks on one line.
2. **Start the action with an imperative verb.** Mark any condition or optional status before the verb so a checkbox doesn’t make an invitation look mandatory.
3. **Make ownership and timing explicit when they matter.** Use the confirmed person, role, or addressed recipient. Give a confirmed deadline or trigger when the work is time-bound. Never invent an owner or date to fill a field.
4. **Group by phase or purpose.** Keep only necessary items; don’t pad a short section to reach an item count.
5. **State what "done" looks like** -- an observable outcome, not a vague activity.
6. **Front-load what the reader must do.** First line, not buried at the bottom.
7. **Cut anything that doesn't earn its line.** Every item added dilutes every other item.
8. **Use parallel structure.** If item one starts with a verb, every item starts with a verb.
9. **Frame positively.** "Update the tracker after each milestone" -- not "Don't forget to update the tracker."

**"Done" definitions -- weak to strong:**

| Vague | Concrete |
|---|---|
| "Prepare for launch" | "Post launch checklist to #ops and get sign-off from @lead" |
| "Coordinate with design" | "Send final specs to @designer and confirm delivery date" |
| "Look into the bug" | "Reproduce the bug locally and post root cause to the ticket" |

## Edge cases

- **Mixed-purpose message**: Split into separate checklists -- one per purpose. A handoff combined with a request buries the request.
- **Medium-specific formatting**: Slack — aim for one screen; link to the full checklist if it won’t fit. Email -- headers, ask at top. Project tools (Jira, Linear) -- native subtasks, link to docs. Docs (Notion, Confluence) -- collapsible sections for FAQ and context.
- **Existing draft improvement**: Identify the type, check each item against the formula and rules, flag anti-patterns, rewrite failing items, restructure to match the template.

## Example

**Input:** Build a checklist for Rowan to prepare support training. By noon Berlin time on 15 September, Rowan must reserve Cedar in the room calendar and upload the facilitator slides to the shared Training folder. Both tasks must be done before invitations can go out.

**Output:**

```markdown
## Support training: reserve Cedar and upload the slides

**Owner:** Rowan

**Deadline for both tasks:** Noon Berlin time on 15 September

- [ ] Reserve Cedar in the room calendar.
- [ ] Upload the facilitator slides to the shared Training folder.

Both tasks must be complete before invitations can go out.
```

## Reference material

- **Templates and guidance for all checklist types**: [references/01-checklist-types-and-templates.md](references/01-checklist-types-and-templates.md)
- **Anti-patterns and validation**: [references/02-anti-patterns-and-validation.md](references/02-anti-patterns-and-validation.md) -- 7 failure modes, meta-checklist for final validation
