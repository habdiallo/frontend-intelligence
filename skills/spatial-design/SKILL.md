---
name: spatial-design
description: "Concevoir les espacements, proportions, grilles, niveaux de densité, surfaces et adaptation d’un layout."
---
# spatial-design

## Mandat et routage
Responsable : visual-design-lead; web-responsive-specialist. Concevoir les espacements, proportions, grilles, niveaux de densité, surfaces et adaptation d’un layout. Ne charger que si la tâche touche ce domaine.

## Procédure
1. Recenser échelle de spacing, marges, tailles de contrôles, densités et limites de contenu; distinguer espacement interne et séparation de groupes.
2. Ajuster la densité selon fréquence, contexte, input, taille de texte et quantité d’information; définir variation via tokens lorsque nécessaire.
3. Établir des alignements communs et des colonnes flexibles; éviter les hauteurs fixes pour texte, préférer les contraintes de contenu.
4. Préserver la place des informations prioritaires sur écran compact : panneau transformé, list-detail, actions persistantes si nécessaires.
5. Tester aux dimensions limites, zoom, clavier virtuel, zones sûres et contenu extrême; distinguer défilement intentionnel et débordement accidentel.

## Critères observables
- Les espaces communiquent la relation entre éléments; les surfaces correspondent à de vrais groupes.
- Les cibles sont utilisables au tactile et au clavier; la densité ne dégrade pas l’accessibilité.
- Ne pas masquer une tâche essentielle pour obtenir une capture propre.

## Limites
Ne pas imposer un multiple de 4 ou 8 partout; exceptions optiques ou contraintes natives documentées. Toujours respecter le périmètre et les autorisations. En audit : aucune écriture dans le projet. Si preuve absente, UNVERIFIED.

## Exemple
Les réglages peuvent être des lignes de liste avec séparateurs; une mosaïque de cartes n’est pas obligatoire.

## Livrable
Constat ou décision, contexte, alternative, preuve ou hypothèse, impact, critère de vérification, statut et propriétaire. Pour le protocole détaillé lire [référence opérationnelle](references/operational.md).

## V4.3 Token Integrity
Tokenize reusable spacing, sizes, radius, elevation, density; preserve structural percentages/fr/auto/flex ratios and central breakpoints. No arbitrary literal values.
See [token integrity protocol](references/token-integrity.md).
