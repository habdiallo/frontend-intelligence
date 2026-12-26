## Unreleased

- Support explicit light-only, dark-only and multi-theme policies across plans, token CSS, contrast checks, browser observations and Storybook. Regenerate plans after upgrading. Existing contracts keep requiring both palettes unless configured explicitly.

- Review explanatory copy for task value (TXT-04) and check visual hierarchy across widths and states (VIS-20). Regenerate plans and drafts after updating the practice register.
- Install Codex profiles as regular files, migrate checkout links and verify managed updates with `tooling/sync_adapters.py --install-codex` and `--check`. Protect unrelated profiles and local edits.

# Current evolution — 5.0.0

- Bind contextual UI decisions to the current plan and require their evidence in the single mission report. Regenerate plans and drafts. No compatibility path.
- Route functional UI tags to existing specialists. Separate applicable norms, recommended defaults, contextual guidance and aesthetic preferences.
- Add decision-level structural checks and coverage counts. See the [integration review](knowledge/ui-practices-review.md).

## 4.4.0

- Adopt Latest Only: external agent, no compatibility mode for previous CLI/schema generations. Historical code and validation artifacts remain in Git.
- Consolidate into one `engine/fi.py` CLI, flat mission plan and report, named capability modules and a single assessment workflow. Token, theme and Storybook runtime inputs are checked when required by the current plan; missing evidence remains unverified.
- Update active instructions, references, fixtures and tests together; centralize shared token policy; generate agent adapters from canonical profiles. Retire obsolete structural validators, comparison CLI and historical documentation/reports.
- Preserve the strict design and quality principles, distinguish test scope from certification, and document remaining tool/runtime limits. No behavior benchmark on real agents claimed.

# Changelog
## 4.1.0 — Design Excellence
- 12 skills ciblés ajoutés, 12 agents existants enrichis, adaptateurs exemples régénérés.
- Design brief et exploration, critique indépendante, catalogue de signaux contextualisés, craft, ergonomie, continuité et patterns.
- Nouveau `engine/v41.py` : plan V4 imbriqué, phase concept/rendue, critères/évidence/finding, intégrité des fichiers, verdict combiné; tests nouveaux.
- Templates, référentiels et scénarios d'évaluation. Aucun modèle, API, dépendance ou nouveau navigateur imposés.
- Les moteurs et tests V4.0 sont conservés. Le rapport V4.1 n'est pas interchangeable avec le rapport V4.0.
- Aucun benchmark comportemental exécuté; aucune certification esthétique, UX ou WCAG; aucune orchestration réelle ajoutée.
## 4.0.0
Evidence Foundation : scanner, couverture Storybook, preuve liée au snapshot, intégration navigateur optionnelle, benchmark statistique.

## 4.2.0 — Visual Engineering & Experience Assurance
- Preserve V4.1 and all 31 skills/12 profiles. Extend relevant skills and adapters, without multiplying roles.
- Add reviewed visual contract with isolated viewport/theme/locale/touch/motion cases, explicit readiness, actions/assertions, computed-style probes and cross-page contracts.
- Add opt-in Chromium local runtime/standalone fixture capture, repeated images, content hashes, checks and no fabricated fallback.
- Add PNG diff/heatmap, exact-context comparison, review packets and runtime-only V4.1 evidence references.
- Add matched repeat-trial benchmark analysis with explicit incompleteness, regressions and cost budgets; task bank and blank data template.
- Add offline Figma/code/Storybook reference validator (not synchronization).
- Test real offline fixture rendering and deliberate drift/assertion failures. Loopback browser navigation blocked in build environment, so live runtime remains UNVERIFIED. No model evaluation, multimodal judge invocation, native tests, direct Figma integration or WCAG certification.

## 4.3.0 — Token-First & Design System Integrity
- Preserve V4.2 engines, 12 agents and 31 skills; reinforce agent/adapter mandates and local references.
- New typed token graph, explicit light/dark roles and contrast pairs, deterministic CSS, existing CSS name mapping, generated utility/asset metadata controls.
- CSS syntax and TypeScript AST candidate lint, exact temporary exceptions, nonzero gates for failed/unverified analysis, static import/name inventory. Unsupported native/frameworks remain unverified.
- Paired theme runtime contract and combined V4.1/V4.2 assessment, Storybook matrix check, optional system theme controller + offline Chromium demo, CI template.
- No automatic migration or universal analyzer; no live app/native/agent benchmark claims.
