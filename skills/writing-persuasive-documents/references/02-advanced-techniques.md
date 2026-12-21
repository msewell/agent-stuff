# Advanced Techniques and Revision

## Table of Contents

- [6. Argue — Don't Explain](#6-argue--dont-explain)
- [7. Challenge What's Wrong, Not What's Missing](#7-challenge-whats-wrong-not-whats-missing)
- [8. Separate Your Thinking Process From Your Reader's Process](#8-separate-your-thinking-process-from-your-readers-process)
- [9. Write Evidence Sections That Build the Case](#9-write-evidence-sections-that-build-the-case)
- [10. Revision Checklist](#10-revision-checklist)
- [Quick Reference Card](#quick-reference-card)

---

## 6. Argue — Don't Explain

Explaining means revealing the contents of your head: here's what I found, here's what I analyzed, here's what I think. Arguments are different. An argument anticipates what the reader will doubt and addresses those doubts directly.

The distinction matters because your readers are not your teachers. They are not reading to find out what you know. They are reading as evaluators — people whose professional function includes challenging claims. If you merely explain, you leave the challenging to them, and they may simply reject your conclusions rather than do the work of figuring out why they should accept them.

When you write, constantly ask: *What will my reader doubt about this?* Then address that doubt before they have to raise it.

### Before and After

**Before (explanation):**

> We looked at usage between Q3 and Q4. Active users fell 12%; the same period last year saw a 3% increase. We surveyed 200 users, and slow load times were their most common complaint. Our monitoring showed p95 latency rising from 800 ms to 2.4 s. We propose testing whether faster pages improve retention.

*The reader has to work out why the findings warrant that test.*

**After (argument):**

> Test whether faster pages improve retention before funding a broader performance project. Active users fell 12% as p95 latency rose from 800 ms to 2.4 s, and slow loads were the most common complaint among 200 surveyed users. That makes load time worth testing, but it does not establish the main cause of the decline. Active users rose 3% in the same period last year, but one prior year is not enough to rule out seasonality. Roll out the faster pages to a randomly assigned group and compare retention with a concurrent control group.

*The same findings support a targeted test, not a causal verdict or an investment ranking.*

### The Counterargument Move

State the strongest objection fairly and explain what the evidence resolves. If the objection holds or the evidence cannot resolve it, narrow the recommendation, qualify it, or propose a test that would resolve it. Acknowledging a real limit makes it clear what the reader can act on now.

---

## 7. Challenge What's Wrong, Not What's Missing

When positioning the value of your work, there are two possible moves:

1. **Gap:** "Nobody has looked at X yet."
2. **Challenge:** "The current approach to X is flawed / incomplete / producing suboptimal results."

The gap move feels safer — you're not telling anyone they're wrong. But it's far weaker, because gaps are infinite. There will always be things nobody has studied, analyzed, or measured. The reader's natural response to a gap is: *"So what? There are a million things nobody has looked at."*

The challenge move is riskier — you're saying something the reader currently believes or does is wrong. But it's far more powerful, because it creates a problem the reader *already has*, rather than a problem you're trying to convince them to care about.

### Before and After

**Before (gap):**

> No previous analysis has examined the correlation between meeting frequency and engineering output in fully remote teams.

*Reader: "Interesting, I guess. But I have a lot on my plate and nobody seems to be suffering from not knowing this."*

**After (challenge):**

> The current assumption that more frequent standups improve remote engineering throughput is not supported by our data — and may be actively counterproductive. Teams with daily standups shipped 15% fewer features per sprint than teams with twice-weekly syncs, after controlling for team size and project complexity.

*The reader's current belief is directly challenged with evidence. This is immediately valuable because it suggests they may be doing something wrong right now.*

### Doing It Respectfully

Challenging what's wrong doesn't mean being combative. Every professional community has codes for respectful disagreement. Phrases like "while the standard approach has been effective in many contexts, it may not account for..." or "recent data suggests a more nuanced picture than the prevailing view" let you say "you're wrong" without saying "you're an idiot." Learn how your community handles this and use its conventions.

---

## 8. Separate Your Thinking Process From Your Reader's Process

When you work on a complex problem, you use writing to think. Notes, drafts, analyses, explorations — the document evolves as your understanding evolves. This is natural and necessary. The problem comes when you hand that document to a reader.

Your thinking process is chronological and exploratory: you started with a question, investigated various angles, hit dead ends, and eventually arrived at a conclusion. Your reader doesn't need to relive that journey. They need the conclusion, the evidence, and the argument — structured for their reading process, not your discovery process.

This means your first complete draft is almost never ready for readers. It's structured for *you*. Revision is the act of restructuring it for *them*.

### Common Symptoms of Thinking-Process Writing

| What the writer did | What the reader sees |
|---|---|
| Started with background research | Opening paragraphs of context they already know |
| Explored multiple angles | Meandering middle sections with unclear relevance |
| Arrived at the key insight late | The most important point buried on page 4 |
| Included everything they learned | Sections that exist to justify effort, not serve the reader |

### The Fix

After completing your draft, restructure it using this sequence:

1. **What is my single most important claim?** Put it in the first paragraph.
2. **What will readers doubt about that claim?** Address each doubt in order of severity.
3. **What evidence matters most to this decision?** Lead with it and preserve any material counterevidence.
4. **What can I cut without changing the reader's judgment?** Cut background and repetition, not limitations that affect the recommendation.

The draft you wrote to *think* and the document you send to *readers* may share only 50% of their content and almost none of their structure. That's normal and correct.

---

## 9. Write Evidence Sections That Build the Case

Many writers treat evidence sections — whether literature reviews, data analyses, market research summaries, or background sections — as neutral repositories of information. They present what's known in chronological or thematic order and then move on.

Organize assessed findings around the problem the reader must decide on. Change the order and emphasis, not which evidence counts. Keep findings and limits that could change the decision.

### Before and After

**Before (catalogue):**

> Smith (2023) found that remote workers report higher job satisfaction. Jones (2024) found that remote workers have lower promotion rates. Lee (2024) found that hybrid models are increasingly common. Patel (2025) studied meeting frequency in distributed teams.

*Each finding is presented as an isolated data point. The reader sees a list, not an argument.*

**After (problem-building):**

> Don’t use job satisfaction as a substitute for checking promotion outcomes. One study found higher satisfaction among remote workers (Smith, 2023); another found lower promotion rates (Jones, 2024). As hybrid models become more common (Lee, 2024), check whether promotion rates differ for people in comparable roles and at similar tenure. The studies do not establish that remote work causes a career penalty.

*The revised section connects the findings to a decision without treating results from different studies as if they describe the same people.*

---

## 10. Revision Checklist

Use this checklist on any document before sending it to readers.

### Opening (First Two Paragraphs)

- [ ] Does the opening establish a problem the *reader* cares about (not just one that interests you)?
- [ ] Is the problem stated within the first three sentences?
- [ ] Are there at least five words or phrases that signal value, urgency, or stakes to your specific audience?
- [ ] Is background/context limited to what's necessary to understand the problem (not a comprehensive history)?
- [ ] Can the reader articulate *why they should keep reading* after two paragraphs?

### Language

- [ ] Does the document contain tension language (but, however, although, yet, despite, inconsistent, contrary to) in the opening section?
- [ ] Is stability language (also, furthermore, in addition, moreover) absent from the opening section?
- [ ] Are you using the value-signaling codes of your specific reader community?

### Stakes

- [ ] Is the cost of the problem or the benefit of solving it stated explicitly?
- [ ] Are costs/benefits quantified where possible?
- [ ] Will the reader feel that this problem is urgent enough to warrant their time?

### Argument

- [ ] Does the document argue (address reader doubts) rather than explain (reveal your process)?
- [ ] Have you addressed the strongest objection and narrowed the claim if it still holds?
- [ ] Is assessed evidence organized around the claim without omitting material counterevidence or uncertainty?
- [ ] Does the document challenge something the reader currently believes or does, rather than merely filling a gap?

### Structure

- [ ] Is the most important claim in the first paragraph (not buried later)?
- [ ] Does the document follow the reader's decision-making process rather than your research chronology?
- [ ] Can every section justify its existence in terms of the reader's needs (not your effort)?
- [ ] Have you cut background and repetition while keeping limitations that could change the decision?

---

## Quick Reference Card

| Principle | Instead of... | Do this... |
|---|---|---|
| **Value first** | Showing what you know | Changing what they think |
| **Specific readers** | Writing for "the audience" | Writing for the 3 people who will decide |
| **Problem-first openings** | Background, definitions, history | The instability + its cost, immediately |
| **Tension language** | Also, furthermore, in addition | But, however, although, despite |
| **Cost of inaction** | "There is a gap" | "This is costing us $X / exposing us to Y" |
| **Argue, don't explain** | "We analyzed X and found Y" | "The strongest objection is Z — here’s how it affects the recommendation" |
| **Challenge, don't fill** | "Nobody has studied X" | "The current approach to X is producing the wrong result" |
| **Restructure for readers** | Draft organized by your discovery process | Document organized by their decision process |
