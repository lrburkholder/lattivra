---
type: Specification
title: Lattivra Job Search Profile v0.1
description: Portable Markdown records for candidates, job postings and employers.
status: draft
tags: [job-search, interoperability, specification]
sources:
  - id: okf-v03
    resource: https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md
  - id: producer-design
    resource: https://github.com/lrburkholder/Jobwright/blob/cbd62264d0d590cbe8004fb07521669866024794/docs/workflows.md#candidate-role-and-company
---

# Context

This profile lets a writer share a candidate's experience, a particular job
opening and reusable facts about an employer as ordinary Markdown. A reader
can follow a posting to its employer without access to the writer's database.
[Jobwright](https://github.com/lrburkholder/Jobwright/issues/18) is the first
planned producer. The examples below use invented data throughout.

# Requirements

## Selection and versions

Use [OKF v0.3 at `527e81a`](https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md)
and the [pinned Lattivra interpretation](../../docs/compatibility/okf-v0.3-conformance.md).
MUST denotes a requirement, SHOULD a recommendation and MAY an option.
The additional requirements below apply only to Job Search conformance.

Select **`job-search` version `0.1`** explicitly in bundle configuration or
for a standalone validation run. Check only the exact, case-sensitive types
`Candidate`, `Role` and `Company`. [Engineering](../engineering/profile.md)
can be selected independently, including in the same bundle. A directory
name, type, producer field or root `okf_version` MUST NOT activate a profile.
No registry, dynamic loading, network access, Explorer or producer software
is required.

Match profile versions exactly. An unknown selection or unsupported version
produces a compatibility diagnostic and leaves those checks **not applied**.
Continue reading ordinary OKF. Do not fall back to the nearest profile version.
An unsupported OKF version likewise requires a compatibility diagnostic and
best-effort reading without a claim of v0.3 conformance.

Pin the full Lattivra commit and `profiles/job-search/profile.md` for an
exchange, alongside the OKF commit above. The [README](../../README.md#standards-baseline)
identifies the exact v0.1 text. Editorial clarifications MAY retain the version.
Changes to required fields, section names, claim syntax or existing meanings
MUST receive a new version (for example, `0.2`) and a new pin. Existing pins
continue to describe the original exchange.

## Files, identity and links

- Write one UTF-8 `.md` concept per record. Begin with a YAML 1.2 mapping
  between lines containing only `---`. Use unique keys at every depth.
  Require `type` and a nonblank string `title`. Optional OKF fields include
  `description`, `tags`, `resource`, `generated`, `verified`, `status`,
  `superseded_by` and `stale_after`. A root `index.md` with
  `okf_version: "0.3"` is optional.
- Use stable paths, preferably `candidates/<id>.md`, `roles/<id>.md` and
  `companies/<id>.md`. Avoid reserved names `index.md` and `log.md`.
  The concept ID is the case-sensitive path from the bundle root without
  `.md`. Renaming a record changes its ID. Titles, claim IDs and upstream
  revisions never identify a concept across bundles.
- Link concepts with relative Markdown file links including `.md`, resolved
  from the referring file's directory. Use forward slashes and percent-encode
  spaces and reserved path characters. Ignore fragments for concept identity.
  Keep local targets inside the bundle, including after resolving aliases.
  Never open an escaping path or automatically fetch an external URI.
- A Role with a known employer MUST include a relative link in **Identity**
  to its Company, for example `[Aster Mill](../companies/c7.md)`. Reuse that
  Company across postings. If the employer is unknown, say so explicitly
  without inventing a link. Check link presence separately from resolution.

## Authority and evidence

Native Markdown MAY be authoritative. It needs no upstream declaration and
MAY omit `sources` when there are no citations. A projection is a snapshot
of an upstream record. It MUST declare exactly one source with the reserved
ID `authoritative-source`. Without that declaration readers treat the document
as native. A producer exporting a projection MUST NOT omit it.

When present, `sources` MUST be a nonempty YAML sequence. Each entry MUST have a
unique, stable `id` within the concept and a nonblank `resource`. Use a
stable absolute URI for the authoritative record. Evidence may use a URI or
a relative path to an included artifact. Optional `title` and `author` can
describe the source. Source order has no meaning.

For a projection, **every source**, including cited evidence, MUST carry
`x-lattivra-revision` as a nonblank string identifying the exact snapshot of
that resource. Quote numeric-looking revisions. A moving reference such as
`latest` is insufficient. Keep separate entries with distinct IDs when citing
two revisions of the same resource. Native documents MAY also pin evidence
this way. Preserve revision strings verbatim. Only the producer can interpret
them or establish whether a revision is genuine.

This tightens the [Engineering provenance convention](../engineering/profile.md#provenance-and-projections)
for Job Search projections. Even an immutable URI needs the revision field
here. A producer MAY also emit `x-jobwright-profile` or a source's
`x-jobwright-revision`. Neither substitutes for selection or a required
revision. Use the Lattivra field for interchange. A producer claiming both
revision fields denote the same value SHOULD flag discrepancies for review.
Readers and modifying producers MUST preserve unknown keys and their values,
including nested mappings and sequences. Reading MUST leave input files unchanged.

## Claims and attribution

Use each required heading exactly once as a level-two Markdown heading
with the spelling and case below. Order is free. Extra sections are allowed.
Under each required heading write at least one claim as a Markdown list item
in the form `- id (state) text`. The text MUST be nonblank. Use the same
form for factual claims in optional sections.

- Claim and source IDs match `[a-z][a-z0-9-]*` in full, in separate namespaces.
  Claim IDs MUST be unique within the concept and stable across revisions
  of the same claim. Never reassign an ID to a different assertion.
- Use exactly one state. `verified` means the producer checked the assertion
  against cited evidence. `assumed` marks an inference and SHOULD explain
  its basis. `unknown` marks a gap. A wholly unknown section still needs
  a claim, for example `- pay (unknown) Compensation is unknown.`
  Mark missing parts of a known claim explicitly when material. Never turn
  missing information into a negative finding or a zero.
- Cite available, permitted support with OKF footnotes such as `[^posting]`
  and a matching definition `[^posting]: Published vacancy`. Each label MUST
  match a source ID in this document, independently of display text or order.
  A verified claim MUST cite at least one source. A citation can identify
  a private record without embedding its contents or granting access.
- Keep conflicting accounts as separate attributed claims. Name the other
  claim ID and mark the conflict unresolved in the text. A verified statement
  about what a source says does not settle the underlying dispute. Keep
  the disputed conclusion unknown until reviewed.

## Required sections

| Type | Required headings | What to record when known |
| --- | --- | --- |
| `Candidate` | `Objectives and constraints`, `Employment`, `Education`, `Skills`, `Projects`, `Achievements` | Goals and constraints, dated work and education, skills and their use. For projects and achievements distinguish personal from professional work, individual contribution from team ownership, maturity, adoption, metrics and direct or indirect impact. |
| `Role` | `Identity`, `Posting status`, `Responsibilities`, `Requirements`, `Compensation`, `Location`, `Work arrangement` | Opening title, employer link or unknown employer, dated observation of availability, duties, required and preferred qualifications, pay with currency and period, work site and remote or hybrid terms. |
| `Company` | `Identity`, `Aliases`, `Company context` | Employer name and distinguishing details, alternate names and reusable facts about its business. Keep posting-specific pay, team expectations and work arrangements on the Role. Exclude private application history. |

Optional details include portfolio links on Candidate, a requisition ID
or closing date on Role, and a website or industry on Company. Attribute
these like other claims. One posting's terms cannot establish company policy.

## Lifecycle and diagnostics

OKF `status` describes the document only. Use `draft`, `stable` (the default)
or `deprecated`. Only a deprecated document can designate a replacement via
`superseded_by`. Record vacancy availability in **Posting status**. Keep
application stages, permissions, factual review and approvals upstream.
Reading or editing a projection MUST NOT change those records or transfer
authority. Any proposed upstream changes require separate producer review.
Claim states are independent of OKF `verified` events.

Report outcomes independently under [D-009](../../docs/decisions/d009-validation-policy.md)
and [D-010](../../docs/decisions/d010-external-profile-support.md).

| Observation | Outcome |
| --- | --- |
| Invalid YAML | Format failure. Skip profile evaluation for that file and continue with its neighbors. |
| No selection, Engineering alone, or an unrelated type | Job Search checks not applied. Preserve normal OKF behavior. |
| Unsupported selected profile version | Compatibility diagnostic. Job Search checks not applied. |
| Selected, supported type with all profile requirements met | Profile passed. |
| Missing section, duplicate claim ID, unmatched source label, missing required revision, competing authorities or known employer without a link | Profile failed. Report the file and offending field, heading or claim. OKF conformance remains independent. |
| Present Company link with missing or wrong-type target | Reference diagnostic. The link alone causes no format or profile failure. |
| Attempt to read outside the bundle | Block access and report it separately. |

These checks cannot establish factual accuracy, evidence permissions or
whether a producer omitted a private upstream record.

# Synthetic examples

Save the three blocks at the indicated paths under one root. The Candidate
and Company are native documents. The Role projects an upstream record.

## `candidates/p1.md`

```markdown
---
type: Candidate
title: Rowan Vale
sources:
  - id: portfolio
    resource: https://example.org/portfolio/p1
---

## Objectives and constraints
- goal (verified) Rowan seeks remote tooling work.[^portfolio]

## Employment
- jobs (unknown) Employment dates are unknown.

## Education
- study (unknown) Education is unknown.

## Skills
- python (verified) Rowan used Python for a log parser.[^portfolio]

## Projects
- parser (verified) Rowan built and owns the personal prototype. Adoption is unknown.[^portfolio]

## Achievements
- impact (unknown) The effect on processing time is unknown.

[^portfolio]: Rowan's synthetic portfolio
```

## `roles/r4.md`

```markdown
---
type: Role
title: Tooling Engineer
status: draft
sources:
  - id: posting
    resource: https://example.org/openings/r4
    x-lattivra-revision: "03"
  - id: authoritative-source
    resource: urn:jobwright:role:r4
    x-lattivra-revision: "17"
    x-jobwright-revision: "17"
  - id: brief
    resource: urn:example:brief:b2
    x-lattivra-revision: "1"
    x-example: {channel: recruiting, regions: [north, west]}
---

## Identity
- opening (verified) Tooling Engineer at [Aster Mill](../companies/c7.md).[^posting]

## Posting status
- vacancy (verified) Listed as open on 2026-10-05.[^posting]

## Responsibilities
- duties (verified) Maintain build tools.[^posting]

## Requirements
- skills (verified) Python is required.[^posting]

## Compensation
- salary (unknown) Pay is unknown.

## Location
- site (assumed) Likely based in Vale City because the brief names that office.[^brief]

## Work arrangement
- remote (verified) The posting says fully remote. Unresolved conflict with hybrid.[^posting]
- hybrid (verified) The brief says two office days weekly. Unresolved conflict with remote.[^brief]
- terms (unknown) The actual attendance requirement is unknown.

[^posting]: Public vacancy
[^brief]: Recruiter brief
```

## `companies/c7.md`

```markdown
---
type: Company
title: Aster Mill
sources:
  - id: about
    resource: https://example.org/companies/c7
---

## Identity
- name (verified) Aster Mill is a software company.[^about]

## Aliases
- aliases (unknown) Other names are unknown.

## Company context
- product (verified) The company develops inventory tools for mills.[^about]

[^about]: Company overview
```

# Acceptance Criteria

1. An independent writer can produce all three concepts from this text alone.
2. An ordinary OKF reader can navigate from `roles/r4` to `companies/c7`.
3. Reordering sources preserves the declared authority, exact revisions,
   evidence attribution and unknown metadata.
4. Removing **Compensation** fails only selected Job Search checks. Removing
   the Company file instead produces a reference diagnostic for the Role.
5. Neither operation changes an upstream application or verifies a claim.
