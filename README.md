<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.svg">
  <img src="assets/readme/hero-light.svg" width="100%" alt="Logikos Nexus: know what you have, see what a change will break, and prove it. A change sits at the centre of rings showing its blast radius across APIs, ledgers, batch jobs and data feeds, and the result is proof a person can check. AI drafts and explains; deterministic code decides pass or fail.">
</picture>

<h1 align="center">Logikos Nexus</h1>

<p align="center">
  <img src="https://img.shields.io/badge/status-design%20stage-2B6A8F?style=flat-square" alt="Status: design stage">
  <img src="https://img.shields.io/badge/AI-on%20a%20deterministic%20baseline-2E7D5B?style=flat-square" alt="AI on a deterministic baseline">
  <img src="https://img.shields.io/badge/data-synthetic%20only-5B6773?style=flat-square" alt="Data: synthetic only">
  <img src="https://img.shields.io/badge/licence-all%20rights%20reserved-5B6773?style=flat-square" alt="Licence: all rights reserved">
</p>

**Logikos Nexus is a design for helping architects and engineers work out what a proposed change could break.**

**Status:** Active, at design stage. This repository contains design notes, diagrams and synthetic examples. There’s no application to install, no customers and no product for sale. See [Honest limits](#honest-limits).

**Who it's for:** architects, data and integration teams, and delivery leads. This is a design to discuss, not software to adopt.

If a payments API loses a field, what quietly breaks? The API still works. Does the job that matches payments to invoices still work too?

That’s where I’d start. In the [fictional bank scenario](examples/bank-scenario.md), the design links an interface to the applications and business processes that depend on it. A reviewer could follow each link back to the source and see what the team still needs to confirm.

That’s **Architecture as Code** in this design. The relationships live in versioned records. A change to a contract can be compared with those records, and a diagram can show the result.

[Walk through the proposed change](#where-id-start-nexus-discover) or go to [Getting started](#getting-started), which includes the documentation checks.

## Contents

- [Getting started](#getting-started)
- [Why I'm designing this](#why-im-designing-this)
- [The five product families](#the-five-product-families)
- [The problems it goes after](#the-problems-it-goes-after)
- [What it is not](#what-it-is-not)
- [How the pieces fit](#how-the-pieces-fit)
- [Where I'd start: Nexus Discover](#where-id-start-nexus-discover)
- [How I work](#how-i-work)
- [Honest limits](#honest-limits)
- [Examples](#examples)
- [Checks](#checks)
- [Talk to me](#talk-to-me)
- [Contributing](#contributing)
- [Security](#security)
- [Licence](#licence)

## Getting started

There is no application code, deployment or production system, so there is nothing to install. Start by reading. [The five product families](#the-five-product-families) is the overview. [Where I'd start: Nexus Discover](#where-id-start-nexus-discover) covers the first planned offering.

To check the repository locally, you need Git and Python 3.9 or later:

```bash
git clone https://github.com/marmigrace/logikos.git
cd logikos
python3 scripts/check.py
```

A passing run prints `OK` for the checker's own unit tests, then `Checked N files: 0 problem(s)`. The checker uses only the Python standard library and Git.

## Why I'm designing this

On a major rail project, one of my jobs had a wonderful name: schema marshal. When a message format was going to change, I worked with the other systems so nothing broke.

No badge, no horse. Just a lot of asking "who else uses this field?" Logikos is my design for a tool that answers that question with evidence.

**What it shows:** impact analysis, data contracts and architecture as code. It's a design, not a product.

## The five product families

The design groups the work into five product families. The aim is to let a team adopt only the capabilities it needs.

<p align="center"><img src="assets/nexus-overview.svg" alt="Logikos Nexus: five product families, Hub (govern), AI (understand), Architect (design), Data (connect) and Platform (build)" width="900"></p>

| Family | In a word | Proposed responsibility |
|---|---|---|
| **Hub** | Govern | Portfolio, value, obligations and assurance across everything else |
| **AI** | Understand | The heart of Nexus: grounded knowledge, agents and orchestration, measured and swappable |
| **Architect** | Design | Architecture as code: models, impact analysis, scenarios and editable diagrams |
| **Data** | Connect | Finds interfaces, datasets and lineage. Checks data contracts and migrations |
| **Platform** | Build | Shared engineering, security, release and operations foundations |

**Logikos Bank** is the fictional setting for the worked examples. It uses invented data only. It is not a product, and it makes no claims about real banking or regulation.

## The problems it goes after

| The problem | What Nexus aims to give you |
|---|---|
| Knowledge scattered across teams | Knowledge that is connected, searchable and governed |
| Architecture documents that go out of date | Architecture kept as versioned, machine-readable files |
| Manual approvals and governance | Policy checks with evidence anyone can verify |
| Business and technology decisions that drift apart | A trace from business intent to engineering work |
| Old systems and technical debt | Modernisation plans based on evidence |
| Not knowing what depends on what | Discovery and impact analysis |
| AI use nobody controls | AI that is governed, measured and replaceable |
| Risky data migrations | Mapping, reconciliation and quality checks |
| Engineering done differently in every team | Reusable patterns and automated checks |
| Unclear value from transformation spend | Outcomes linked to the investment behind them |

These are goals, not results I've delivered yet.

## What it is not

Nexus would use exports from existing applications and data platforms. Teams would keep operating those systems and authorising changes. The first design focuses on finding dependencies and showing the evidence behind each one.

## How the pieces fit

<p align="center"><img src="assets/nexus-composition.svg" alt="Offerings are bundles of capabilities, which rely on shared foundations; industry packs plug in as declarative content" width="900"></p>

You choose an **offering**. An offering bundles **capabilities**. Capabilities rely on a small set of **shared foundations**. Industry knowledge plugs in alongside as data, not code.

### The 25 capabilities

Each has one owner and a deterministic baseline that decides mandatory outcomes. AI works on top of that baseline. The bank scenario says steps 2 to 5 need no AI at all.

| Family | Capabilities |
|---|---|
| **Hub** | Portfolio and roadmap<br>Investment and value<br>Obligations and regulation<br>Risk, approval and assurance records<br>Transformation management |
| **AI** | Knowledge<br>Agents and workflows<br>AI governance<br>AI evaluation<br>AI cost and value |
| **Architect** | Enterprise modelling<br>Solution design<br>Conformance checks<br>Dependency and impact analysis<br>Transition and merger scenarios |
| **Data** | Interface and data inventory<br>Contract and drift checks<br>Migration reconciliation<br>Reporting equivalence<br>Data quality rules |
| **Platform** | Delivery and DevSecOps<br>Cloud engineering as code<br>Security engineering<br>Operational assurance<br>Modernisation tooling |

### Ten shared foundations

These are common mechanisms, not products or separate services.

| Foundation | Intended behaviour |
|---|---|
| Identity and tenancy | Every request carries who and which customer it is for. Crossing that line is refused |
| Entitlement | A clear answer to "what may this customer run?" |
| Evidence | Results and approvals are recorded, tamper-evident and tied to exact versions |
| Catalogue | Which capabilities exist, and which versions work together |
| Policy | Permissions come from credentials and boundaries, never from how a prompt is worded |
| Knowledge | Sources and claims recorded, with freshness and conflicts shown |
| Model access | One controlled, swappable way to call an AI model, with routing, budgets and usage tracking |
| Enterprise model | Versioned entities and relationships that can be compared and traced |
| Execution | Bounded jobs with limits, retries and safe re-runs |
| Observability | Logs, traces and cost signals that line up |

### How capabilities depend on each other

The design calls for each offering to include the capabilities it needs. A check would flag circular dependencies. The proposed composition rules still need to be tested.

### Example offerings

Families combine like building blocks. **Nexus Discover** is the candidate first offering: Data inventory, Architect modelling and impact analysis and Hub assurance. The rest are **ideas only. They aren't committed or scheduled, and I'm not building them yet.**

| Offering (illustrative) | Built from |
|---|---|
| Nexus Discover (candidate first offering) | Data, Architect, Hub |
| Nexus Architecture | Architect, Hub |
| Nexus AI Governance | AI, Hub |
| Nexus Modernise | Architect, Data, Platform, Hub |
| Nexus Enterprise | All five families |

The design leaves room for AI to explain findings once the underlying checks have been tested.

### One core, many industries

There is one common core. Each industry adds a **pack**: its own terminology, obligations, reference patterns, workflows, templates and test scenarios. A pack is reviewed, versioned and contains data and rules only, with no executable code. Nexus doesn't fork into a separate product per industry.

<p align="center"><img src="assets/nexus-industries.svg" alt="Nexus Core with industry extensions: banking as a synthetic reference scenario, rail as an idea with no demo yet, other sectors research only" width="900"></p>

| Sector | Where it stands |
|---|---|
| Banking | Synthetic reference scenario (Logikos Bank) |
| Rail | An idea. No demo yet |
| Transport, infrastructure, telecoms, mining, utilities | Research and future possibilities. Not products |

Nexus has no connection to operational or safety-critical systems, and packs can't add one.

## Where I'd start: Nexus Discover

Nexus Discover is the first idea I’d test. Here’s how I’d use it for the proposed payments API change.

1. Compare the two versions of the API description and identify the removed field.
2. Find the applications recorded against that interface. Check which of them actually read the field.
3. Trace each confirmed dependency to the business process it supports, such as invoice reconciliation.
4. Show the reviewer the source version and the evidence for each match. Flag any consumers we couldn’t verify.
5. Ask the team to decide whether to keep the field, version the API or migrate the consumers first.

A missing dependency in an inventory could mean the inventory is incomplete. The report should make that uncertainty visible.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/diagrams/readme-flow-dark.excalidraw.svg">
  <img alt="Five steps from left to right. 1, your exports: API specs, schemas and lineage. 2, an interface and dataset inventory. 3, linked to your enterprise model. 4, the impact of a proposed change. 5, an evidence bundle a reviewer checks offline." src="./docs/diagrams/readme-flow-light.excalidraw.svg">
</picture>

I’d start with a command-line tool that produces a report a reviewer can check offline. A hosted service is a later possibility.

## How I work

- Keep the contracts, model, policies and tests in version control. Record the input, command and result together.
- Use code to compare versions and check rules. AI can help explain a finding. A person decides whether to accept a change.
- Keep industry-specific rules in separate packs. Start with a small implementation and use open formats so providers can change.

## Honest limits

- It's early. There is no released product, no production use and no customers.
- One person maintains this, so the scope is deliberately small.
- Nobody independent has reviewed the security or accounting aspects yet.
- I don't yet know how much demand there is, so conversations come first.
- Azure is the first planned home, with other clouds in mind. Nothing is deployed.

## Examples

- [A standards record](examples/standard-record.yaml): sanitised and illustrative. The format may change.
- [A made-up Bank scenario](examples/bank-scenario.md): tracing what a payments API change would touch, using invented data.

## Checks

- The proposed product would check structured rules in code and identify decisions that need human judgement. The repository checks below cover the documentation.
- Money and reconciliation results are meant to be judged by code against expected answers set independently.
- Where an AI reviewed something, I note which one and what it can't tell me. That isn't independent assurance.

`python3 scripts/check.py` checks that local links and image paths resolve, that SVG files are well-formed XML and that text files end with a newline. It also runs its own unit tests. CI runs the same command.

## Talk to me

I'd love a few conversations with architects and data and delivery leads about how you handle this today. Open an issue here titled **"Conversation"** with a line about your situation. Feedback works the same way. You can also find me on [LinkedIn](https://www.linkedin.com/in/marmirichardson/).

## Contributing

I'm not taking contributions yet. Changes here start as an issue, then a pull request that closes it, after `python3 scripts/check.py`. [AGENTS.md](AGENTS.md) has the rules.

## Security

[SECURITY.md](SECURITY.md) says how to report a problem privately.

## Licence

All rights reserved. See [LICENSE](LICENSE). You're welcome to read it and talk to me about it, but please don't reuse the content without asking.

---

<p align="center"><a href="https://github.com/marmigrace"><img src="assets/readme/avatar.png" height="120" alt="Marmi's avatar, a marker caricature"></a> <img src="assets/readme/obie-and-yuki.jpg" height="120" alt="Watercolour of Yuki, a cream long-haired dachshund with red speckles, and Obie, a black and tan long-haired dachshund, beside a code review with a pawprint stamp. AI-generated with Gemini."><br><sub>Built by <a href="https://github.com/marmigrace">Marmi</a>. Yuki (left) and Obie (right) are the design's only stakeholders so far and have raised no objections. Dog illustration AI-generated with Gemini.</sub></p>
