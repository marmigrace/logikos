<p align="center"><img src="assets/nexus-overview.svg" alt="Logikos Nexus: five product families with Hub across them, and a synthetic Bank as a reference" width="900"></p>

# Logikos Nexus

**Architecture and delivery you can verify, with AI as an optional extra rather than a dependency.**

Logikos Nexus is a design and engineering programme for helping architects and delivery teams keep architecture, data and platform decisions consistent, evidenced and reviewable. It is aimed at small teams who need a clear answer to *"what do we have, what does it connect to, and what changes if we alter it?"*

> **Status: design stage.** Nothing here is released, sold or offered as a service. This repository is a showcase of the approach, run by one founder.

## Who it helps

- **Architects** who maintain models, diagrams and decisions that drift out of date.
- **Data and integration teams** who need an inventory of interfaces and lineage they can trust.
- **Delivery leads** who want each change tied to a requirement, a design, evidence and a human approval.

## What Nexus is

| Family | Purpose |
|---|---|
| **Hub** | Governance, portfolio, value tracking and assurance across the others |
| **AI** | Grounded, evaluated assistance: agents, skills and workflows, always optional |
| **Architect** | Architecture as Code: enterprise models, impact analysis, editable generated diagrams |
| **Data** | Discovery of interfaces, datasets and lineage; data contracts; reconciliation |
| **Platform** | Shared engineering, security, release and operations foundations |

Each family is designed to be usable on its own; choosing one never requires buying another.

**Logikos Bank** is a synthetic reference enterprise used to test and demonstrate the families. It is not a product and not a bank: it contains invented data only and makes no regulatory claims.

**First planned increment, Nexus Discover:** read an API description, produce a deterministic integration inventory, link it to an enterprise model and report the impact of a change, with evidence.

## Principles

1. **Deterministic first.** If a script, schema or rule does the job reliably, use it. AI may propose and explain; it never changes a rule result.
2. **AI optional.** Every capability has a non-AI path and works with AI switched off.
3. **Evidence before claims.** Results come with the commands, versions and outputs that produced them.
4. **Human approval gates.** Design acceptance and engineering readiness each need explicit sign-off. Nothing merges or ships automatically.
5. **Simple and cheap to run.** Managed services over self-hosted; modules over distributed systems.
6. **Industry neutral.** Industry knowledge arrives as reusable extensions, not forks.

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
