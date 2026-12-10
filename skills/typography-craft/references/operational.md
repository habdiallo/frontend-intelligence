# Fiche de décision — typography-craft

## Matrice de vérification typographique
| Données | Vérifier |
|---|---|
| Texte FR/DE long, AR RTL | wrapping, direction, labels, ordre |
| Montants, signe négatif, zéro, 1 234 567 | alignement, séparateurs, unité |
| Zoom texte/reflow | lisibilité, actions visibles, pas de clipping |
| Fallback et chargement lent | variations de largeur, déplacement |
| Modes sombre/contraste | lisibilité, statuts non couleur seule |
| Native Dynamic Type | tailles système, reflow, accès contenu complet |
**Décision :** choisir famille/licence/glyphes et rôle; vérifier les seuils normatifs applicables séparément. Ne pas imposer des tailles universelles. Une police banale peut être correcte.

Référentiel détaillé dans le package complet : `knowledge/design-excellence/craft-playbook.md`. Suivre le contrat de conception, respecter le périmètre et distinguer observation/hypothèse.

**Sources à consulter selon la tâche**
- https://developer.apple.com/design/human-interface-guidelines/typography
- https://vercel.com/design/guidelines
- https://www.w3.org/TR/WCAG22/
