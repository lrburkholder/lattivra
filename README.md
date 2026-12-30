# Lattivra

Lattivra is an experimental, local-first, open-source project for sharing and exploring Open Knowledge Format (OKF) documents across independent sources. It provides two optional profiles and plans a general-purpose reader.

- **[Engineering Profile](profiles/engineering/profile.md)** — Markdown conventions for `Specification`, `Decision` and `Implementation Plan`.
- **[Job Search Profile v0.1](profiles/job-search/profile.md)** — linked `Candidate`, `Role` and `Company` records with attributed claims and exact source revisions for projections.
- **Lattivra Explorer** — a future read-only browser for discovering, searching and navigating ordinary OKF artifacts across local bundles.

## Current status

The project specifications, decision records and plans form an OKF v0.3 bundle using the Engineering Profile. [D-012](docs/decisions/d012-independent-profiles.md) defines how to select either profile, both or neither. The Job Search specification includes [three synthetic examples](profiles/job-search/profile.md#synthetic-examples); the [offline fixtures](docs/compatibility/job-search-fixtures.md) provide expected outcomes for consumer-owned validation.

The M0 harness verified independent OKF bundles, bundle-scoped identities, and read-only consumption. Open Knowledge Catalog v0.1.0 lost a shared decision on lookup and retained stale search results after an edit. Indexing-engine selection remains deferred. The proposed M1 milestone exchanges a profiled Markdown artifact with Battalion. Standalone Explorer UI work remains deferred until Battalion can support building it. [M0 findings and reproduction instructions](docs/compatibility/m0-findings.md)

Both profiles work independently of Explorer and producer applications. Battalion and Jobwright are prospective producers. Native Markdown may itself be authoritative. When an application exports a Markdown projection, its upstream record remains authoritative.

## Documentation

- Start with [the OKF bundle index](index.md).
- Review the [Explorer requirements](docs/specifications/explorer.md) and [foundation and interoperability requirements](docs/specifications/foundation.md).
- Browse the [decision records](index.md#decisions).
- Read the [M0 compatibility plan](docs/plans/m0-compatibility.md) for the technical approach and verification criteria.
- Use the [pinned OKF v0.3 contract and conformance checklist](docs/compatibility/okf-v0.3-conformance.md) for fixture expectations and tool evaluation.
- Run the [M0 fixture harness](docs/compatibility/m0-harness.md) locally and review its CI reports, coverage limits, and reproduction commands.
- Follow the [synthetic Jobwright exchange trial](docs/compatibility/jobwright-exchange.md).

## Work tracking

[GitHub Issues](https://github.com/lrburkholder/lattivra/issues) is the operational task tracker. Track work, progress, and completion there. Markdown plans describe the technical approach; specifications, decisions, and experiment results remain in the repository.

## Standards baseline

The format baseline is [OKF v0.3 at upstream commit `527e81a`](https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md).

The normative reference reviewed on 2026-11-22 is commit `527e81aff55992be21507e97004286789126f88c`, `SPEC.md` Git blob `0dc3f7aa0fc710e588ba918eb115935d41eb2943`. See the [conformance checklist](docs/compatibility/okf-v0.3-conformance.md) for the contract, optional behavior and unresolved interpretations.

The **Job Search v0.1** specification is pinned to Git blob `a6a428cb10fe7f11135fd475a379f3f4a40ed607`. Producers and fixture authors should record the full Lattivra commit from `git rev-parse HEAD` and verify that `git rev-parse HEAD:profiles/job-search/profile.md` returns this blob. See the [version policy](profiles/job-search/profile.md#selection-and-versions) before updating a pin.

## Licensing

Project code, original documentation, and profile text are licensed under [Apache-2.0](LICENSE), unless otherwise noted. Review any third-party license notices before copying upstream implementation code.
