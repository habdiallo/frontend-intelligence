# Frontend Intelligence V4 — Evidence-driven engineering
Portable suite derived from V3: 12 roles, 19 skills, eight Design System reference cards, six profiles. New executable discovery, named Storybook coverage, snapshot-bound structural validation, optional local Chromium probe and matched-trial summary. Python 3.9+ for core; browser integration requires Playwright and a browser. No automatic agent launch or dependency installation.

## Install
Keep the full package outside the target repository for audit. Copy `skills/` into `.agents/skills/` for Codex or `.claude/skills/` for Claude Code according to your installed version; merge AGENTS.md into existing instructions (CLAUDE.md for Claude as appropriate). Point orchestrator to full package path. Agent examples in adapters/ are inherited, not runtime-validated; verify support before installation. No credentials needed. Do not overwrite existing configuration.

## Run (from package root)
```sh
python -m unittest discover -s engine
python engine/v4.py scan /path/to/project > /tmp/fi-context.json
python engine/v4.py plan /path/to/project --mode audit --platform web --risk M visual storybook > /tmp/fi-plan.json
python engine/v4.py coverage fixtures/demo/story-index.json fixtures/demo/story-contract.json
```
Last command intentionally fails because Disabled is missing. For your app use built Storybook index.json and an independently reviewed required map, not the fixture. V3 token check remains available: `python engine/v3.py token-check templates/tokens.json`.

Optional browser inspection: start an authorized local test server yourself; install Playwright in an isolated environment if approved (`python -m pip install playwright`, `python -m playwright install chromium`), then `python integrations/browser/inspect.py http://127.0.0.1:3000 /tmp/fi-observation --widths 320 390 768 1440`. Output directory must not already exist. Use synthetic data, no production login. Only local URLs, Chromium, static viewport observations; external resources blocked, potentially changing page rendering. For real tests use project Playwright config. Browser navigation was blocked by environment policy during development; integration is not runtime validated end-to-end. See validation/.

## Evidence report
Retain approved plan externally unchanged. JSON report has `plan_id` (plan.id), `snapshot` (current scan.snapshot), `builder`, `gates` array. Each required gate has `id`, `status` PASS/FAIL/UNVERIFIED; PASS requires nonempty evidence array of `{path, sha256, method}` relative to evidence root. Independent review needs a distinct reviewer field. Run `python engine/v4.py validate /path/to/project /tmp/fi-plan.json /tmp/fi-report.json --evidence-root /tmp/fi-evidence`. Exit 0 only for STRUCTURAL_PASS (not release approval); all other verdicts nonzero. Read-only mode checks partial snapshot unchanged. Implement mode allows changed snapshot; reviewer must check authorized diff separately. Hashes are not signatures and cannot prove when/how evidence was collected. Trusted external plan and real review remain essential.

## Benchmark
See evals/v4-protocol.md; `python engine/benchmark.py trials.json` compares recorded matched trials. No agent trials have been run. Never infer effectiveness from unit tests.

## Boundaries
Scanner is filename/regex heuristic, not AST; scans selected text files, skips hidden/large/generated paths, cannot detect all changes or resolve dependencies. Story coverage checks presence, not quality. Drift/duplication candidates are not defects. No automatic Figma sync, native simulator, axe, Lighthouse, visual diff or automatic corrections. Framework and pattern references are starters. No universal accessibility certification. V3 engines retained for backward compatibility; prefer V4 for new plans.

## Prompt
Use frontend-orchestrator and V4. Discover the project in read-only mode, choose only relevant skills, retain plan and baseline, identify tool limitations, and propose decisions with evidence. Do not modify files without authorized implementation scope. Verify runtime where available and never turn missing checks into PASS.
