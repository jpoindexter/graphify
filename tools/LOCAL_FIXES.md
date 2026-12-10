# Local Graphify fixes on this machine

This checkout tracks the personal fork https://github.com/jpoindexter/graphify
(`origin`); https://github.com/Graphify-Labs/graphify remains `upstream`.
It is the source of the global uv tool, on branch
`codex/persistent-graphify-fixes`. uv's saved requirement is editable, with
`pdf,sql` extras and the existing pytest/imageio-ffmpeg additions. Ordinary
`uv tool upgrade graphifyy` retains this source; it does not fetch new Git commits.
Do not replace it with a fresh PyPI install, which would bypass these fixes.

## What must survive

- The canonical skill generator fragments use the running Codex session for
  semantic extraction, retain the full requested corpus, and dispatch bounded
  waves. Configured provider keys do not select another provider.
- Full HTML export passes the actual node count. As of 0.9.129, large graphs
  retain nodes and links in the upstream Canvas renderer with precomputed positions.
- Generated skills and their expected snapshots are committed alongside the
  canonical fragments. Edit fragments, then regenerate, rather than editing
  only installed SKILL.md copies.
- The Agents, Codex, and Claude global copies are installed from these sources.
  Graphify's existing version-stamp refresh handles newer package versions.

## Update without dropping the fixes

Keep unrelated changes safe first. With a clean checkout, fetch `upstream`, merge
`upstream/v8` into this local branch (do not reset to upstream), and stop on any
conflict. Use `git merge --abort` to restore the previous version if necessary.
For uncertain upstream changes, do the merge and checks in a temporary Git
worktree before advancing this installed checkout. Never force through conflicts.

Use the tool's Python for generation and checks:

```sh
/Users/jasonpoindexter/.local/share/uv/tools/graphifyy/bin/python3 -m tools.skillgen --bless
/Users/jasonpoindexter/.local/share/uv/tools/graphifyy/bin/python3 -m tools.skillgen
/Users/jasonpoindexter/.local/share/uv/tools/graphifyy/bin/python3 -m tools.skillgen --check
/Users/jasonpoindexter/.local/share/uv/tools/graphifyy/bin/python3 -m pytest tests/test_export.py tests/test_html_theme.py tests/test_html_script_breakout.py tests/test_skillgen.py -q
```

Review generated changes before saving them. After checks, refresh the existing
three skill copies through Graphify's installer helper, which preserves a backup
when a copy differs and installs references atomically:

```sh
/Users/jasonpoindexter/.local/share/uv/tools/graphifyy/bin/python3 -c 'from graphify.install import _copy_skill_file; [_copy_skill_file(p) for p in ("agents", "codex", "claude")]'
```

## Recovery and proof

A standalone commit patch and this guide are backed up outside the checkout at
`~/.local/share/graphify/local-fixes/`. On a clean compatible checkout,
`git am --3way` can restore the patch; stop and resolve conflicts rather than
replacing new upstream code blindly. Restore the durable tool requirement with:

```sh
uv tool install --editable '/Users/jasonpoindexter/Documents/GitHub/Projects/graphify[pdf,sql]' --with pytest --with imageio-ffmpeg --force
```

Then refresh the skills as above. The receipt at
`~/.local/share/uv/tools/graphifyy/uv-receipt.toml` must contain an `editable`
requirement pointing to this checkout.

Verified 2026-11-04: forced editable reinstall, ordinary uv upgrade check (no
newer package available), exact installed-skill/source comparisons, generated
artifact consistency, and 161 focused tests. Browser search and neighbor jumps
passed with 50,104 nodes, 140,585 links, zero hidden nodes, and small-graph
animations preserved. Browser evidence is in Open Pen's
`graphify-out/navigation-checks.json` and `navigation-performance.json`.
No future upstream release or merge compatibility is implied by these checks.

In the 0.9.129 integration, the upstream Windows cache normalization replaces the earlier local implementation. A browser check selected the final node in a synthetic 5,001-node Canvas export. The per-host generated skills still carry the local extraction and export guidance.
