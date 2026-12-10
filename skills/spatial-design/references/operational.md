# Fiche de décision — spatial-design

## Choisir une densité
| Contexte | Hypothèse à vérifier |
|---|---|
| Opérateur clavier, tâches répétées | densité compacte, filtres persistants, focus visible |
| Grand public, tactile occasionnel | zones tactiles confortables, gestes simples, aide contextuelle |
| Lecture longue | largeur lisible, rythme typographique, peu de chrome |
| Éditeur expert | canevas prioritaire, panneaux adaptatifs, raccourcis |
**Inspecter :** marges et gouttières, gap intérieur/extérieur, taille cible vs taille visuelle, alignement, largeur utile, max-width, espaces à chaque changement de taille. Comparer même écran/état compact et large, inclure intermédiaires et zoom. Un débordement horizontal de tableau peut être nécessaire dans une région dédiée; ne pas cacher les colonnes indispensables.

Référentiel détaillé dans le package complet : `knowledge/design-excellence/craft-playbook.md`. Suivre le contrat de conception, respecter le périmètre et distinguer observation/hypothèse.

**Sources à consulter selon la tâche**
- https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts
- https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
