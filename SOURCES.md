# Références (recherche du 7 décembre 2026)
- https://www.anthropic.com/research/building-effective-agents — orchestration et évaluation; pas preuve de supériorité dans tous les cas.
- https://github.com/anthropics/skills/tree/main/skills/frontend-design — direction visuelle.
- https://github.com/openai/skills/tree/main/skills/.system/skill-creator — structure et chargement progressif.
- https://learn.chatgpt.com/docs/build-skills — format et emplacement Codex.
- https://agentskills.io/ — standard portable.
- https://github.com/vercel-labs/agent-skills — règles web, composition et performance React.
- https://github.com/nextlevelbuilder/ui-ux-pro-max-skill — catalogue multi-stack, inspiration; ne pas confondre popularité et efficacité.
- https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/459 — rapport de portabilité, fermé; ne prouve pas défaut actuel.
- https://www.designtokens.org/TR/2025.10/ — format stable DTCG, non W3C Recommendation.
- https://design-system.service.gov.uk/community/contribution-criteria/ — critères de contribution.
- https://www.w3.org/TR/WCAG22/ — critères web.
- https://storybook.js.org/docs/writing-tests/ — tests stories.
- https://playwright.dev/docs/best-practices — tests comportementaux.
- https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts — adaptation native Android.
Autres liens dans les références de chaque skill: à consulter selon la version du projet; tous n’ont pas fait l’objet d’une lecture exhaustive.

## V3 sources (2026-12-09)
- Material 3: https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts
- Carbon: https://www.carbondesignsystem.com/building-blocks/core/components/data-table/accessibility
- Atlassian: https://atlassian.design/get-started/content-design
- Spectrum: https://spectrum.adobe.com/page/design-tokens
- Fluent 2: https://fluent2.microsoft.design/design-tokens
- Primer: https://primer.style/product/getting-started/component-status/
- Ant Design: https://ant.design/docs/react/customize-theme/
- shadcn/ui: https://ui.shadcn.com/docs/registry

## V4 research (2026-12-09)
- https://developers.openai.com/blog/eval-skills — outcome/process/efficiency checks.
- https://www.anthropic.com/research/demystifying-evals-for-ai-agents — repeated trials, graders and traces.
- https://playwright.dev/docs/best-practices — isolated user-visible tests.
- https://playwright.dev/docs/trace-viewer — diagnostic traces.
- https://storybook.js.org/docs/ai/skills/test-stories — version-dependent story tests.
- https://storybook.js.org/docs/writing-tests/accessibility-testing — incomplete manual checks.
- https://www.w3.org/WAI/test-evaluate/ — tools cannot establish accessibility alone.
- https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes — adaptive window sizes.

## V4.1 — recherche du 9 décembre 2026
Sources consultées pour cette mise à jour, synthétisées et non copiées intégralement :
- https://github.com/anthropics/skills/tree/main/skills/frontend-design — intention spécifique au sujet, évitement des recettes interchangeables; aucune interdiction stylistique universelle.
- https://www.nngroup.com/articles/ten-usability-heuristics/ — heuristiques d'utilisabilité (non normatives).
- https://www.nngroup.com/articles/principles-visual-design/ — échelle, hiérarchie, équilibre, contraste, Gestalt.
- https://vercel.com/design/guidelines — détails d'implémentation, interactions, typographie et contenu; recommandations non universelles.
- https://www.gov.uk/guidance/government-design-principles — besoins, données, simplicité et itération.
- https://developer.apple.com/design/human-interface-guidelines/typography et https://developer.apple.com/design/human-interface-guidelines/layout — typographie, tailles adaptatives, layouts et localisation natifs.
- https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts — layouts list-detail, supporting pane et adaptation.
- https://www.w3.org/WAI/WCAG22/Understanding/reflow.html — reflow et exceptions pour contenus réellement bidimensionnels.
- https://www.w3.org/WAI/ARIA/apg/ et https://www.w3.org/WAI/ARIA/apg/about/introduction/ — patterns et conventions (APG non normatif, à distinguer de WCAG/ARIA).
- https://playwright.dev/mcp/snapshots — complémentarité données structurées et captures, usage conditionné aux outils disponibles.
Les produits Linear, Stripe, Figma, Notion, Airbnb, Apple et GOV.UK sont proposés comme références de benchmark; aucune expérience utilisateur comparative ni audit exhaustif de ces produits n'a été exécuté. Refactoring UI et Laws of UX sont des lectures complémentaires, non des normes ni des sources évaluées exhaustivement ici.
- https://lawsofux.com/ et https://www.refactoringui.com/ — lectures complémentaires sur la perception et le craft, non utilisées comme normes ni comme sources de résultats expérimentaux ici.

## V4.2 — recherches (10 décembre 2026)
- https://playwright.dev/docs/test-snapshots — environments de rendu reproductibles, références visuelles; aucun score esthétique.
- https://playwright.dev/python/docs/screenshots — API de capture; runner opt-in distinct du test runner natif.
- https://playwright.dev/python/docs/network — interception réseau, non équivalente à une isolation OS.
- https://playwright.dev/python/docs/locators — locators sémantiques et assertions sur l'état utilisateur.
- https://storybook.js.org/docs/writing-tests/visual-testing — tests visuels de stories; consulter version installée.
- https://www.nngroup.com/articles/usability-testing-101/ — tâches réalistes avec de véritables participants; E2E automatisé ne remplace pas l'observation utilisateur.
- https://www.w3.org/WAI/test-evaluate/ — évaluation de l'accessibilité avec plusieurs méthodes et personnes.
- https://developers.openai.com/blog/eval-skills — résultat, processus, style, efficacité et tests d'activation.
- https://www.anthropic.com/research/demystifying-evals-for-ai-agents — essais répétés, graders distincts, environnements isolés, calibrage humain.
Synthèses et implémentation originales, pas reproduction des documentations. Les versions des dépendances sont celles testées, pas une déclaration de dernières versions. Aucune mesure comparative réelle de l'intelligence des agents n'est revendiquée.

## V4.3 — vérifications du 10 décembre 2026
- W3C Design Tokens Community Group: https://www.w3.org/community/design-tokens/ — final community reports 2025.10; distinction standard communautaire/norme W3C.
- Resolver: https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/ — contexts et thèmes; le moteur V4.3 est un sous-format interne, pas une implémentation complète.
- WCAG 2.2: https://www.w3.org/TR/wcag22/ — seuils texte 1.4.3 et non-text 1.4.11, autres exigences de focus/reflow à tester séparément.
- Stylelint: https://stylelint.io/user-guide/rules/declaration-property-custom-property-allowed-list/ et https://stylelint.io/user-guide/rules/declaration-property-value-disallowed-list/ — règles property-aware plutôt que regex globales.
- Tailwind: https://tailwindcss.com/docs/theme — variables de thème, génération de classes et référence CSS; vérifier mapping de build plutôt que le nom de classe seul.
- MDN: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme et https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/forced-colors — intégration des widgets UA, préférences et couleurs forcées.
- TypeScript API (référence technique): https://github.com/microsoft/TypeScript/wiki/Using-the-Compiler-API — parse/AST; l'outil n'exécute pas le code du projet et ne résout pas tous les flux de données.
- Continuer à appliquer Spectrum, Fluent, Material, Ant Design, Carbon, Primer, Atlassian et shadcn/ui (référentiels précédents) pour la sémantique et le theming; ne pas copier identité visuelle.

## Pratiques UI · 13 décembre 2026

Les sources consultées, limites de transfert et comparaisons sont référencées dans le [bilan](knowledge/ui-practices-review.md) et les [lignes du registre](knowledge/ui-practices.md).
