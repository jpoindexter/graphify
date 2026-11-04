# Full-suite skip audit — 2026-11-04

The starting suite reported 9,702 passed, 186 skipped and one expected failure.
The 186 original skip reports break down as follows; collection skips also hid
whole modules, so enabling them increases the total test count.

| Reports | Original cause |
| ---: | --- |
| 161 | Missing optional dependencies, including collection-level module skips |
| 12 | Windows-only behavior |
| 8 | Case-sensitive filesystem required |
| 2 | Fixture assumptions (all bundles now ship; standalone namespace is not modeled) |
| 1 | Native clustering requires Python >=3.13 |
| 1 | TOML fallback requires Python 3.10 |
| 1 | Compatible host C preprocessor required |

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

## Executed in CI

[Successful full matrix](https://github.com/jpoindexter/graphify/actions/runs/41829666501)
on source commit `fcef487bb82dbc58e52b5d6eb8981e39a7d6a557`:

| Runner | Python | Passed | Skipped | Failed |
| --- | --- | ---: | ---: | ---: |
| Linux | 3.10 | 10,015 | 18 | 0 |
| Linux | 3.12 | 10,015 | 18 | 0 |
| Linux | 3.13 | 10,015 | 18 | 0 |
| Linux | 3.14 | 10,015 | 18 | 0 |
| macOS | 3.12 | 10,006 | 27 | 0 |
| Windows | 3.12 | 9,929 | 104 | 0 |

All six full-suite jobs and the skill-generation/Pi guard jobs passed. The final
suite collects 10,033 tests per runner; two cache regressions were added after
the earlier local full run. Every skipped case ID in these reports has an
executed pass in another report or the local run, including the real-service
checks. There are zero expected failures. The machine-readable comparison is
`skip-audit-2026-11-04.json`; raw JUnit reports are retained as CI artifacts.

Windows CI exposed and verified additional fixes:

- Extended-length Windows prefixes are stripped consistently from cache
  identities, including UNC roots; I/O retains long-path support. This preserves
  symlink aliases, portable stat-index keys and correct root-dependent hashes.
- Shell fixtures explicitly resolve Git Bash instead of letting Windows select
  its WSL launcher; interpreter fixtures exclude ambient `graphify.exe` launchers.
- Permission-error injection matches the real long-path I/O spelling, path
  assertions respect graph/native conventions, and memo tests measure warmed
  lookups separately from the underlying Windows resolver's cache misses.
- A Windows focused regression step passes before its full-suite run.

The local full run preceded these Windows fixes; focused local checks passed
and the six final CI suites executed the updated source. Live service coverage
is local; CI does not start Ollama or FalkorDB. Passing this suite does not
establish extraction accuracy for arbitrary input or production compatibility.
