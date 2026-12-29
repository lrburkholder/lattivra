"""Compare the M0 reader and Jobwright validator on a synthetic export.

The reader only consumes files. Jobwright is imported separately for explicit
profile validation; no Jobwright application or database is started.
"""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from m0_harness.reader import Registration, scan


def hashes(root):
    return {p.relative_to(root).as_posix(): sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*')) if p.is_file()}


def generic(root):
    bundles, errors = scan([Registration('exchange', root)],
                           now=datetime(2026, 11, 22, tzinfo=timezone.utc))
    assert not errors
    bundle = bundles['exchange']
    concepts = {}
    for name, doc in bundle.concepts.items():
        assert doc.raw.get('sources') == doc.metadata.get('sources')
        assert doc.raw.get('x-jobwright') == doc.metadata.get('x-jobwright')
        concepts[name] = {'type': doc.metadata['type'], 'sources': doc.raw.get('sources'),
                          'extension': doc.raw.get('x-jobwright'), 'references': doc.references,
                          'profile': doc.profile}
    return {'diagnostics': [vars(d) for d in bundle.diagnostics], 'concepts': concepts}


def selected(root, validate_bundle, profiles):
    result = validate_bundle(root, profiles=profiles)
    return {'format': result.format, 'compatibility': result.compatibility,
            'references': result.references, 'warnings': result.warnings,
            'okf_v03_conformance': result.okf_v03_conformance,
            'profiles': {path: doc.profile for path, doc in result.documents.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bundle', type=Path)
    parser.add_argument('jobwright_checkout', type=Path)
    parser.add_argument('--output', type=Path, help='write the JSON report outside the bundle')
    args = parser.parse_args()
    root = args.bundle.resolve(strict=True)
    sys.path.insert(0, str(args.jobwright_checkout.resolve(strict=True)))
    from jobwright.job_search_validation import validate_bundle

    before = hashes(root)
    report = {'original_sha256': before, 'generic': generic(root),
              'unselected': selected(root, validate_bundle, {}),
              'engineering_only': selected(root, validate_bundle, {'engineering': '0.1'}),
              'selected': selected(root, validate_bundle, {'job-search': '0.1'})}
    with tempfile.TemporaryDirectory() as temp:
        for case in ('missing_section', 'broken_link'):
            copy = Path(temp) / case
            shutil.copytree(root, copy)
            if case == 'missing_section':
                role = copy / 'roles/synthetic-role-1.md'
                text = role.read_text(encoding='utf-8')
                start = text.index('## Compensation\n')
                end = text.index('## Location\n', start)
                role.write_bytes((text[:start] + text[end:]).encode('utf-8'))
            else:
                (copy / 'companies/synthetic-company-1.md').unlink()
            mutated_before = hashes(copy)
            report[case] = {'sha256': mutated_before, 'generic': generic(copy),
                            'selected': selected(copy, validate_bundle, {'job-search': '0.1'})}
            report[case]['unchanged_by_readers'] = mutated_before == hashes(copy)
    report['original_unchanged'] = before == hashes(root)
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + '\n'
    if args.output:
        output = args.output.resolve()
        if output == root or root in output.parents:
            parser.error('report must be outside the bundle')
        output.write_text(rendered, encoding='utf-8')
    else:
        print(rendered, end='')


if __name__ == '__main__':
    main()
