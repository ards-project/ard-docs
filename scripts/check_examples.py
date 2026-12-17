#!/usr/bin/env python3
"""Check every ARD manifest or entry shown in the docs against the conformance tool.

Finds each ```json block in docs/**/*.md. A block with a top-level "entries" array
is checked as a manifest; a block with "identifier" and "type" is checked as a
single entry. Other JSON (requests, responses, client configs) is skipped.

Errors always fail. Warnings fail too (a reader copies an example as written),
with two exceptions so an unrelated docs PR is never blocked by a new warning
added upstream:
  --changed FILE ...   on a pull request, warnings fail only in the files it changes;
                       the daily and main-branch runs pass no list, so every warning
                       anywhere fails there and spec drift is caught within a day.
  <!-- ard-conformance: allow-warning -->
                       on the line before a block marks an intentionally partial
                       example; its warnings are printed but do not fail.

  python3 scripts/check_examples.py --tester ../ard-spec/conformance/bin/conformance-test
"""
import argparse, contextlib, importlib.machinery, importlib.util, io, json, pathlib, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("--tester", required=True, help="path to ard-spec/conformance/bin/conformance-test")
ap.add_argument("--docs", default="docs")
ap.add_argument("--changed", nargs="*", default=None, help="files changed by the PR")
a = ap.parse_args()

loader = importlib.machinery.SourceFileLoader("ard_conformance", a.tester)
spec = importlib.util.spec_from_loader("ard_conformance", loader)
ct = importlib.util.module_from_spec(spec)
loader.exec_module(ct)

FENCE = re.compile(r"^```json[^\n]*\n(.*?)^```", re.M | re.S)
ALLOW = "<!-- ard-conformance: allow-warning -->"
changed = None if a.changed is None else {str(pathlib.Path(f)) for f in a.changed}
checked, failed = 0, 0
for md in sorted(pathlib.Path(a.docs).rglob("*.md")):
    text = md.read_text(encoding="utf-8")
    for m in FENCE.finditer(text):
        line = text.count("\n", 0, m.start()) + 1
        try:
            obj = json.loads(m.group(1))
        except ValueError:
            continue  # illustrative block (e.g. an HTTP request line); not a manifest
        if isinstance(obj, dict) and isinstance(obj.get("entries"), list):
            doc = obj
        elif isinstance(obj, dict) and "identifier" in obj and "type" in obj:
            doc = {"entries": [obj]}
        else:
            continue
        t = ct.ConformanceTester()
        with contextlib.redirect_stdout(io.StringIO()):
            t.validate_manifest(json.dumps(doc), f"{md}:{line}")
        checked += 1
        before = text[:m.start()].rstrip().splitlines()[-1:] or [""]
        warn_fails = ALLOW not in before[0] and (changed is None or str(md) in changed)
        for e in t.errors:
            print(f"{md}:{line}: error: {e}")
        for w in t.warnings:
            print(f"{md}:{line}: warning{'' if warn_fails else ' (not failing here)'}: {w}")
        if t.errors or (t.warnings and warn_fails):
            failed += 1
print(f"{checked} example(s) checked, {failed} failing")
sys.exit(1 if failed else 0)
