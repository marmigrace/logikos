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

**Know what you have, see what a change will break and prove it.**

An AI-native platform for enterprise architecture, data and engineering, where every result that matters is checked by code you can trust.

Big technology changes go wrong when nobody can say what is connected to what. Architecture documents go stale about a week after the review. Data moves between systems and nobody can show it arrived intact. Decisions and the engineering work behind them drift apart, quietly, like socks in a dryer.

Logikos Nexus is my attempt to fix that, mostly because I've been the person in the room asking "but what else talks to this?" more times than I'd like to admit. It keeps architecture, data and engineering decisions in a form that software can check and people can review, so you can trace a change from the business reason to the code and the evidence.

**Status:** Active. It is at the design stage and nothing is released or for sale. This repository shows the approach, and I'm building it on my own.

## Contents

- [Who it's for](#who-its-for)
- [What it looks like](#what-it-looks-like)
- [The problems it goes after](#the-problems-it-goes-after)
- [What it is not](#what-it-is-not)
- [How the pieces fit](#how-the-pieces-fit)
- [Where I'd start: Nexus Discover](#where-id-start-nexus-discover)
- [How I work](#how-i-work)
- [Honest limits](#honest-limits)
- [Getting started](#getting-started)
- [Examples](#examples)
- [How it's checked](#how-its-checked)
- [Checks](#checks)
- [Talk to me](#talk-to-me)
- [Contributing](#contributing)
- [Security](#security)
- [Licence](#licence)

## Who it's for

- Architects whose models and diagrams fall out of date.
- Data and integration teams who need a trustworthy list of interfaces and data flows.
- Delivery leads who want every change tied to a reason, a design, evidence and a named approver.

## What it looks like

Nexus has five product families. Each one works on its own, so you only take what you need.

<p align="center"><img src="assets/nexus-overview.svg" alt="Logikos Nexus: five product families, Hub (govern), AI (understand), Architect (design), Data (connect) and Platform (build)" width="900"></p>

| Family | In a word | What it does |
|---|---|---|
| **Hub** | Govern | Portfolio, value, obligations and assurance across everything else |
| **AI** | Understand | The heart of Nexus: grounded knowledge, agents and orchestration, measured and swappable |
| **Architect** | Design | Architecture as code: models, impact analysis, scenarios and editable diagrams |
| **Data** | Connect | Finds interfaces, datasets and lineage. Checks data contracts and migrations |
| **Platform** | Build | Shared engineering, security, release and operations foundations |

**Logikos Bank** is a made-up bank used to test and demonstrate all of this. It uses invented data only. It is not a product, and it makes no claims about real banking or regulation.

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

| Nexus is not | It is |
|---|---|
| Another general-purpose AI chatbot | Governed intelligence for the enterprise |
| Another place to store architecture documents | Architecture you can run checks against |
| A replacement for your applications | A layer that connects the ones you have |
| A cloud provider | An engineering platform that stays portable |
| A replacement for your data platform | Discovery, integration and assurance around it |
| A pile of prompts | A tested product someone can support |

## How the pieces fit

<p align="center"><img src="assets/nexus-composition.svg" alt="Offerings are bundles of capabilities, which rely on shared foundations; industry packs plug in as declarative content" width="900"></p>

You choose an **offering**. An offering bundles **capabilities**. Capabilities rely on a small set of **shared foundations**. Industry knowledge plugs in alongside as data, not code.

### The 25 capabilities

Each has one owner and a deterministic baseline that decides mandatory outcomes. AI works on top of that baseline. Five capabilities need no AI at all.

| Family | Capabilities |
|---|---|
| **Hub** | Portfolio and roadmap<br>Investment and value<br>Obligations and regulation<br>Risk, approval and assurance records<br>Transformation management |
| **AI** | Knowledge<br>Agents and workflows<br>AI governance<br>AI evaluation<br>AI cost and value |
| **Architect** | Enterprise modelling<br>Solution design<br>Conformance checks<br>Dependency and impact analysis<br>Transition and merger scenarios |
| **Data** | Interface and data inventory<br>Contract and drift checks<br>Migration reconciliation<br>Reporting equivalence<br>Data quality rules |
| **Platform** | Delivery and DevSecOps<br>Cloud engineering as code<br>Security engineering<br>Operational assurance<br>Modernisation tooling |

### Ten shared foundations

These are common mechanisms, not products or separate services.

| Foundation | What it guarantees |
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

### Buying one thing doesn't force you to buy another

- A capability says what it needs and what it can merely use. AI sits on top of the deterministic baseline, so pass and fail results never rest on a model being right.
- Dependencies between capabilities never loop back on themselves, and a script checks that.
- If an offering includes a capability, that capability's own needs come with it. You never have to buy another family to make something run.
- Every family has at least one offering that stands alone.

### Example offerings

Families combine like building blocks. **Nexus Discover** is the candidate first offering: Data inventory, Architect modelling and impact analysis and Hub assurance. The rest are **ideas only. They aren't committed or scheduled, and I'm not building them yet.**

| Offering (illustrative) | Built from |
|---|---|
| Nexus Discover (candidate first offering) | Data, Architect, Hub |
| Nexus Architecture | Architect, Hub |
| Nexus AI Governance | AI, Hub |
| Nexus Modernise | Architect, Data, Platform, Hub |
| Nexus Enterprise | All five families |

AI agents, knowledge and orchestration run through all of these, arriving in stages on top of a deterministic baseline.

### One core, many industries

There is one common core. Each industry adds a **pack**: its own terminology, obligations, reference patterns, workflows, templates and test scenarios. A pack is reviewed, versioned and contains data and rules only, with no executable code. Nexus doesn't fork into a separate product per industry.

<p align="center"><img src="assets/nexus-industries.svg" alt="Nexus Core with industry extensions: banking and rail as synthetic reference scenarios, other sectors research only" width="900"></p>

| Sector | Where it stands |
|---|---|
| Banking | Synthetic reference scenario (Logikos Bank) |
| Rail | Small synthetic demo |
| Transport, infrastructure, telecoms, mining, utilities | Research and future possibilities. Not products |

Nexus has no connection to operational or safety-critical systems, and packs can't add one.

## Where I'd start: Nexus Discover

Discover answers one question before a big change: *what do we actually have, and what will this touch?*

1. You give it exported files from your own systems: API descriptions, database definitions and data lineage.
2. It builds a list of interfaces and datasets.
3. It links that list to a model of your enterprise.
4. It shows what a proposed change would affect.
5. It bundles the evidence so a reviewer can check it offline.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/diagrams/readme-flow-dark.excalidraw.svg">
  <img alt="Five steps from left to right. 1, your exports: API specs, schemas and lineage. 2, an interface and dataset inventory. 3, linked to your enterprise model. 4, the impact of a proposed change. 5, an evidence bundle a reviewer checks offline." src="./docs/diagrams/readme-flow-light.excalidraw.svg">
</picture>

*Every step above runs as plain code first. AI features layer on top only once each has evidence it works.*

It starts as a command-line tool that produces readable reports and editable diagrams. AI features arrive in stages on top of that deterministic baseline, once each has evidence it works. A hosted service comes later, if at all. Before I invest heavily, I want to talk to people who live with this problem.

After Discover come reconciliation and assurance checks and then pilot-readiness work. Only later comes anything bigger. The order matters more than the dates.

## How I work

1. Plain code decides, AI does the heavy lifting. If a script, schema or rule does a job reliably, I use it. AI proposes, explains and orchestrates. It never changes a pass or fail result.
2. AI at the heart, results on solid ground. AI drives understanding, drafting and orchestration. Mandatory results are checked by deterministic code, so they never depend on a model being available or correct.
3. Evidence, not assertions. Results come with the commands, versions and outputs that produced them.
4. People sign off. Nothing is accepted, merged or shipped automatically. A named person decides.
5. Simple and cheap to run. Managed services over self-hosted. Modules over a swarm of services.
6. Industry neutral. Industry knowledge arrives as packs, not forks.
7. Everything as code, where it helps. Architecture, policies, contracts and tests live in version control.
8. Open standards and swappable parts. AI models, cloud providers and adapters can be swapped.
9. Accountable people. AI assists decisions. It doesn't replace the person responsible.

## Honest limits

- It's early. There is no released product, no production use and no customers.
- I'm one person, so the scope is deliberately small.
- Nobody independent has reviewed the security or accounting aspects yet.
- I don't yet know how much demand there is, so conversations come first.
- Azure is the first planned home, with other clouds in mind. Nothing is deployed.

## Getting started

There is no application code, deployment or production system, so start by reading. [What it looks like](#what-it-looks-like) covers the five product families. [Where I'd start: Nexus Discover](#where-id-start-nexus-discover) covers the first planned offering.

## Examples

- [A standards record](examples/standard-record.yaml): sanitised and illustrative. The format may change.
- [A made-up Bank scenario](examples/bank-scenario.md): tracing what a payments API change would touch, using invented data.

## How it's checked

- Standards are written as small, structured records. A script checks the ones that can be checked automatically. For the rest, the record says so and a person decides.
- Money and reconciliation results are meant to be judged by code against expected answers set independently.
- Where an AI reviewed something, I note which one and what it can't tell me. That isn't independent assurance.

## Checks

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

<p align="center"><a href="https://github.com/marmigrace"><img src="assets/readme/avatar.png" height="120" alt="Marmi's avatar, a marker caricature"></a> <img src="assets/readme/obie-and-yuki.jpg" height="120" alt="Watercolour of Yuki, a cream long-haired dachshund with red speckles, and Obie, a black and tan long-haired dachshund, beside a code review with a pawprint stamp. AI-generated with Gemini."><br><sub>Built by <a href="https://github.com/marmigrace">Marmi</a>. Reviewed by Yuki and Obie, mostly for snacks. Dog illustration AI-generated with Gemini.</sub></p>
