# Diagram Patterns by Type

## Table of Contents

- [Flowcharts](#flowcharts)
- [Basic Sequence Diagrams (General)](#basic-sequence-diagrams-general)
- [Architecture/System Diagrams (Non-C4)](#architecturesystem-diagrams-non-c4)
- [Entity-Relationship Diagrams (ERD)](#entity-relationship-diagrams-erd)
- [State Machine Diagrams](#state-machine-diagrams)
- [Mindmaps and Tree Diagrams](#mindmaps-and-tree-diagrams)
- [Knowledge Graphs / Network Diagrams](#knowledge-graphs--network-diagrams)
- [Cross-Type Readability Rules](#cross-type-readability-rules)

---

## Flowcharts

**Default tool**
- Mermaid for GitHub-native output
- D2 for rendered artifacts

**Generation rules**
1. Set one dominant direction (`TB`/`LR`, or `direction: down`).
2. Keep node budget small (3-5 by default).
3. Use decision nodes only when an actual branch exists.
4. Merge branches intentionally; avoid gratuitous reconvergence.

**Mermaid pattern**

```mermaid
flowchart TB
  A[Start] --> B{Condition}
  B -->|Yes| C[Action A]
  B -->|No| D[Action B]
  C --> E[End]
  D --> E
```

**D2 pattern**

```d2
direction: down
A: Start
B: Condition?
C: Action A
D: Action B
E: End
A -> B
B -> C: Yes
B -> D: No
C -> E
D -> E
```

**Avoid**
- Bidirectional arrows in process flows
- Multiple crossing branches in a single small chart
- Node labels with parser-breaking punctuation unless quoted

---

## Basic Sequence Diagrams (General)

**Default tool**
- Mermaid when GitHub-native Markdown rendering is required
- PlantUML when UML-style sequence notation is explicitly requested

**Generation rules**
1. Explicitly declare participants.
2. Keep participants to ~3-5 unless user requests more.
3. Keep each message label short and action-oriented.
4. Keep the timeline short; split long interactions into phases.

**Mermaid pattern**

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Service
  participant D as Database
  C->>S: POST /users
  S->>D: INSERT user
  D-->>S: OK
  S-->>C: 201 Created
```

**Avoid**
- Too many participants in one timeline
- Messages that encode full payloads inline
- Unexplained mixing of sync/async semantics

**Scope note**
This reference intentionally stays at the basic sequence level. Advanced Mermaid sequence semantics (detailed control-flow blocks, activation auditing, and parser-level troubleshooting) are out of scope for this skill.

---

## Architecture/System Diagrams (Non-C4)

**Default tool**
- D2

**Scope note**
Use this pattern for general architecture sketches, not formal C4 level modeling.

**Generation rules**
1. Group nodes by layer/domain (frontend, backend, data, external).
2. Show cross-layer communication explicitly.
3. Keep labels functional (component purpose + protocol if needed).
4. Prefer layered direction (`down` or `right`).

**D2 pattern**

```d2
direction: down

frontend: Frontend {
  web: Web App
  mobile: Mobile App
}

backend: Backend {
  api: API Gateway
  auth: Auth Service
}

data: Data {
  db: Primary DB
}

frontend.web -> backend.api: HTTPS
frontend.mobile -> backend.api: HTTPS
backend.api -> backend.auth: token verify
backend.auth -> data.db: read/write
```

**Avoid**
- Flat ungrouped architecture blobs
- Every node connected to every other node
- Mixed abstraction levels in one diagram

---

## Entity-Relationship Diagrams (ERD)

**Default tool**
- Mermaid `erDiagram` for simple cases
- D2 with table-style nodes for custom styling/pipelines

**Generation rules**
1. Model entities first, relationships second.
2. Encode cardinality explicitly.
3. Split by bounded context if >5 entities.

**Mermaid pattern**

```mermaid
erDiagram
  USER ||--o{ ORDER : places
  ORDER ||--|{ LINE_ITEM : contains
  PRODUCT ||--o{ LINE_ITEM : appears_in
```

**Avoid**
- Missing cardinalities
- Relationship verbs that do not describe domain meaning
- Giant all-domain ERDs in one panel

---

## State Machine Diagrams

**Default tool**
- Mermaid `stateDiagram-v2` for GitHub-native output
- PlantUML for requested UML state notation
- D2 for standalone rendered output when no other format is specified

**Generation rules**
1. Mark known initial and terminal states. Use single outlines for nonterminal states. If no terminal state is specified, omit end nodes and final-state markers such as double circles.
2. Label transitions with the supplied triggers, guards, and effects. Put long qualifications in a note keyed to the transition rather than dropping them.
3. Adjust layout or split views if complex; don’t remove required states or transitions.

**Mermaid pattern**

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Processing: submit
  Processing --> Success: ok
  Processing --> Error: fail
  Error --> Idle: retry
  Success --> [*]
```

**Avoid**
- Unlabeled transitions
- Hidden terminal states
- Transition lines that imply impossible loops

---

## Mindmaps and Tree Diagrams

**Default tool**
- Mermaid `mindmap` for quick docs
- Graphviz `dot` for precise trees

**Mermaid pattern**

```mermaid
mindmap
  root((Project))
    Planning
      Requirements
      Timeline
    Execution
      Development
      Testing
    Delivery
      Deployment
      Monitoring
```

**Graphviz tree pattern**

```dot
digraph {
  rankdir=TB
  node [shape=box]
  Root -> {A B C}
  A -> {A1 A2}
  B -> {B1}
}
```

---

## Knowledge Graphs / Network Diagrams

**Default tool**
- Graphviz `neato`/`fdp` (force-directed)

**Generation rules**
1. Use undirected `graph` with `--` edges unless direction is meaningful.
2. Enable anti-overlap options.
3. Prioritize cluster readability over strict flow.

**Graphviz pattern**

```dot
graph {
  layout=neato
  overlap=false
  node [shape=ellipse]
  "Machine Learning" -- "Neural Networks"
  "Machine Learning" -- "Decision Trees"
  "Neural Networks" -- "Deep Learning"
  "Deep Learning" -- "Transformers"
  "Transformers" -- "LLMs"
}
```

---

## Cross-Type Readability Rules

Apply these rules to every diagram type:

1. Keep one primary message per diagram.
2. Keep node count small unless user explicitly requests broad coverage.
3. Prefer short labels; move detail to surrounding text.
4. Enforce a dominant reading direction where applicable.
5. Split complex diagrams into focused sub-diagrams.
6. Validate rendering before presenting output.
7. If output is ambiguous, ask one clarifying question before expansion.
