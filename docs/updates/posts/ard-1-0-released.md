---
date: 2026-12-17
---

# ARD 1.0 released

Version 1.0 of the Agentic Resource Discovery specification is now available.
ARD defines how agentic resources (MCP servers, agents, skills, data) are
described, discovered and searched across federated registries.

<!-- more -->

**Alignment with AI Catalog.** The main change in 1.0 is that ARD and AI Catalog
now share one object model. An ARD entry is a subclass of the AI Catalog entry,
pinned to a specific AI Catalog version. Every ARD entry is a valid catalog
entry, plus the terms discovery needs, chiefly `representativeQueries`.

- **Results:** search and list results are full catalog entries, carrying
  `identifier`, `type` and one of `url` or `data`.
- **Well-known document:** it is an `application/ai-catalog+json` document.
  Consumers read both `/.well-known/ai-catalog.json` and `/.well-known/ard.json`,
  so existing publishers need no change. New publishers should serve
  `ai-catalog.json`.
- **Identifiers and names:** identifiers follow AI Catalog's `urn:air` grammar by
  convention, and any absolute URI is valid. `displayName` is now recommended,
  not required.
- **Trust:** the trust envelope is AI Catalog's contributor-based
  `trustManifests`.

1.0 also adds rules for multiple versions of one entry, and filter paths now use
standard JSONPath (RFC 9535).

**Notes for implementers.** Two things that conformed under v0.91 no longer do:
a search result carrying only `identifier`, and a trust manifest carrying
`identity`. The conformance tool in the spec repository checks both.

**New participants.** AWS, SAP and Vercel are joining the effort, alongside the
companies already contributing.

Read the [specification](../../spec.md) or follow the work on
[GitHub](https://github.com/ards-project/ard-spec).
