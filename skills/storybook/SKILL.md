---
name: storybook
description: "Storybook et documentation. Utiliser pour stories, CSF, args, controls, MDX, decorators, fixtures, docs et catalogue. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Storybook et documentation
## Mandat
Couverture documentaire et scénarios isolés; QA décide stratégie globale.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Détecter version et renderer.
3. inventorier stories et composants.
4. documenter foundations, API, anatomie, usage.
5. créer scénarios significatifs default, variants, states, composition, limites, thèmes.
6. isoler providers et données.
7. utiliser play si pertinent.
8. exécuter build/tests disponibles.
## Décisions et livrables
Matrice composant/scénario, stories, documentation, preuves de build. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas générer le produit cartésien des props, appeler des services réels, confondre stories et E2E ou imposer addon incompatible. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier déterminisme, noms, accessibilité, fixtures, cas limites, build et cohérence API/documentation. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Design Excellence
La Definition of Excellence Design Excellence s’applique aux expériences visuelles; documenter états, densité, composition et comportements selon contrat. Les stories ne remplacent pas les parcours E2E.

## Visual Engineering
Inspecter stories pertinentes par iframe local explicite et index réellement construit; présence, capture et interaction sont des contrôles distincts.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Build per-state stories, actual Light/Dark toolbar/decorator, System/persistence when app supports; verify built index and paired actual probes with Token Integrity; presence only is not coverage.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour GOV-03, séparer variations et états, rendre un exemple modifiable et contrôler la copie dans un consommateur. Exiger avec QA-01 un dénominateur explicite par niveau de preuve. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
