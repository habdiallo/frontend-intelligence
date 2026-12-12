---
name: frontend-testing
description: "Tests frontend. Utiliser pour unitaires, composants, intégration, E2E, visuels, accessibilité, CI, appareils. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Tests frontend
## Mandat
Stratégie de test et preuves d’exécution; pas validation esthétique seule.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Identifier risques et contrats.
3. choisir niveau minimal probant.
4. construire fixtures déterministes.
5. tester comportements visibles et erreurs.
6. ajouter E2E des parcours critiques.
7. comparer captures.
8. exécuter commandes réelles.
9. rapporter flakes et couverture non testée.
## Décisions et livrables
Plan de test, tests, commandes, résultats et artefacts. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas remplacer assertions par snapshots seuls, accepter baselines sans revue, masquer échecs ou inventer résultats. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier isolement, locators sémantiques, données non production, absence de waits arbitraires, CI et tests des régressions. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Design Excellence
Appliquer les critères du plan courant et conserver preuves de contexte; tester le rendu et les interactions séparément; aucune réussite inventée.

## Visual Engineering
Utiliser le runner Visual Engineering opt-in avec assertions d’issue utilisateur; conserver les baselines; séparer résultats objectifs et contrôle humain.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Run strict static CI, paired computed-style runtime tests, Storybook interaction/a11y, persistence and regression checks; never downgrade FAIL/UNVERIFIED.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour QA-01, fournir des preuves par combinaison pertinente de composant, état, thème et support. Déclarer numérateurs et dénominateurs séparés pour index, rendu, interaction et accessibilité. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
