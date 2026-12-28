---
type: Specification
title: Lattivra Foundation and Interoperability
status: draft
tags: [foundation, interoperability]
---

# Context

Lattivra is an independent portfolio and learning project. It defines two optional profiles over OKF and plans a general-purpose Explorer. The [Engineering Profile](../../profiles/engineering/profile.md) covers specifications, decisions and implementation plans. The [Job Search Profile](../../profiles/job-search/profile.md) covers candidates, roles and companies. Lattivra owns both specifications. Battalion and Jobwright are prospective producers in their respective domains.

# Requirements

- The project MUST use OKF v0.3 as the intended format baseline for M0 fixtures and documentation.
- The Explorer MUST function without any profile. Both profiles MUST be usable independently of Explorer, Battalion and Jobwright.
- Consumers MUST apply only the profiles explicitly selected for a bundle or standalone run. Each selected version governs its own known types. Report unapplied checks, unsupported versions, profile failures, OKF errors and reference diagnostics distinctly.
- Registered source files MUST remain unchanged in their original locations; indexes and search data are rebuildable derivatives of those inputs.
- Native Markdown artifacts MAY be authoritative records. A Markdown projection MAY instead derive from an authoritative upstream record; indexing the projection MUST NOT elevate it over that upstream record.
- Core Explorer operation MUST be local-first and not require cloud services.
- The first Explorer release MUST be read-only with respect to artifact source files.
- Standalone Explorer UI implementation and UI framework evaluation are deferred until Battalion can support creating that UI. Profile specifications and compatibility work can proceed independently.
- Producers retain responsibility for authoritative data, evidence permissions, factual review and workflow state. In particular, changing a Job Search document's lifecycle MUST NOT change a job application.
- An imported artifact MUST NOT be treated as executable instructions, a trusted statement, or application authorization merely because its syntax is valid.
- The project SHOULD favor reuse of prior art when integration cost is justified, but may choose educational implementations deliberately.

# Acceptance Criteria

1. A standalone producer can author a conforming profile document without importing any Lattivra code.
2. Two independent bundles can be indexed and inspected without modifying their source files.
3. Unrecognized types and extensions do not invalidate an otherwise conformant OKF bundle.
4. Technical decisions are documented as profile-compliant Markdown concepts.
5. A projected artifact can retain its declared upstream authority while Explorer reads the projection without modifying either source or treating the index as authoritative.
6. An Engineering-only selection leaves Job Search checks unapplied and vice versa. Selecting both leaves unrelated types eligible for ordinary OKF reading.

# Non-Goals

Building an orchestration system, replacing Git, executing embedded instructions, implementing a knowledge lifecycle service, integrating Battalion during M0, or delivering a standalone Explorer UI during M0.

# Related Decisions

- [D-005](../decisions/d005-profile-format.md)
- [D-006](../decisions/d006-cross-source-identity.md)
- [D-007](../decisions/d007-bundle-discovery.md)
- [D-009](../decisions/d009-validation-policy.md)
- [D-010](../decisions/d010-external-profile-support.md)
- [D-012](../decisions/d012-independent-profiles.md)
