---
type: Specification
title: Job Search fixture checks
status: draft
tags: [fixtures, job-search, compatibility]
---

# Context

The portable synthetic bundle in [tests/fixtures/.bundles/job-search](../../tests/fixtures/.bundles/job-search/) supplies cases for independent Job Search Profile v0.1 implementations, including Jobwright. Its fixture revision is `job-search-fixtures-1`; the [expected results and SHA-256 of every input](../../tests/fixtures/job-search-expected.json) pin its exact bytes. The [profile](../../profiles/job-search/profile.md) is pinned to Lattivra commit `1123cb0c6d959f6e261a8a899398527e0b0a33f7`, blob `a6a428cb10fe7f11135fd475a379f3f4a40ed607`. The OKF baseline is v0.3 commit `527e81aff55992be21507e97004286789126f88c`, spec blob `0dc3f7aa0fc710e588ba918eb115935d41eb2943`. All names, claims, URIs and revisions are invented.

# Requirements

## Reproduce offline

Install [pinned M0 dependencies](../../requirements-m0.txt), then from the repository root run:

```sh
python -m pytest tests/test_job_search.py -q
python -m pytest -q
python -m m0_harness tests/fixtures/corpus.json
```

Use the virtual environment Python where appropriate. These tests check fixture hashes and the generic M0 reader's format and link diagnostics, metadata preservation, file immutability, and behavior with no profile or Engineering alone. The original M0 corpus and the full pytest suite also run in CI. The Job Search validator belongs to each consumer: Lattivra does not implement or run one here, so its tests do not independently verify the selected Job Search outcomes below. Consumers should explicitly select `job-search` version `0.1`, run their own offline implementation against this bundle, and compare each case to the published outcomes. The diagnostic names in the inventory are descriptive labels; implementations may use different codes.

## Expected results

| Case | Format | Job Search v0.1 | Other diagnostic |
| --- | --- | --- | --- |
| `candidates/p1.md`, `companies/c7.md`, `roles/r4.md` | no error | passed | none |
| `roles/missing-section.md` | no error | failed: missing Compensation | none |
| `roles/authorities.md` | no error | failed: competing authorities and duplicate source ID | none |
| `roles/broken-link.md` | no error | passed | unresolved Company link |
| `roles/malformed.md` | invalid YAML | not evaluated | none |

The bundle's overall format result is false because malformed YAML is intentional. Its valid neighbors remain readable. The Role projection pins each source, contains nested unknown metadata, unknown claims and conflicting attributed claims. Tests check the nested metadata and revision strings survive reading and compare input bytes before and after.

With no profile selected or Engineering alone, treat the three Job Search types as ordinary OKF concepts and leave Job Search checks unapplied. An unsupported Job Search version must produce a compatibility diagnostic and leave its checks unapplied. To test an unsupported OKF version, copy the bundle and replace `index.md`'s `okf_version` with `"9.0"`: report compatibility and continue best-effort reading without a v0.3 conformance claim. The generic reader test exercises that case. A consumer can also test a wrong-type Company target by changing `companies/c7.md` to a Candidate in a temporary copy; the Role should retain its profile result and receive a separate reference diagnostic.

## Coverage limits

The M0 reader implements only the documented subset of OKF, and its format flag reflects detected format errors, not all OKF requirements. The selected-profile outcomes are a fixture oracle, not results produced by Lattivra. The cases do not exercise every profile rule and cannot establish factual accuracy, evidence permissions, genuine revisions, or whether an upstream record was omitted. Consumers should use the pinned specification for normative rules. No external links are fetched.

# Acceptance Criteria

1. Consumers can compare their independent selected-profile checks with the documented cases while format, profile, compatibility and link results remain independent.
2. The generic reader preserves the fixed inputs and unknown metadata without implicitly selecting Job Search.
3. Existing M0 tests and fixture results remain reproducible.
