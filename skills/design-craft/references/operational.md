# Fiche de décision — design-craft

## Passage de finition
1. Inspecter écran entier, priorité, proportions; ensuite zoom sur lignes de base, glyphes, traits, labels et frontières.
2. Comparer répétitions : tailles, padding, état sélection, espaces intergroupes, iconographie; repérer différences intentionnelles.
3. Vérifier contenu extrême et data; focus, hover, pressed, busy, erreurs; thèmes, texte agrandi et reduced motion si concernés.
4. Comparer avant/après à contexte stable et examiner régressions. Un pixel diff est un indice, pas une mesure de qualité. Ne pas remplacer une baseline sans validation.
**Constat exemple :** troncature du nom client à 390 CSS px sans accès complet; impact identification; correction wrapping ou détail accessible; vérifier liste dense/longue et retour focus. Documenter correction optique si nécessaire sans changer la cible tactile.

Référentiel détaillé dans le package complet : `knowledge/design-excellence/craft-playbook.md`. Suivre le contrat de conception, respecter le périmètre et distinguer observation/hypothèse.

**Sources à consulter selon la tâche**
- https://vercel.com/design/guidelines
- https://www.nngroup.com/articles/principles-visual-design/
