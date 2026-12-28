from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess

import pytest

from m0_harness.reader import BASELINE, Registration, scan

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/.bundles/job-search"
ORACLE = ROOT / "tests/fixtures/job-search-expected.json"
NOW = datetime(2026, 11, 22, tzinfo=timezone.utc)


def hashes(root):
    return {p.relative_to(root).as_posix(): sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}


def read(root, engineering=False):
    bundles, diagnostics = scan([Registration("fixture", root, profile=engineering)], now=NOW)
    assert not diagnostics
    return bundles["fixture"]


@pytest.mark.parametrize("engineering", [False, True])
def test_generic_reader_preserves_fixtures_without_implicit_selection(engineering):
    expected = json.loads(ORACLE.read_text(encoding="utf-8"))
    before = hashes(FIXTURE)
    assert before == expected["sha256"]
    assert BASELINE["commit"] == expected["okf_commit"]
    bundle = read(FIXTURE, engineering)
    assert not bundle.conformant
    assert bundle.documents["roles/malformed.md"].kind == "invalid"
    assert all(doc.profile == "not_applied" for doc in bundle.documents.values())
    assert {f'{d.category}:{d.code}:{d.file}' for d in bundle.diagnostics} == set(expected["diagnostics"])
    role = bundle.documents["roles/r4.md"]
    assert role.raw["sources"][0]["x-lattivra-revision"] == "03"
    extension = {"channel": "recruiting", "regions": ["north", "west"]}
    assert role.raw["sources"][2]["x-example"] == extension
    assert role.metadata["sources"][2]["x-example"] == extension
    assert any(ref.get("concept") == "fixture:companies/c7" for ref in role.references)
    assert hashes(FIXTURE) == before


def test_unsupported_okf_version_is_reported_without_rewriting(tmp_path):
    root = tmp_path / "fixture"
    shutil.copytree(FIXTURE, root)
    (root / "index.md").write_text('---\nokf_version: "9.0"\n---\n', encoding="utf-8")
    before = hashes(root)
    bundle = read(root)
    assert any(d.category == "compatibility" and d.code == "UNSUPPORTED_VERSION" for d in bundle.diagnostics)
    assert bundle.documents["roles/r4.md"].kind == "concept"
    assert hashes(root) == before


def test_profile_pin_matches_oracle():
    expected = json.loads(ORACLE.read_text(encoding="utf-8"))
    blob = subprocess.check_output(["git", "hash-object", str(ROOT / "profiles/job-search/profile.md")], text=True).strip()
    assert blob == expected["profile"]["blob"]
