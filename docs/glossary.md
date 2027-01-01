# Glossary

Terms used across the Agentic Resource Discovery (ARD) specification and this site.

### Agentic resource

Any external capability an AI client can call on to perform a task: an agent, MCP server, Skill, API, workflow, AI Catalog entry, or similar. The umbrella term ARD is built around.

### Agent Finder

A *product*: one discovery service built on ARD — [github.com/agentfinder](https://github.com/agentfinder). It is not the specification itself; many discovery services, named or not, can implement ARD.

### AI Catalog

The manifest standard ARD builds on. As of ARD 1.0, an [ARD entry](#ard-entry) is a subclass of the AI Catalog entry, and an [ARD manifest](#ard-manifest) is an `application/ai-catalog+json` document. ARD pins a specific AI Catalog version, so a change to AI Catalog reaches ARD only when ARD updates that pin. See [How does ARD relate to AI Catalog?](interoperability.md#how-does-ard-relate-to-ai-catalog).

### AI client

An orchestrator, agent, or harness — a chatbot, IDE assistant, or automation — that discovers agentic resources through ARD and invokes the ones it selects over their native mechanisms. Also just *client*.

### ARD entry

The unit ARD is defined over: the description of a single agentic resource in a form that can be found by search. Every ARD entry is a well-formed catalog entry, but not every catalog entry is an ARD entry — an entry without [representative queries](#representative-queries) cannot be found by search.

### ARD (Agentic Resource Discovery)

The open protocol defined by this specification: how agentic resources describe themselves, how clients ask for them, and how discovery services answer — all *before* invocation.

### Attestation

A verifiable claim attached to a catalog entry through one of its `trustManifests` (e.g. SOC2, HIPAA, GDPR) that a registry or client can fetch and check.

### ARD manifest

The document a publisher hosts at a [well-known URI](#well-known-uri) to advertise its agentic resources: an `application/ai-catalog+json` document with an `entries` array of ARD entries.

### Catalog entry

A single agentic resource description within a manifest: its identifier, type, location (`url` or inline `data`), and optional metadata.

### Discovery service

A service that indexes agentic resources and answers search queries (`POST /search`). The specification's formal term is **Agent Registry** (or **registry**); this site uses "discovery service" and "registry" interchangeably. **Agent Finder** is one such product.

### Federation

How discovery services draw on each other. A search's `federation` parameter is `auto` (the service merges upstream results), `referrals` (it returns other services for the client to query itself), or `none`.

### MCP, A2A, and Skills

Examples of the execution mechanisms and resource types ARD wraps: Model Context Protocol servers, Agent-to-Agent agent cards, and Skills. ARD discovers them; each is invoked over its own mechanism.

### Media type

The IANA media type in a catalog entry's `type` field, identifying what an artifact is — e.g. `application/mcp-server+json`, `application/a2a-agent-card+json`, `application/ai-skill`. ARD acts as an envelope over these.

### Publisher

Whoever hosts an [ARD manifest](#ard-manifest) describing one or more agentic resources, typically at `https://<domain>/.well-known/ai-catalog.json`.

### Referral

An entry in a search response pointing to another discovery service the client may query itself (used with `federation: "referrals"`).

### Registry / Agent Registry

The specification's term for a discovery service that exposes the standard REST search interface. See [Discovery service](#discovery-service).

### Relevance score

The `score` (0–100) on a search result: a semantic relevance ranking from the discovery service. It is **not** a trust, compliance, or safety rating.

### Representative queries

Sample natural-language queries (`representativeQueries`, 2–5 per entry) that registries use to build semantic search ranking.

### Trust manifest

Optional verifiable identity and trust metadata on a catalog entry, carried in its `trustManifests` array. Each manifest names the `contributor` making the claims (an absolute URI, e.g. `did:web`, SPIFFE) and can carry `attestations`, `provenance`, and a detached signature. ARD communicates these signals; it does not itself confer trust.

### URN identifier

A catalog entry's domain-anchored logical identifier, `urn:air:<publisher>:<namespace>:<agent-name>`, where `<publisher>` is a verifiable domain. It roots identity in DNS and stays stable as infrastructure changes.

### Well-known URI

The conventional manifest location where discovery services look for a publisher's entries: `https://<domain>/.well-known/ai-catalog.json`, `https://<domain>/.well-known/ard.json`, or both. Conformant clients read both; new publishers should serve `ai-catalog.json`.
