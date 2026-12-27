---
name: design-system-intelligence
description: Select and reconcile design-system practices for UI architecture, tokens, components, themes, adaptive layouts and governance; use when designing or auditing a reusable system.
---
# Design System Intelligence
First inspect existing brand, components, licenses, tokens, platform, constraints and user tasks. Select one primary design direction; choose practices independently of visual style. Do not mix libraries by default.
Read only relevant references: [Material 3](references/material.md), [Carbon](references/carbon.md), [Atlassian](references/atlassian.md), [Spectrum](references/spectrum.md), [Fluent 2](references/fluent.md), [Primer](references/primer.md), [Ant Design](references/ant.md), [shadcn/ui](references/shadcn.md).
For native mobile and React Native, draw inspiration as needed from [gluestack Patterns](https://gluestack.io/patterns), [NativeBase](https://docs.nativebase.io/), [React Native Paper](https://reactnativepaper.com/), [Wix React Native UI Lib](https://wix.github.io/react-native-ui-lib/), [UI Kitten](https://akveo.github.io/react-native-ui-kitten/) and its [Storybook](https://akveo.github.io/react-native-ui-kitten/storybook).
For each selected practice record source, local adaptation, rationale, owner, test and exception. Existing working system wins unless a demonstrated gap warrants change. Use profiles as heuristics, not mandatory stacks. Do not copy upstream assets or code without checking license. For structural changes use ADR and migration. Check lifecycle, token graph, interaction contract and theme states. Never assert full accessibility from automated checks.

## Politique de thème

Lire `theme_policy` dans le plan et le contrat du projet. Distinguer les palettes proposées par le produit de la préférence de son système d’exploitation.

- `light-only` conserve une palette claire, y compris si le système préfère le sombre.
- `dark-only` conserve une palette sombre, y compris si le système préfère le clair.
- `multi-theme` vérifie les deux palettes à contexte identique, la sélection et la préférence système.

Sans choix explicite, conserver les exigences de `multi-theme`. Ne pas déduire une politique d’une palette absente. Pour une palette unique, vérifier aussi la préférence système opposée sans inventer de sélecteur. Préserver les couleurs forcées, les contrôles de contraste, le focus et la charte. Respecter les noms des rôles existants via `css_variables`, notamment les alias de focus contextuels.

## Token Integrity
Own typed primitive/semantic/component graph, existing-name mappings, core roles, overrides for each supported palette, contrast pairs, approved asset metadata, protected migrations and exceptions.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Distinguer source normative, bonne pratique, recommandation conditionnelle et préférence. Réutiliser les décisions TOK pertinentes, vérifier le cycle de vie du modèle externe et proposer une adaptation testable dans le système existant. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
Pour les formulaires et les commandes, confronter les exemples de la [référence Atlassian](references/atlassian.md) ou du système retenu aux marges cumulées, longueurs réelles, dépendances de saisie et sorties du dialogue. Documenter les limites de transfert dans les décisions existantes.

## Pertinence de l’information et sobriété rédactionnelle

Appliquer **TXT-04** à chaque texte explicatif, y compris ceux déjà présents. Supprimer les rappels de comportements évidents et les répétitions entre titre, description, libellé et aide. Préférer un libellé précis ou une interaction compréhensible à une explication permanente. Réserver l’aide à la demande aux précisions secondaires.

Avant de conserver ou d’ajouter un message, répondre à ces questions dans le contexte de la tâche.

1. Quelle information nouvelle apporte-t-il ?
2. Quelle erreur concrète permet-il d’éviter ?
3. Sans ce message, que manquerait-il à l’utilisateur pour comprendre, décider ou agir ?
4. Une meilleure formulation ou un autre agencement permettrait-il de s’en dispenser ?

Si aucun apport concret ne subsiste, retirer le message. Si une règle métier inhabituelle, une conséquence importante ou un risque d’erreur exige une explication, la placer près de la décision concernée, au moment utile. Préserver les mentions obligatoires, les consignes de sécurité et les informations nécessaires à l’accessibilité.

## Composition adaptative et hiérarchie visuelle

Appliquer **VIS-20** à chaque largeur utile. Identifier le contenu prioritaire, l’action principale et les commandes secondaires. Regrouper les commandes liées. À chaque changement de disposition, comparer les agencements possibles avec les mêmes données, surtout en vue compacte. Garder une hauteur cohérente entre commandes voisines, aligner leurs contenus et vérifier les proportions et les espacements. Corriger les retours à la ligne qui isolent inutilement une commande ou créent du vide.

Vérifier la place laissée au contenu par la navigation, la recherche, les filtres et le tri. Replier d’abord les actions secondaires. Une icône seule convient si son sens est reconnaissable et son nom accessible. Préserver le repérage des critères actifs, les unités, les cibles tactiles et l’ordre de lecture. Laisser grandir le groupe si le texte agrandi l’exige.

**Vérification du rendu.** Examiner sur les plateformes visées les formats ordinateur, tablette et mobile, les largeurs intermédiaires de part et d’autre des seuils et, sur le web, 320 px CSS. Comparer les états vides, en chargement, remplis, sélectionnés et désactivés avec les libellés les plus longs, les compteurs, les badges et le texte agrandi. Même sans défilement horizontal, vérifier que l’utilisateur repère la tâche prioritaire, atteint les commandes et voit le contenu utile. Consigner les observations et les limites dans le rapport de mission.
