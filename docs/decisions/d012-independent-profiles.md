---
type: Decision
title: D-012 — Independently Selectable Domain Profiles
status: stable
tags: [profiles, interoperability, validation]
---

# Context

[Jobwright](https://github.com/lrburkholder/Jobwright/issues/18) needs a
portable snapshot of job search records. The existing Engineering Profile
describes engineering work. Extending its type list would couple two
unrelated domains and change what existing users opt into.

# Decision

**D-012** was accepted for the Job Search v0.1 specification.

Lattivra owns and versions two optional profiles over OKF v0.3.

| Profile | Exact types |
| --- | --- |
| [Engineering](../../profiles/engineering/profile.md) | `Specification`, `Decision`, `Implementation Plan` |
| [Job Search](../../profiles/job-search/profile.md) | `Candidate`, `Role`, `Company` |

Select neither, either or both explicitly per bundle or standalone run.
Each selection specifies its own version and applies only to its known
types. A type name or producer extension cannot select a profile. Preserve
the three Engineering types and rules established by [D-005](d005-profile-format.md)
and [D-008](d008-initial-types.md).

# Rationale

An ordinary reader can follow Markdown links without domain knowledge.
Independent selection lets a producer adopt one profile without acquiring
the other's requirements. Both can share OKF identity and provenance while
Job Search requires exact upstream revisions for its projections.

# Consequences

- Apply [D-009](d009-validation-policy.md) separately to each profile.
  Distinguish unapplied checks from passing checks. Report unsupported
  versions, format errors and unresolved references independently.
- Keep [D-010](d010-external-profile-support.md) in force. Known profiles
  can be checked statically and offline. Dynamic loading remains deferred.
- Producers retain control of their records, permissions and workflows.
  Neither profile requires a producer installation or Explorer.
- Pin each profile revision independently. A breaking change to Job Search
  leaves Engineering and existing exchanges on their original contracts.
