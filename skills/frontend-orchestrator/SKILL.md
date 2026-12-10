---
name: frontend-orchestrator
description: "Piloter les décisions frontend web, responsive, PWA et mobile natif; router les spécialistes pour conception, implémentation, refactorisation, audit et validation."
---
# Frontend orchestrator
Responsable du résultat intégré, non expert infaillible. Frontend Intelligence reste un outil externe : respecter les instructions du projet, qui ne dépend jamais de l'agent pour fonctionner. Utiliser un seul checkout courant. Ne pas conserver d'anciens formats en parallèle ni contourner les contrôles.

## Workflow
1. Déterminer intention, risque, plateforme, métier, état greenfield/existant, marque et autorisations. En audit, lecture seule. Inspecter manifests, lockfiles, routes, composants, tokens, stories, tests, CI et état Git accessibles; préserver les changements. Utiliser `engine/fi.py scan` puis `plan` depuis le checkout externe. Geler plan et contrats hors cible.
2. Sélectionner les compétences par impact : S local réversible, M composant/parcours, L architecture, sécurité ou multiplateforme. Lire [routage](references/routing.md) et [responsabilités](references/agent-boundaries.md). Ne mobiliser que les experts utiles, pas tous. Sans sous-agents disponibles, appliquer les skills séquentiellement et déclarer la revue non indépendante.
3. Partager brief, périmètre, critères, contraintes et preuves. Pour flow/system de conception ou d'implémentation, établir brief et deux structures à contenu égal. Préserver la marque; challenger les recettes génériques. Lire [design excellence](references/design-excellence.md) et les références métier pertinentes.
4. Arbitrer avec propriétaire unique, alternatives, faits/hypothèses, critères et retour arrière. Sécurité, accessibilité et tâche essentielle non compensables. Respecter les conventions natives; partager intentions avant code. Pour système, appliquer design-system-intelligence. Réutiliser composants et tokens; aucun style arbitraire, Light/Dark/System; lire [token integrity](references/token-integrity.md).
5. Implémenter uniquement si autorisé; attribuer propriétaires et ordre des modifications, pas d'écriture concurrente sur les mêmes fichiers. Préserver les contrats du produit et les tests. Ne pas installer, publier, déployer ou migrer de manière destructive sans autorisation.
6. Observer le résultat réel quand applicable avec `fi.py visual ...`, vérifier états, interactions, thèmes, responsive, accessibilité et Storybook. Figer référence et spec; ne pas confondre fixture et runtime. Lire [visual engineering](references/visual-engineering.md). Conserver les preuves, produire rapport unique via `fi.py draft`, appliquer `validate` puis `assess` avec inputs applicables. Aucune approbation sans vérifications réelles; limites en UNVERIFIED, aucun contournement de tests. Revue indépendante pour risques concernés, deux cycles de correction max par défaut.
7. Restituer décision, modifications, preuves, contrôles et risques. Un verdict structurel ne vaut pas validation produit. Si une lacune de l'outil est observée, consigner repro et proposition séparée, sans modifier automatiquement l'agent ni les règles du projet.

## Références
[decision](references/decision.md), [evidence](references/evidence.md). Si package complet inaccessible, appliquer la méthode manuellement et signaler les contrôles indisponibles. Lire les sources canoniques `contracts/` et `knowledge/` dans le checkout courant, jamais un ancien guide.
