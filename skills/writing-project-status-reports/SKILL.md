---
name: writing-project-status-reports
description: "Writes and reviews formal project health reports using red/amber/green indicators, evidence, and exception-based reporting. Use when preparing weekly, monthly, milestone, or sprint reports or executive summaries of project health, defining RAG thresholds, or choosing reporting cadence. Not for one-off notices that only announce a change."
category: Product & Planning
---

# Writing Project Status Reports

## Workflow: Writing a report

1. **Determine report type.** Default to weekly. Use monthly for executive audiences, milestone for phase gates or major events. See [references/02-process-and-culture.md](references/02-process-and-culture.md) for cadence selection guidance.
2. **Select template.** Load the matching template from [references/04-templates.md](references/04-templates.md). For software projects, append the Sprint Status Addendum to the weekly template.
3. **Set the RAG indicator.** Apply the project’s documented thresholds to the evidence for schedule, budget, scope, resources, and risks. Use the documented rollup rule, or the worst-performing dimension when no other rule is specified and the dimensions are assessed. If evidence or criteria are insufficient to assign a color, state **Not assessed** and say what is missing. Report known risks even when overall health can’t be assessed. Note confirmed transitions from last period.
4. **Write the executive summary.** 2–3 sentences answering: Are we on track? What's at risk? What's needed from the reader? If a reader stops here, they must have an accurate picture.
5. **Fill key metrics.** Select a small set of decision-relevant indicators. Use figures only when evidence supports them. Otherwise state concrete qualitative facts or flag decision-relevant gaps. Don’t add metrics to meet a quota. For example:
   - ❌ "Good progress this week"
   - ✅ "4 of 6 milestones complete; on track for Mar 15 delivery"
6. **Document risks, blockers, and asks.** Use fact → impact → mitigation → ask. Name verified mitigations and owners. Give a specific ask when the reader needs to act; don’t manufacture one.
7. **State confirmed owners and dates for follow-ups.** If one is required but missing, mark it as unconfirmed. Ask when missing ownership or timing prevents a reliable account of what must happen next. Don’t turn a proposed date into a commitment.
8. **Apply exception-based reporting.** Green workstreams get one line. Reserve detail for deviations, risks, and decisions. Aim for ≤5 minutes to read (the 5-15 standard).
9. **Handle quiet periods.** Use a one-liner only when current evidence confirms that health, risks, milestones, decisions, and action items have not materially changed. Include the next milestone if known. Never use this format for more than two consecutive periods.

## Workflow: Reviewing a report

1. **Check structure.** Verify the five-layer anatomy exists: RAG indicator → executive summary → key metrics → risks/blockers/asks → detailed sections.
2. **Check signal density.** Flag these anti-patterns:
   - **Activity report** — lists tasks done without connecting to outcomes
   - **The novel** — dense paragraphs exceeding one page
   - **Optimism report** — everything green with no risks acknowledged
   - **Changelog** — chronological events without synthesis
   - **Copy-paste** — stale risks and recycled language from prior periods
3. **Check specificity.** Check numbers against evidence. Flag vague language and unsupported precision. Accept a concrete qualitative fact when it gives the most accurate account.
4. **Check action items.** Verify owners and dates where needed. Flag missing or unconfirmed assignments or deadlines; never silently fill them in.
5. **Check RAG integrity.** Are thresholds defined? Are they applied consistently? Are transitions called out? Watch for watermelon reporting (green surface, red underneath).
6. **Suggest concrete fixes.** For each issue found, provide a before/after rewrite.

See [references/02-process-and-culture.md](references/02-process-and-culture.md) for the full anti-patterns list and honest reporting culture guidance.

## Key rules

- **Lead with health, not history.** For a standard report, put the supported health assessment and executive summary first.
- **Quantify where evidence supports it.** Prefer concrete facts to adjectives or guessed metrics.
- **Separate fact → impact → mitigation → ask.** State what is known, what is being done, and what the reader needs to do, if anything.
- **Link, don't inline.** Reference dashboards, RAID logs, and specs via links.
- **Optimize for scanning.** Bullets, bold, tables, whitespace. No long paragraphs.
- **Tailor depth to audience.** Executives get layers 1–4. Team leads get all five.

## Reference material

- **Principles and report structure**: [references/01-principles-and-structure.md](references/01-principles-and-structure.md) — philosophy, core principles, five-layer anatomy, RAG framework
- **Process, culture, and anti-patterns**: [references/02-process-and-culture.md](references/02-process-and-culture.md) — cadence guide, honest reporting, watermelon problem, anti-patterns
- **Specialized guidance**: [references/03-specialized-guidance.md](references/03-specialized-guidance.md) — software development metrics, quiet periods, report archiving
- **Templates**: [references/04-templates.md](references/04-templates.md) — weekly, monthly, milestone, and sprint status report templates
