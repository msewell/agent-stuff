# Anti-Patterns and Validation

## Table of Contents

- [Anti-Patterns](#anti-patterns)
  - [The Mega-List](#1-the-mega-list)
  - [Checkbox Theater](#2-checkbox-theater)
  - [The Ambiguous Item](#3-the-ambiguous-item)
  - [The Stale Checklist](#4-the-stale-checklist)
  - [The Mixed-Purpose Checklist](#5-the-mixed-purpose-checklist)
  - [Missing Owners](#6-missing-owners)
  - [Negative Framing](#7-negative-framing)
- [Meta-Checklist: Checklist for Your Checklist](#meta-checklist-checklist-for-your-checklist)

---

## Anti-Patterns

### 1. The Mega-List

**Symptom:** A 40-item checklist that nobody reads past item 12.

**Why it fails:** A flat list hides transitions between phases and makes it easy to miss dependencies.

**Fix:** Group necessary actions by phase under descriptive headings. Keep them together when the operator needs to see the sequence. Split genuinely independent phases when that makes execution easier; don’t pad sections.

### 2. Checkbox Theater

**Symptom:** People check every box without actually doing the work. The checklist becomes a compliance ritual.

**Why it fails:** Items are too vague to verify ("Ensure quality"), there is no accountability mechanism, or the checklist was imposed without buy-in.

**Fix:** Make items specific and observable. "Ensure quality" becomes "Run the test suite and confirm 0 failures." Involve the team in building the checklist.

### 3. The Ambiguous Item

**Symptom:** "Handle the client situation." Handle how? Which client? What situation?

**Why it fails:** The item requires interpretation. Two people will interpret it two different ways. Neither is wrong. Both are incomplete.

**Fix:** Apply the verb + object + criteria formula. "Call @ClientName to confirm delivery date and update the tracker with their response by EOD."

### 4. The Stale Checklist

**Symptom:** The checklist references tools no longer in use, people who left, or steps in a process that changed months ago.

**Why it fails:** It erodes trust in the entire checklist. Once someone finds one wrong item, they question all of them -- then stop using the checklist.

**Fix:** For a maintained checklist, show its verified "Last updated" date and established maintainer and review cadence. If those are missing, call out the maintenance gap rather than inventing them.

### 5. The Mixed-Purpose Checklist

**Symptom:** A single message that is simultaneously a handoff, a request for action, and a meeting follow-up.

**Why it fails:** The reader cannot figure out what to do. The action gets buried. The handoff details get skimmed. The meeting follow-up becomes unclear.

**Fix:** One checklist, one purpose. If both an update and a decision are needed, send two clearly separated sections -- or two messages.

### 6. Missing Owners

**Symptom:** Every item says what to do. No item says who does it.

**Why it fails:** Diffusion of responsibility. Everyone assumes someone else will handle it. The more people who could act, the less likely any one person will.

**Fix:** Identify who acts where responsibility could be ambiguous. Use a confirmed individual or a confirmed operational role. When all steps belong to the addressed operator, state that once. Ask if missing ownership blocks execution.

### 7. Negative Framing

**Symptom:** "Don't forget to update the tracker." "Make sure you don't skip the review."

**Why it fails:** Negative phrasing forces the reader to mentally invert the statement. It increases cognitive load and makes the unwanted behavior more salient.

**Fix:** Frame positively. "Update the tracker after each milestone." "Complete the review before merging."

---

## Meta-Checklist: Checklist for Your Checklist

Run this against any checklist before sending. If an item fails, fix it or cut it.

### Structure

- [ ] Each action starts with an imperative verb after any condition or optional label
- [ ] Every item contains one action, not two
- [ ] Items use parallel structure and are grouped by phase when useful
- [ ] No items were added just to reach a target length

### Clarity

- [ ] Each item defines what "done" looks like -- an observable outcome, not a vague activity
- [ ] No jargon or acronyms the reader has not seen before (or they are defined inline)
- [ ] No negative framing ("don't forget to...") -- rewritten as positive actions
- [ ] A newcomer to the project could execute each item without asking a clarifying question

### Accountability

- [ ] The responsible person or role is clear wherever ownership matters
- [ ] Time-bound actions have a confirmed deadline or trigger
- [ ] Unknown owners or dates are not silently filled in; blocking gaps are raised before use
- [ ] A maintained checklist identifies its confirmed maintainer and last-updated date, or flags the gap

### Purpose

- [ ] The first line tells the reader what this checklist is and whether they need to act
- [ ] The checklist serves one purpose -- not a handoff and a request and a meeting follow-up jammed together
- [ ] Every item earns its line -- removing it would create a real risk of something being missed
- [ ] The checklist is matched to the right medium (Slack for quick/ephemeral, email for external/archival, doc for reference, ticket for tracked work)

### Closure

- [ ] The final item defines how the loop gets closed (confirmation, sign-off, or "reply done in #channel")
- [ ] Blockers identify what is needed and who can help, where known
- [ ] Time-bound decisions state the confirmed deadline or identify that it must be confirmed

