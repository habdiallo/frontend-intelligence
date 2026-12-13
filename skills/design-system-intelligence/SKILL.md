---
name: design-system-intelligence
description: Select and reconcile design-system practices for UI architecture, tokens, components, themes, adaptive layouts and governance; use when designing or auditing a reusable system.
---
# Design System Intelligence
First inspect existing brand, components, licenses, tokens, platform, constraints and user tasks. Select one primary design direction; choose practices independently of visual style. Do not mix libraries by default.
Read only relevant references: [Material 3](references/material.md), [Carbon](references/carbon.md), [Atlassian](references/atlassian.md), [Spectrum](references/spectrum.md), [Fluent 2](references/fluent.md), [Primer](references/primer.md), [Ant Design](references/ant.md), [shadcn/ui](references/shadcn.md).
For each selected practice record source, local adaptation, rationale, owner, test and exception. Existing working system wins unless a demonstrated gap warrants change. Use profiles as heuristics, not mandatory stacks. Do not copy upstream assets or code without checking license. For structural changes use ADR and migration. Check lifecycle, token graph, interaction contract and theme states. Never assert full accessibility from automated checks.

## Token Integrity
Own typed primitive/semantic/component graph, existing-name mappings, core roles, paired theme overrides, contrast pairs, approved asset metadata, protected migrations and exceptions.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Distinguer source normative, bonne pratique, recommandation conditionnelle et préférence. Réutiliser les décisions TOK pertinentes, vérifier le cycle de vie du modèle externe et proposer une adaptation testable dans le système existant. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
Pour les formulaires et les commandes, confronter les exemples de la [référence Atlassian](references/atlassian.md) ou du système retenu aux marges cumulées, longueurs réelles, dépendances de saisie et sorties du dialogue. Documenter les limites de transfert dans les décisions existantes.
