<p align="center"><img src="assets/nexus-overview.svg" alt="Logikos Nexus: five product families, Hub (govern), AI (understand), Architect (design), Data (connect) and Platform (build)" width="900"></p>

# Logikos Nexus

*Build what you need. Connect what you have. Transform with confidence.*

**Architecture and delivery you can verify, with AI as an optional extra rather than a dependency.**

Logikos Nexus is a modular design and engineering programme that aims to connect enterprise decisions to engineering outcomes, with traceability from business intent through to implementation and evidence. It helps architects and delivery teams keep architecture, data and platform decisions consistent, evidenced and reviewable. It is aimed at small teams who need a clear answer to *"what do we have, what does it connect to, and what changes if we alter it?"*

> **Status: design stage.** Nothing here is released, sold or offered as a service. This repository is a showcase of the approach, run by one founder.

## Who it helps

- **Architects** who maintain models, diagrams and decisions that drift out of date.
- **Data and integration teams** who need an inventory of interfaces and lineage they can trust.
- **Delivery leads** who want each change tied to a requirement, a design, evidence and a human approval.

## What Nexus is

| Family | In a word | Purpose |
|---|---|---|
| **Hub** | Govern | Governance, portfolio, value tracking, obligations and assurance across the others |
| **AI** | Understand | Grounded, evaluated assistance: knowledge, agents, skills and workflows, always optional |
| **Architect** | Design | Architecture as Code: enterprise models, impact analysis, scenarios, conformance, editable generated diagrams |
| **Data** | Connect | Discovery of interfaces, datasets and lineage; data contracts; reconciliation; reporting equivalence |
| **Platform** | Build | Shared engineering, security, release and operations foundations |

Each family is designed to be usable on its own; choosing one never requires buying another.

**Logikos Bank** is a synthetic reference enterprise used to test and demonstrate the families. It is not a product and not a bank: it contains invented data only and makes no regulatory claims.

## Problems it addresses

| Enterprise problem | Intended outcome |
|---|---|
| Fragmented enterprise knowledge | Connected, searchable and governed knowledge |
| Architecture documents going out of date | Version-controlled, machine-readable architecture |
| Manual governance and approvals | Policy-driven assurance with verifiable evidence |
| Business and technology decisions that drift apart | Traceability from business intent to engineering |
| Legacy systems and technical debt | Evidence-driven modernisation planning |
| Poor understanding of system dependencies | Discovery and impact analysis |
| Uncontrolled AI adoption | Governed, measurable and replaceable AI capabilities |
| Data migration complexity | Mapping, reconciliation and quality validation |
| Inconsistent engineering practices | Reusable patterns and automated controls |
| Limited visibility of transformation value | Measurable outcomes linked to investment |

These are design intentions, not delivered results.

## What Nexus is not

| Not intended to be | Instead |
|---|---|
| Another general-purpose AI chatbot | Governed enterprise intelligence |
| Another generic architecture repository | Executable architecture with engineering traceability |
| A replacement for all enterprise applications | A layer that connects the ones you already have |
| A cloud provider | A portable engineering platform |
| A replacement for established data platforms | Discovery, integration and assurance around them |
| A collection of prompts and AI skills | An engineered, tested and supportable product |

## How it fits together

<p align="center"><img src="assets/nexus-composition.svg" alt="Offerings are bundles of capabilities, which rely on shared foundations; industry packs plug in as declarative content" width="900"></p>

The diagram shows three layers. **Offerings** are what a customer chooses. They bundle **capabilities**, and capabilities rely on **shared foundations**. Industry packs plug in beside them as data, not code.

### Capability catalogue

Twenty-five capabilities, each with one owner and a non-AI path. Five use no AI at all.

| Family | Capabilities |
|---|---|
| **Hub** | Portfolio and roadmap · Technology investment and value · Obligation and regulatory intelligence · Risk, approval and assurance records · Transformation management |
| **AI** | Knowledge intelligence · Agent and workflow engineering · AI governance · AI evaluation · AI cost and value |
| **Architect** | Enterprise modelling and import · Solution design · Conformance assurance · Dependency and impact analysis · Transition and merger scenarios |
| **Data** | Integration and data inventory · Contract and drift intelligence · Migration reconciliation · Reporting equivalence · Data governance and quality rules |
| **Platform** | Software delivery and DevSecOps · Cloud engineering and Infrastructure as Code · Security engineering · Operational assurance · Platform modernisation tooling |

### Shared foundations

Ten mechanisms that capabilities reuse. They are logical boundaries, not separate services or databases.

| Foundation | What it guarantees |
|---|---|
| Identity and tenancy | Every call carries tenant and enterprise scope; cross-scope access fails closed |
| Entitlement | Deterministic answer to "what may this tenant run?" |
| Evidence | Append-only, digest-bound results and approvals tied to exact revisions |
| Catalogue | Known capabilities, versions and compatible releases |
| Policy | Permissions enforced by credentials and boundaries, never by prompt wording |
| Knowledge | Source and claim records with scoped retrieval, freshness and conflicts |
| Model access | One controlled port for AI calls, off by default |
| Enterprise model | Versioned entities and relationships with deterministic compare and impact |
| Execution | Bounded jobs with limits, retries and idempotency |
| Observability | Correlated logs, traces and cost signals |

### Composition without forced dependencies

- A capability declares what it **requires** and what it merely **can use**. AI is never required, so everything works with AI switched off.
- Required links between capabilities are acyclic and checked by a script.
- When an offering includes a capability, the capability's own required dependencies come with it. A customer never has to buy another family to satisfy a technical dependency.
- Internal-only capabilities are never sold on their own.
- Every family has at least one standalone offering built from its own capabilities.

### Illustrative compositions

Families combine like building blocks into different offerings. **Nexus Discover** is the candidate first offering: Data inventory, Architect model and impact analysis, and Hub assurance. The others below are **illustrative only. They are not committed, not scheduled and not planned for build yet.**

| Illustrative offering | Built from |
|---|---|
| Nexus Discover (candidate first offering) | Data, Architect, Hub |
| Nexus Architecture | Architect, Hub |
| Nexus AI Governance | AI, Hub |
| Nexus Modernise | Architect, Data, Platform, Hub |
| Nexus Enterprise | All five families |

AI can augment any of these without becoming a required dependency.

### Industry extension model

One common core, with industry specialisation as configurable extensions rather than separate platforms. Industry knowledge arrives as **packs**, never forks. A pack is versioned, reviewed and pinned by digest, and contains data and declarative rules only: terminology, models, obligations, reference patterns, workflow definitions, templates and synthetic test fixtures. It contains no executable code.

Nexus has no route to operational-technology or safety-critical systems. That boundary is structural, so packs cannot widen it.

<p align="center"><img src="assets/nexus-industries.svg" alt="Nexus Core with industry extensions: banking and rail as synthetic reference scenarios, other sectors research only" width="900"></p>

| Sector | Status |
|---|---|
| Banking | Synthetic reference scenario (Logikos Bank) |
| Rail | Minimal synthetic demo scenario |
| Transport, infrastructure, telecoms, mining, utilities | Research and future opportunities only. Not products. |

## Roadmap order

The order matters more than the dates. Each phase starts only after the previous one is accepted with evidence.

1. **Foundations:** governance, common contract, shared checks and a reproducible delivery path.
2. **Nexus Discover (first):** read authorised, synthetic API, SQL and lineage artefacts. Produce an interface and dataset inventory, link it to an enterprise model, report the impact of a change, and bundle evidence a reviewer can verify offline. Human-readable reports and editable diagrams come with it.
3. **Reconciliation and assurance:** independent, deterministic checks of migrated data against expected results, plus architecture conformance.
4. **Pilot readiness:** reporting equivalence, scenarios, a minimal API and read-only portal, only if customer conversations support it.
5. **Commercial readiness and enterprise scale:** later, and only when evidence and demand justify it.

Customer conversations come before substantial investment in Discover. Transformation and Assure bundles, broader banking and hosted services are deliberately not built early.

## Principles

1. **Deterministic first.** If a script, schema or rule does the job reliably, use it. AI may propose and explain; it never changes a rule result.
2. **AI optional.** Every capability has a non-AI path and works with AI switched off.
3. **Evidence before claims.** Results come with the commands, versions and outputs that produced them.
4. **Human approval gates.** Design acceptance and engineering readiness each need explicit sign-off. Nothing merges or ships automatically.
5. **Simple and cheap to run.** Managed services over self-hosted; modules over distributed systems.
6. **Industry neutral.** Industry knowledge arrives as reusable packs, not forks.
7. **Everything as code where practical.** Architecture, policies, contracts and tests are version-controlled.
8. **Open standards and replaceable parts.** Prefer established specifications; AI models, cloud providers and adapters stay swappable.
9. **Human accountability.** AI assists decisions; it does not replace the accountable person.

## How it is verified

- Standards are written as small machine-readable records and checked by scripts where a check can be deterministic; where it cannot, the record says so and a person decides.
- Financial and reconciliation outcomes are meant to be judged deterministically against independently established expected results.
- Simulated reviewers are not treated as independent assurance; the actual reviewer and its limits are recorded.

## Examples

- [Standards record](examples/standard-record.yaml): a sanitised, illustrative example. The format may change.
- [Synthetic Bank scenario](examples/bank-scenario.md): tracing the impact of a payments API change, with invented data.

## Limitations

- Design stage: no released product, no production use, no customers.
- One founder, so capacity is limited and scope is deliberately small.
- No independent accounting or security assurance has been obtained.
- Market demand, pricing and willingness to pay are untested; discovery conversations come first.
- Cloud-neutral by design, with Azure planned first. Nothing is deployed.

## Get involved

I would like a few conversations with architects and data and delivery leads about how they handle this today. Open an issue titled **"Conversation"** with a line about your context, or leave feedback the same way.

## Licence and contributions

No licence has been chosen yet, so all rights are reserved. Contributions are not being accepted yet.
