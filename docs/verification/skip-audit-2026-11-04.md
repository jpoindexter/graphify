# Full-suite skip audit — 2026-11-04

The starting suite reported 9,702 passed, 186 skipped and one expected failure.
Missing optional packages accounted for most skips; collection skips also hid
whole modules, so enabling them increases the total test count.

## Changes

- Manifest dependency references now share canonical module anchors across
  manifests and code imports. The former expected failure is an ordinary test,
  covers different dependency versions, and has a stale-cache regression.
- The missing-bundle installer test now supplies an isolated package without a
  bundle and exercises the real fallback copier, even when every bundle ships.
- The C++ collision fixture now exercises a modeled class inside its namespace;
  namespace qualification, containment and distinct identity are asserted.
  Missing control declarations fail instead of silently skipping.
- CI retains Linux Python 3.10/3.12/3.13/3.14 and adds Windows/macOS Python 3.12.
  Every matrix job retains its JUnit report, including skip reasons.
- Earlier fixes in this commit preserve valid JS/TS literal NULs during parsing,
  support macOS Bash tracing in the shell-safety tests, and keep generated skill
  cores within their size limit.

## Executed locally

Python 3.12 on macOS, all previously missing optional test dependencies installed,
with a temporary case-sensitive APFS test directory:

```text
10016 passed, 15 skipped, 2776 warnings in 376.01s
```

This includes two real Ollama tests using local `qwen3:0.6b` and two real FalkorDB
tests against an isolated container bound to loopback port 16379. No Gemini or
other external model provider was used. It also includes the eight formerly
skipped case-sensitive filesystem cases. All five skill-generator validators pass.

The remaining local skips are applicability gates:

| Count | Gate | Verification target |
| ---: | --- | --- |
| 12 | Windows path, drive, read-only and MAX_PATH behavior | Windows CI |
| 1 | Native Leiden backend on Python >=3.13 | Linux Python 3.13/3.14 CI |
| 1 | Python 3.10 `tomli` fallback | Linux Python 3.10 CI |
| 1 | Host `cpp` cannot preprocess the fixture | Linux CI |

Remote results must be checked after push; a configured matrix alone does not
establish that these paths passed. Live service coverage is local; the CI matrix
does not start Ollama or FalkorDB. Passing this suite does not establish extraction
accuracy for arbitrary input or production service compatibility.
