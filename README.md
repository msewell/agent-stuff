# agent-stuff

[![take my skill.md file… its really cool… it takes your agent… and makes it stupid](assets/alan-rice-skill-md.jpg)](https://x.com/alan__rice/status/2074722159453426036)

> take my skill.md file…
> its really cool…
> it takes your agent…
> and makes it stupid
>
> — [Alan Rice (@alan__rice)](https://x.com/alan__rice/status/2074722159453426036), Jul 8, 2026

A collection of reusable agent artifacts: skills, prompts, extensions, and more.

For the love of [Bob](https://en.wikipedia.org/wiki/J._R._%22Bob%22_Dobbs), if you use any of this stuff, use [pi](https://pi.dev/), not Claude Code.


## Table of Contents

<!-- TOC:START -->
- [Skills](#skills)
  - [Installation](#installation)
  - [Software Engineering](#software-engineering)
  - [Writing & Communication](#writing--communication)
  - [Agent Tooling](#agent-tooling)
  - [Diagramming & Visualization](#diagramming--visualization)
  - [Editing & Publishing](#editing--publishing)
  - [Modular Design](#modular-design)
  - [Product & Planning](#product--planning)
  - [Research & Web](#research--web)
  - [System Architecture](#system-architecture)
  - [Test Strategy & Reliability](#test-strategy--reliability)
- [Extensions](#extensions)
- [Claude Code Plugins](#claude-code-plugins)
- [Prompts](#prompts)
<!-- TOC:END -->

## Skills

### Installation

Just ask your clanker to install whichever of these skills cater to your needs.

<!-- SKILLS:START -->
### Software Engineering

| Artifact | Description |
|----------|-------------|
| [arazzo-specification](skills/arazzo-specification) | Guides writing, reviewing, and modifying Arazzo workflow specifications (OpenAPI Initiative standard for multi-step API workflows). Use when creating Arazzo documents from scratch, adding steps or workflows to existing specs, reviewing Arazzo files for correctness, or generating API workflow definitions. Covers document structure, runtime expressions, success criteria, control flow, data threading, reusable components, workflow composition, AI agent integration, and validation. |
| [building-tuning-panels](skills/building-tuning-panels) | Builds live parameter tuning panels as floating developer overlays with sliders, toggles, color pickers, dropdowns, and spring controls wired to app values for real-time visual exploration. Selects suitable panel libraries by stack (DialKit, Leva, Tweakpane, lil-gui, native HTML), maps hardcoded values to controls with sensible ranges, adds export/presets, and strips panel code from production builds. Use when users ask to add debug sliders, a variables panel, a tuning panel/GUI, or live tweak controls for animation, styling, layout, typography, color, physics, or chart parameters. |
| [designing-rest-apis](skills/designing-rest-apis) | Guides designing, reviewing, and governing RESTful APIs — resource modeling, URL structure, HTTP methods, status codes, error handling (RFC 9457), pagination, versioning, security, authentication, caching, idempotency, bulk operations, async patterns, file uploads, OpenAPI documentation, API-first process, and AI-agent consumers. Use when designing new REST API endpoints, reviewing existing API designs, adopting API-first development, running API design sessions, enforcing API contracts in CI/CD, governing an API program, choosing between REST patterns (cursor vs offset pagination, PUT vs PATCH, polling vs webhooks), writing OpenAPI specs, designing for AI-agent consumers (MCP), or making API evolution and deprecation decisions. |
| [kotlin-functional-programming](skills/kotlin-functional-programming) | Guides writing idiomatic, functional-style Kotlin code using built-in language features. Use when asked to write, review, or refactor Kotlin code for immutability, pure functions, sealed types, error handling, collections, coroutines, or functional architecture patterns. |
| [making-invalid-states-unrepresentable](skills/making-invalid-states-unrepresentable) | Analyzes existing code and guides new type design to make invalid states unrepresentable using type system techniques such as sum types, newtypes, typestate, branded types, and parse-don't-validate. Use when reviewing code for invalid-state bugs, refactoring types to eliminate impossible states, designing domain models, or applying compile-time correctness patterns. Language-agnostic. |
| [preparing-pull-requests-for-review](skills/preparing-pull-requests-for-review) | Drafts author-side pull request and merge request handoffs with a focused review question and revision-matched evidence. Use when preparing a PR for review, polishing a PR or MR description, showing before-and-after evidence, or drafting a re-review request. Not for a status-only notice that a PR is ready, independent code review, merge verdicts, or CI policy design. |
| [property-based-testing-with-kotest](skills/property-based-testing-with-kotest) | Writes property-based tests using Kotest's kotest-property module. Identifies testable properties, designs generators, and configures PBT for Kotlin/JVM projects. Use when writing property-based tests, creating custom Arb generators, choosing property patterns (roundtrip, invariant, idempotence, oracle), debugging shrunk counterexamples, or integrating PBT into a Kotlin test suite alongside example-based tests. |
| [reviewing-pull-requests](skills/reviewing-pull-requests) | Reviews GitHub pull requests end-to-end using gh CLI. Gathers PR metadata, diff, linked issues, and CI status. Analyzes code for bugs, security risks, performance issues, and goal alignment against repo conventions. Runs available lint, type-check, and test commands locally. Produces a prioritized report with severity-classified feedback (blocking, suggestion, nit, praise) and an approve/request-changes verdict. Optionally posts the review to GitHub after user confirmation. Use when asked to review a PR, check a pull request, audit code changes, evaluate if a PR is ready to merge, provide code review feedback, assess PR quality, or when the user says review PR #N, is this PR ready, look at this pull request, or code review. |
| [specifying-by-example](skills/specifying-by-example) | Writes, reviews, and refines Specification by Example (SBE) artifacts — Gherkin scenarios, example mappings, rule-example tables, and scenario outlines. Produces declarative, single-behavior specifications using ubiquitous language. Use when asked for concrete business-rule examples or BDD acceptance scenarios, to write or review Given-When-Then or Gherkin, or to run Example Mapping or Three Amigos. Not for a lifecycle overview or requirements that don’t call for concrete examples. |
| [writing-git-commit-messages](skills/writing-git-commit-messages) | Writes and reviews git commit messages following Conventional Commits and the seven fundamental rules. Produces well-formatted, atomic, automation-friendly commit messages. Use when writing a commit message, reviewing commit messages, committing code changes, or when the user mentions git commits, commit messages, or changelogs. |

### Writing & Communication

| Artifact | Description |
|----------|-------------|
| [commenting-code](skills/commenting-code) | Writes and reviews code comments that preserve non-obvious intent, contracts, invariants, and failure semantics without narrating the code. Uses clear layer placement (interface, implementation, cross-module) and lightweight review checks to keep comments accurate over time. Use when adding or reviewing inline comments, docstrings, API docs, or design notes for behavior that could be misunderstood. |
| [drafting-internal-communications](skills/drafting-internal-communications) | Drafts one standalone internal message from facts or notes using Smart Brevity. Leads with the change, decision, or ask and keeps conditions and uncertainty intact. Use when asked to draft an internal email, chat message, announcement, digest, incident notice, or short request for action or routine approval. Not for formal project health reports, persuasive cases, execution checklists or runbooks, meeting agendas or follow-ups, durable documentation, PR review handoffs, rewriting, or release approval. |
| [explaining-code-changes](skills/explaining-code-changes) | Creates self-contained HTML learning walkthroughs of code changes with background, intuition, code walkthroughs, embedded diagrams, and a self-check quiz. Use when the user asks to explain a diff, branch, commit, pull request, PR, or code change for learning, onboarding, or handoff. Not for code review, approval/readiness verdicts, or merge decisions. |
| [tweet-review](skills/tweet-review) | Reviews draft tweets and provides engagement optimization recommendations with improved alternatives. Use when the user has a draft tweet or thread and wants feedback on how to maximize reach, replies, and engagement on Twitter/X. Primarily niche-agnostic with additional guidance for tech Twitter. |
| [using-markit](skills/using-markit) | Converts known files and URLs to markdown with markit for agent workflows. Selects deterministic modes (--json for machine-readable parsing, -q for raw markdown output), handles installation and conversion failures, and applies safe defaults for optional AI description/transcription. Use when users already have specific sources and ask to convert or extract text, turn a document or webpage into markdown, transcribe audio, or describe images from PDF, DOCX, PPTX, XLSX, HTML, EPUB, CSV, JSON, XML, ZIP, URL, image, or audio sources. |
| [writing-anki-cards](skills/writing-anki-cards) | Generates high-quality Anki flashcards from source material and adds them directly to Anki via AnkiConnect. Produces atomic cloze and Q/A cards, skips duplicates safely, and returns a succinct run report. Use when the user asks to create Anki cards, flashcards, or spaced-repetition prompts from notes, articles, docs, or text. |
| [writing-checklist-communications](skills/writing-checklist-communications) | Writes and improves professional communications that need a checklist to execute or verify work. Use when an action request needs separately checkable tasks, a handoff transfers ownership, a meeting agenda or follow-up tracks actions, or a runbook needs executable steps. Not for an ordinary one-step request or announcement that does not need a checklist. |
| [writing-persuasive-documents](skills/writing-persuasive-documents) | Writes and reviews persuasive professional documents using problem framing, stakes, evidence, and counterarguments. Use when the main goal is to make the case for a proposal, recommendation, position, business case, or change, or to review an argument for persuasiveness. Not for routine operational approvals, factual updates, or announcing a decision already made. |
| [writing-wiki-content](skills/writing-wiki-content) | Drafts, rewrites, copy-edits, and reviews English-language wiki content. Produces clear, neutral, accessible prose and concrete recommendations for structure, language, punctuation, dates, links, lists, quotations, and formatting. Use when writing or reviewing a durable wiki article, knowledge-base page, Markdown wiki page, or documentation page, including a procedure that readers will refer to later. Not for a message that only announces a change to a page or procedure. |

### Agent Tooling

| Artifact | Description |
|----------|-------------|
| [auto-improving-agents-md](skills/auto-improving-agents-md) | Sets up, structures, and auto-improves AGENTS.md files for coding agent projects. Bootstraps new AGENTS.md with self-improvement meta-rules, structures sections for clean rule placement, audits and prunes existing files against an instruction budget, performs end-of-session reflection to capture learnings, and proactively proposes AGENTS.md updates when corrections or conventions are discovered mid-session. Use when setting up AGENTS.md, adding auto-improvement to an existing AGENTS.md, pruning or auditing AGENTS.md, performing end-of-session reflection, or when the user mentions auto-improving, self-improving, or maintaining agent instructions. |
| [benchmarking-with-hyperfine](skills/benchmarking-with-hyperfine) | Designs, runs, interprets, and reports trustworthy command-line benchmarks using hyperfine. Chooses warmups, run counts, lifecycle hooks, shell control, parameter sweeps, exports, noise controls, and CI/Bencher integration. Use when benchmarking CLI commands or builds, comparing implementations, checking performance regressions, tuning hyperfine flags, or interpreting hyperfine JSON/Markdown results. |
| [grill-me](skills/grill-me) | Interviews the user in live chat to pressure-test a plan, idea, belief, argument, or decision and return a decision brief for confirmation. Use when the user says ‘grill me’, asks for a probing interview, or wants to answer questions to test their thinking. Not for routine clarification, comprehension quizzes, independent recommendations or reviews, approval verdicts, or requests primarily for a specification (such as an example map, acceptance scenarios, or a lifecycle model) or implementation. |
| [markdown-section-summarizer](skills/markdown-section-summarizer) | Summarizes Markdown files section-by-section with strict sentence budgets derived from source section length. Use when you need deterministic per-section summary quotas, inventory-first workflows, and mechanical verification that each section has exactly floor(sqrt(n)) summary sentences. |
| [obsidian-best-practices](skills/obsidian-best-practices) | Guides setting up, configuring, and organizing Obsidian vaults for software engineers — folder structure, plugins, templates, Git backup, Dataview queries, and AI integrations. Also creates and edits Obsidian vault files following best practices for frontmatter schemas, wikilinks, Templater syntax, Dataview code blocks, and Canvas JSON. Use when setting up a new vault, recommending plugins, creating note templates, writing Dataview queries, configuring Git sync, advising on vault organization, or generating Obsidian-compatible Markdown files. |
| [quizzing-before-approving](skills/quizzing-before-approving) | Administers a structured comprehension quiz on a scoped code change to verify the reviewer genuinely understands it before approving or merging. Generates 5–7 questions in three batched rounds using a fixed rubric (restatement, alternatives, invariant, failure-mode, scope, targeted trickiest lines), grades strictly, provides context without revealing answers on failures, and loops until the user passes. Use when the user wants to be quizzed on a diff, wants to verify their understanding before merging or approving AI-generated code, wants a comprehension check before approving, or says things like "quiz me on this change", "test my understanding of this diff", "quiz before approve", or "quiz me before I merge. |
| [using-git-notes-for-ai-context](skills/using-git-notes-for-ai-context) | Reads, writes, and configures git notes and trailers for AI agent context — attribution, decision reasoning, prompts, and CI/CD metadata. Sets up namespace conventions, hook automation, team sync, and compliance. Use when storing AI attribution in git, setting up git notes for AI tracking, querying constraints or directives before modifying code, configuring notes sync for a team, choosing between git notes and trailers, or when the user mentions git notes, git trailers, AI attribution, AI provenance, Lore protocol, or decision context in commits. |
| [writing-agent-skills](skills/writing-agent-skills) | Creates, reviews, and iterates on Agent Skills (the open, cross-platform format for extending AI agents). Scaffolds new skill directories, writes SKILL.md files with proper frontmatter and body structure, applies progressive disclosure, reviews existing skills for anti-patterns, and guides testing workflows. Use when the user asks to create a skill, write a SKILL.md, review or improve an existing skill, or structure agent instructions. |

### Diagramming & Visualization

| Artifact | Description |
|----------|-------------|
| [building-production-blender-assets](skills/building-production-blender-assets) | Builds one reusable 3D model in Blender from a brief, references or authorized geometry. Produces a reproducible Python build, editable .blend, verified GLB and review evidence. Use when clarifying or building a 3D asset such as a prop, articulated assembly, creature or character with requested rigs or expressions. Excludes entire environments, one-off shots and stand-alone repairs or inspections. |
| [creating-c4-diagrams](skills/creating-c4-diagrams) | Creates and reviews C4 software architecture diagrams for modeling, abstraction, and notation quality. Produces Structurizr DSL or Mermaid C4 source. Use when choosing a C4 view, modeling systems and containers, checking C4 boundaries or relationships, or explaining an existing C4 model. Not for proving a documented topology matches a deployed release or investigating architecture drift. |
| [maintaining-software-architecture-diagrams](skills/maintaining-software-architecture-diagrams) | Audits claims in maintained software architecture diagrams against independent evidence for a stated scope, revision, and lifecycle state. Use when checking whether a C4 or other architecture view accurately reflects implementation or deployment, reviewing architecture impact in a PR, defining a view contract or conformance check, or reconciling diagram drift. Reports whether the claim is safe to rely on and verifies requested local fixes. Not for C4 notation, diagram layout, or architecture decisions alone. |
| [mermaid-sequence-diagrams](skills/mermaid-sequence-diagrams) | Generates, reviews, and fixes Mermaid-only sequence diagrams following syntax rules and best practices. Use when creating Mermaid sequence diagrams from system descriptions, reviewing existing Mermaid sequence diagrams for correctness, fixing parse errors, or refactoring large Mermaid sequence diagrams into focused sub-diagrams. Covers participants, arrows, activations, control flow, notes, styling, and common anti-patterns. |
| [rendering-clean-diagrams](skills/rendering-clean-diagrams) | Generates clean, readable general-purpose diagrams from text DSLs (Mermaid, D2, Graphviz, PlantUML), chooses suitable layout engines, and runs validation/render loops to produce embeddable SVG/PNG/Markdown outputs. Use when asked to render a flowchart, ERD, dependency graph, mindmap, network graph, architecture sketch, basic sequence diagram, or state diagram from supplied or agreed behavior. Not for deciding lifecycle rules, explicit C4 modeling, or deep Mermaid sequence-specific syntax work. |

### Editing & Publishing

| Artifact | Description |
|----------|-------------|
| [applying-practical-typography](skills/applying-practical-typography) | Applies and reviews professional typography rules based on Butterick's Practical Typography. Covers characters and symbols (curly quotes, dashes, ellipses, nonbreaking spaces), text formatting (bold/italic, caps, kerning, letterspacing, color), body text settings (point size, line spacing, line length, indents, hyphenation), page layout (margins, headings, tables, lists, columns), font selection (professional vs system fonts, mixing, alternate figures), and document-specific guidance (emails, presentations, résumés, research papers, business cards, letterhead, websites). Use when generating or reviewing text for documents, web pages, presentations, or any formatted output, when the user asks about typography rules, when checking for common typography mistakes (straight quotes, double spaces, bad fonts, improper dashes), or when setting up document styles and layouts. |
| [gating-outbound-prose](skills/gating-outbound-prose) | Designs, implements, and audits release gates for agent-written outbound prose. Covers private staging, evidence-based English and German review, rendered-artifact checks, and handoff to a trusted publisher. Use when asked for an explicit release-readiness decision on a specific delivery packet, when designing or testing a prose release gate, or when investigating mismatched clearance or reviewer regressions. Drafting, copyediting, code review, merge approval, or posting alone is not a release-gate task. |
| [humanizing-prose](skills/humanizing-prose) | Rewrites and reviews prose so it sounds written by a specific human rather than generic AI output. Preserves meaning, facts, language, and audience while removing common AI tells and improving voice, specificity, restraint, rhythm, and reader trust. Use when humanizing AI-generated text, editing drafts, matching a writing sample, checking for AI-sounding prose, or revising essays, posts, docs, reports, emails, documentation copy, product copy, and multilingual prose in the source language. |

### Modular Design

| Artifact | Description |
|----------|-------------|
| [applying-vertical-slice-architecture](skills/applying-vertical-slice-architecture) | Designs, reviews, and migrates codebases using Vertical Slice Architecture (VSA) — organizing by business capability instead of technical layer. Produces slice boundaries, folder structures, sharing strategies, and migration plans. Use when designing a new VSA codebase, reviewing an existing VSA codebase for anti-patterns, migrating from layered architecture to vertical slices, deciding slice granularity or folder organization, handling shared code across slices, or when the user mentions vertical slices, feature folders, or organizing by use case. |
| [designing-deep-modules](skills/designing-deep-modules) | Guides designing, reviewing, and refactoring modules for depth — maximizing functionality hidden behind minimal interfaces. Analyzes module boundaries, identifies shallow modules and classitis, applies deep module heuristics (pull complexity downward, define errors out of existence, design for the common case), and produces refactoring plans. Covers information hiding, leaky abstractions, and abstraction boundaries based on Ousterhout's A Philosophy of Software Design. Use when designing module interfaces, reviewing code for shallow abstractions, refactoring pass-through layers, evaluating API surface area, reducing interface complexity, or applying deep module principles at any scale (functions, classes, packages, services, APIs). |
| [designing-for-removability](skills/designing-for-removability) | Designs software features to be removable and reviews architecture proposals or code changes for deletability. Rehearses the future removal of one behavior to recommend feature boundaries, dependency direction, explicit wiring, and lifecycle ownership. Use when designing for removability, sketching a future removal diff, or reviewing whether an optional feature can be removed without breaking surviving behavior. Not for executing a retirement or general pull request review. |

### Product & Planning

| Artifact | Description |
|----------|-------------|
| [communicating-feature-lifecycles](skills/communicating-feature-lifecycles) | Drafts a shared product–engineering lifecycle spec for one business object. Chooses a state diagram or transition table to show allowed events and observable outcomes. Use when asked to decide or document feature states, status transitions, or state-dependent behavior as requirements. Not for rendering an already specified model, writing acceptance scenarios, implementing a state machine, or drawing a UI flow. |
| [slicing-pbis](skills/slicing-pbis) | Slices, reviews, and writes product backlog items (PBIs) using priority-ordered quality characteristics (Valuable > Completable > Negotiable > Independent > Commensurate > Small), vertical slicing, and the splitting meta-pattern. Produces well-formed, commensurately sized PBIs with binary acceptance criteria. Use when splitting large PBIs or user stories, reviewing backlog items for quality, writing new PBIs from requirements, refining a product backlog, decomposing epics into stories, or when the user mentions PBI slicing, story splitting, backlog refinement, or vertical slices. |
| [writing-okrs](skills/writing-okrs) | Writes, refines, and evaluates Objectives and Key Results (OKRs) for any team or org size. Applies a structured quality rubric (6 Objective dimensions, 8 Key Result dimensions), enforces committed vs. aspirational tagging, catches the necessary-but-not-sufficient trap, detects 20 named anti-patterns by severity, and produces complete OKR documents with baselines, targets, metric definitions, and initiative separation. Use when drafting new OKRs, improving or refining draft OKRs, scoring OKRs against a quality rubric, auditing an OKR program for anti-patterns, running planning-week reviews, or when the user mentions OKRs, key results, quarterly goals, objectives, Q1/Q2/Q3/Q4 goal-setting, or OKR planning. |
| [writing-project-status-reports](skills/writing-project-status-reports) | Writes and reviews formal project health reports using red/amber/green indicators, evidence, and exception-based reporting. Use when preparing weekly, monthly, milestone, or sprint reports or executive summaries of project health, defining RAG thresholds, or choosing reporting cadence. Not for one-off notices that only announce a change. |

### Research & Web

| Artifact | Description |
|----------|-------------|
| [preventing-search-smuggling](skills/preventing-search-smuggling) | Prevents search smuggling and confirmation bias by separating evidence discovery from hypothesis checks. Use when gathering or selecting evidence to evaluate a claim, explain a trend, compare options, or estimate a benchmark, prevalence, percentile, or distribution. Not for routine lookups or finding a single example or counterexample. |
| [searching-and-extracting-web-with-parallel-cli](skills/searching-and-extracting-web-with-parallel-cli) | Runs Parallel CLI web search and URL extraction in non-interactive, text-first mode for AI agents. Chooses between `parallel-cli search` and `parallel-cli extract`, applies fast defaults, and adds source/date filters when needed. Use when the user asks to discover current web sources, gather citations from specific domains, or extract targeted information from known URLs. |
| [using-lightpanda](skills/using-lightpanda) | Operates Lightpanda, a Zig-based headless browser with no rendering pipeline, as an AI agent's browser tool via native MCP or CDP. Covers MCP tool selection (goto, markdown, semantic_tree, interactiveElements, structuredData, click, fill), output mode strategy, the observe-decide-act loop, actions grounded in node IDs, token-efficient page reading, and Chrome fallback triggers. Use when tasks require interactive or stateful web navigation on JS-heavy sites (multi-step flows, form fill/click actions, DOM-aware extraction by node ID), or when the user explicitly asks to use Lightpanda. |

### System Architecture

| Artifact | Description |
|----------|-------------|
| [applying-composition-over-inheritance](skills/applying-composition-over-inheritance) | Evaluates object-oriented designs to choose composition, inheritance, or algebraic data types. Produces decision rationales, refactoring plans, and review guardrails that reduce fragile base classes and subclass explosion. Use when reviewing class hierarchies, deciding between extends vs interfaces, refactoring inheritance-heavy code, introducing dependency-injected collaborators, or defining team conventions for object modeling. |
| [assessing-platform-scalability](skills/assessing-platform-scalability) | Performs end-to-end platform scalability assessments using a phased methodology, maturity scoring model, risk classification, and prioritized remediation planning. Produces structured scalability reports with evidence, scorecards, and actionable roadmaps, plus optional executive summaries and incident runbook drafts. Use when evaluating whether a system can handle growth, diagnosing scaling bottlenecks, preparing technical due diligence, designing load or resilience validation plans, or building a scalability improvement strategy. |
| [balancing-coupling](skills/balancing-coupling) | Analyzes codebases and software designs for unbalanced coupling, classifies coupling by strength, distance, volatility, and connascence, identifies when not to decouple, and produces prioritized refactoring or enforcement plans. Use when reviewing coupling, decoupling modules, reducing dependencies, improving modularity, setting module or service boundaries, untangling legacy systems, addressing shared databases, synchronous call chains, circular dependencies, or adding TypeScript/JavaScript dependency-boundary checks. |
| [designing-backend-error-messages](skills/designing-backend-error-messages) | Designs backend API error contracts with a REST-default approach using RFC 9457 Problem Details, stable machine-readable codes, retry semantics, validation error payloads, observability, and security-safe messaging. Reviews existing error handling against a binary rubric and proposes concrete fixes. Produces optional artifacts such as errors.yaml entries, Problem Details examples, OpenAPI fragments, and runbook templates. Use when creating or revising backend error responses, auditing API error quality, mapping status/code behavior, or documenting error handling for REST, gRPC, GraphQL, and async services. |
| [designing-read-only-anti-corruption-layers](skills/designing-read-only-anti-corruption-layers) | Designs and reviews read-only anti-corruption layers (ACLs) that translate legacy, database, file-export, or supplier API data into a consumer-owned domain model. Produces read contracts, rules for missing data, and release checks for privacy, revocation, and freshness. Use when an external read integration has different meanings for keys, statuses, absence, or access, or when reviewing a consumer-owned projection for safe reconciliation. Not for generic client adapters, write-side integration, or access-control lists. |
| [designing-system-of-record-write-back](skills/designing-system-of-record-write-back) | Designs a write-back contract for one entity type in one external system of record with other writers. Defines ownership, durable commands, conflict and retry rules, and acceptance scenarios. Use when designing how portal edits, creates, or deletes reach an upstream system, including the write side of bidirectional sync. Not for read-only projections, multi-source fan-out, code review, or release approval. |
| [designing-ubiquitous-language](skills/designing-ubiquitous-language) | Designs and reviews ubiquitous language in domain-driven design (DDD). Traces disputed business terms and rules through bounded contexts, ownership, public contracts, consumer mappings, and executable examples. Use when mapping meanings such as customer, available, or sold; reviewing a change in contract or metric semantics; or migrating away from a shared enterprise canonical business model. Not a general architecture or pull-request review. |
| [making-software-architecture-decisions](skills/making-software-architecture-decisions) | Guides consequential software architecture decisions using business drivers, quality scenarios, realistic alternatives, experiments, stakeholder advice, and revisit triggers. Use when comparing product or platform designs, deciding cross-team service or data boundaries, evaluating a shared developer platform, resolving architectural disagreement, or planning an architecture decision workshop. Not for reversible team-local implementation choices, ADR formatting, or pull request review. |
| [threat-modeling](skills/threat-modeling) | Produces structured threat models for software systems using STRIDE on data flow diagrams. Generates DFDs with trust boundaries, identifies threats per element, scores risks, and defines concrete mitigations. Outputs a complete threat model Markdown document through phased, interactive delivery. Use when threat modeling a system, analyzing security threats, identifying attack surfaces, performing STRIDE analysis, assessing security risks in architecture, creating a threat model document, or when the user mentions threat model, attack surface, trust boundaries, STRIDE, or security risk analysis. |

### Test Strategy & Reliability

| Artifact | Description |
|----------|-------------|
| [designing-reliable-tests](skills/designing-reliable-tests) | Diagnoses slow or flaky automated tests, designs hermetic tests, and hardens required CI gates without weakening coverage. Produces root-cause findings, verified fixes, and adoption plans. Use when investigating test isolation, quarantining flaky tests, enforcing first-attempt CI verdicts, speeding up PR checks or sharding, configuring Playwright first-failure traces or HAR replay, or reviewing GitHub Actions merge queues and required PostgreSQL migration checks or mixed-version rollouts. Not for routine test authoring or product performance benchmarking alone. |
| [tdd-with-llm-agents](skills/tdd-with-llm-agents) | Enforces strict red/green/refactor TDD discipline when writing code. Guides the agent through one-test-at-a-time cycles, prevents test subversion, and ensures minimal implementation. Use when writing code with TDD, doing test-driven development, implementing features test-first, or when the user mentions red/green TDD, failing tests first, or test-driven workflow. |
<!-- SKILLS:END -->

## Extensions

Install any extension package from this repo by pointing `pi install` at the extension directory.

<!-- EXTENSIONS:START -->
| Name | Description |
|------|-------------|
| [pi-extension-agent-comment-watcher](extensions/pi-extension-agent-comment-watcher) | Pi extension that reports explicit-path @agent review comments into the active session |
| [pi-extension-brave-llm-context](extensions/pi-extension-brave-llm-context) | Brave LLM Context web-grounding tool for Pi |
| [pi-extension-code-last](extensions/pi-extension-code-last) | Pi extension that opens the last assistant message in VS Code |
<!-- EXTENSIONS:END -->

## Claude Code Plugins

These are Claude Code plugins, not Pi extensions; `pi install` does not apply.

- [claude-pi-queue](plugins/claude-pi-queue) — holds follow-up messages until Claude Code finishes its current turn. See its README for setup.

## Prompts

<!-- PROMPTS:START -->
| Name | Description |
|------|-------------|
| [exec-plan](prompts/exec-plan.md) | Use full ExecPlan guidance and template to draft or refine a living execution plan. |
| [missing-tools](prompts/missing-tools.md) | Capture missing tools that would improve research speed and quality, then write requirements/context to MISSING_TOOLS.md. |
| [retro](prompts/retro.md) | Investigate a coding-agent session and propose evidence-backed improvements |
| [review-maintainability](prompts/review-maintainability.md) | Review code for long-term maintainability, simplicity, and removal opportunities. |
<!-- PROMPTS:END -->

<!-- Run `.scripts/gen-index.sh` to regenerate the index. -->
