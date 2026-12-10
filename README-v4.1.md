# Frontend Intelligence 4.1 — Design Excellence Edition

A suite for frontend web, responsive/PWA and native mobile design and engineering. Version 4.1.0; 12 role profiles, 31 Agent Skills, 8 Design System references, 6 product profiles, executable Python contracts. It extends V4.0 (discovery, Storybook coverage, evidence, benchmark helper) with deliberate design, contextual anti-generic critique, visual craft and experience continuity. No model or framework imposed, no automatic agent launch, no network/installation by core engines. The tools do not certify beauty, UX quality, accessibility or release readiness.

## Start here

1. Extract the **entire** archive in a stable directory accessible to your coding agent, preferably outside the target project for read-only audits. Keep `engine/`, `policies/`, `knowledge/`, `contracts/`, etc. together. Python 3.9+ required by core; tests executed with the runtime version in `validation/v4.1/summary.json`.
2. In your project's agent instruction file merge the supplied `AGENTS.md` rules; don't overwrite your existing instructions. For Claude Code, merge into `CLAUDE.md` as appropriate. Set the full path of this extracted package in the project instructions. Copy all 31 skill directories as appropriate to your installed agent's discovery directory (`.agents/skills/` for Codex or `.claude/skills/` for Claude Code; verify version support). Do not nest the whole package inside the skill directory.
3. Optional agent adapters: `adapters/codex/agents/` and `adapters/claude/agents/` contain example profiles regenerated from `agents/`. Verify host support, paths and permissions before copying; do not overwrite existing agents. No actual Codex or Claude Code runtime delegation was tested. If no sub-agents are available, follow relevant skills sequentially and declare review not independent.
4. From package root run tests and the read-only scanner:

```sh
python -m unittest discover -s engine
python engine/v4.py scan /path/to/project
```

5. For a meaningful visual/UX audit (read-only), generate a V4.1 plan and a draft report in an external writable directory:

```sh
python engine/v41.py plan /path/to/project --mode audit --platform web --risk M --design-scope flow visual storybook > /tmp/fi41-plan.json
python engine/v41.py draft /path/to/project /tmp/fi41-plan.json --builder frontend-agent > /tmp/fi41-report.json
```

Include `storybook` only if applicable. Use `--platform native` or `both` for native or mixed projects. Modes: `audit`, `design` (concept), `implement` (authorized scope); risk S/M/L; profile existing/enterprise/consumer/creative/developer/mobile/brand; design scope auto/none/local/flow/system. Auto infers based on declared tags, not project intent. For meaningful visible work always label impact. System scope adds system gates, visual work cannot be downgraded by explicit scope. The skill pool is not an instruction to launch all agents.

6. For a new flow or system (design or implement) generate a brief template and fill it before choosing the solution:

```sh
python engine/v41.py brief-template /path/to/project /tmp/fi41-plan.json > /tmp/fi41-brief.json
python engine/v41.py brief /path/to/project /tmp/fi41-plan.json /tmp/fi41-brief.json
```

The blank template deliberately does not validate. Retain the approved plan unchanged and record actual evidence/hypotheses. Put the completed brief in the combined report. Explore two meaningful structural alternatives with the same content and goals; no change of visual identity without authorization. For scope local no full brief required. For audit the task is inspection first.

7. Use project tools and the state matrix; collect authorized evidence, inspect actual rendering, record criteria, anti-pattern signals, findings, resolution and exceptions in the draft. The draft uses UNVERIFIED; do not promote status without real inspection. Capture relevant screens/contexts for responsive and native; retain artifact files outside target. Do not copy real PII or secrets. Independent review if required by risk and feasible. Do not weaken tests or rewrite the plan for a pass.

```sh
python engine/v41.py validate /path/to/project /tmp/fi41-plan.json /tmp/fi41-report.json --evidence-root /tmp/fi41-evidence
```

Create evidence directory before validating. Exit 0 only for STRUCTURAL_PASS (or successful plan/template generation). FAIL, INVALID, UNVERIFIED exit 1. `critique` command can check the design_review JSON separately. See [contract](contracts/design-excellence.md) for precise schema, and [demo](fixtures/design-excellence/README.md) for commands with a deliberately unverified report. All previous V4 commands remain; use V4.1 for new design work. Do not pass a V4.0 report directly to the V4.1 validator.

## Design Excellence

12 added skills: design-excellence, anti-ai-aesthetics, art-direction, visual-composition, typography-craft, spatial-design, interaction-design, cognitive-ergonomics, design-craft, product-design-patterns, design-critique, experience-continuity. All existing agents and 19 skills retained; responsibilities clarified, not 12 new agents.

[Knowledge index](knowledge/design-excellence/README.md) • [25 contextual signals](knowledge/design-excellence/anti-pattern-catalog.md) • [Definition of Excellence](knowledge/design-excellence/definition-of-excellence.md) • [Decision protocol](knowledge/design-excellence/design-review-protocol.md) • [Pattern library](knowledge/design-excellence/product-patterns.md)

A common font, rounded cards, purple accents, gradients and minimalism are not inherently wrong. An unjustified choice can be wrong regardless of aesthetic trend. Design for the task, user, platform and brand. Verify hierarchy, composition, typography, density, visual identity, craft, interaction, error/recovery, continuity, accessibility and system rules. A blocker/major cannot be averaged away by beautiful visuals. A minor exception needs an explicit reason and approver. Concepts are not production proof.

## Prompt to activate

> Utilise Frontend Intelligence V4.1, frontend-orchestrator et design-excellence. Inspecte d’abord le projet en lecture seule. Définis la tâche, le contexte, le périmètre, la stack, la marque et le profil utilisateur; route uniquement les expertises pertinentes. Pour un nouveau parcours ou une refonte, établis un Design Brief et compare deux alternatives structurelles à contenu égal. Challenge les choix graphiques génériques sans interdire de styles ni modifier la marque sans autorisation. Préserve les composants, tokens et conventions; maîtrise hiérarchie, typographie, densité, affordances, interactions, erreurs et continuité responsive/native. Observe le rendu réel, compare les états et les plateformes, fais une critique indépendante si nécessaire, corrige dans le périmètre autorisé (deux cycles max par défaut). Utilise engine/v41.py, conserve le plan et les preuves, distingue concept, rendu, test et hypothèse. N'invente aucun résultat, n'annonce pas de livraison sur la seule foi d'un STRUCTURAL_PASS. Signale les blocages et limites.

## Prior capabilities retained

- `engine/v4.py scan`, `coverage`, `plan`, `validate` (legacy V4); `engine/v3.py token-check`, original templates and design-system profiles; Storybook and component lifecycle protocols.
- Optional `integrations/browser/inspect.py` local Playwright Chromium probe. Read [V4.0 README](README-v4.0.md) before use. Browser execution was blocked in the prior V4 environment; no new successful browser test is claimed in this release. It does not analyze visual quality automatically; use real project tools and the V4.1 review protocol.
- `engine/benchmark.py` compares recorded matched trials; [V4.1 evaluation protocol](evals/design-excellence-protocol.md) and 15 new scenarios are not-run. No behavioral superiority claimed from unit tests.

## Validation and limitations

See `validation/v4.1/` for new test log, CLI demos and package validation. Previous `validation/` logs are historical V4.0 results. The engine is deterministic and offline but its inputs (tags, declared facts, findings, reviewer, evidence metadata) are supplied by agents/users. Hashes prove file integrity, not truth or provenance; image validation is a header sanity check, not pixel or aesthetic evaluation. The V4 scanner is partial and heuristic. Criteria coverage checks only minimal declared contexts; not all devices, routes, states, native targets, locales or WCAG requirements. Human review, actual user testing and project-specific QA remain necessary. No automatic visual diff, native simulators, Figma synchronization, AST duplication analysis, CI installation or automatic multi-agent launch added. No complete verification of Codex/Claude runtime adapters or agent behavior. No interface can be guaranteed perfect.
