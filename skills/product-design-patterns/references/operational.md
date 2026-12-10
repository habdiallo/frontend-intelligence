# Fiche de décision — product-design-patterns

## Décision de pattern
| Besoin | Option A | Option B | Critère |
|---|---|---|---|
| Comparer valeurs précises | tableau | cartes | précision, densité, clavier |
| Inspecter objets | list-detail | page distincte | contexte, retour, espace |
| Saisir plusieurs étapes | wizard | page unique | dépendances, reprise, relecture |
| Filtrer liste | barre persistante | panneau | fréquence, espace, état |
| Modifier valeur | inline | dialogue/page | risque, espace, validation |
Pour le pattern retenu : anatomie, états, variantes, interactions, data, accessibilité, adaptation et tests. Références externes inspirent, pas preuves. Un pattern peut rester propre à une feature; ne mutualiser que si contrat et usages justifient.

Référentiel détaillé dans le package complet : `knowledge/design-excellence/product-patterns.md`. Suivre le contrat de conception, respecter le périmètre et distinguer observation/hypothèse.

**Sources à consulter selon la tâche**
- https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts
- https://www.nngroup.com/articles/ten-usability-heuristics/
