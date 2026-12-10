---
name: design-craft
description: "Effectuer la revue de finition d’une IHM rendue : précision visuelle, alignements optiques, icônes, microcopy et transitions."
---
# design-craft

## Mandat et routage
Responsable : visual-design-lead; independent-ui-reviewer. Effectuer la revue de finition d’une IHM rendue : précision visuelle, alignements optiques, icônes, microcopy et transitions. Ne charger que si la tâche touche ce domaine.

## Procédure
1. Inspecter captures à échelle normale et agrandie si utile, côte à côte avec baseline; vérifier l’écran entier puis les régions et composants.
2. Relever alignements de lignes de base, centrage optique, épaisseurs de traits, iconographie, marges, tailles de cible, états de focus, typographie et arrondis.
3. Tester vrais contenus de longueurs différentes, chiffres, avatars absents, images variables et thèmes; traiter clipping et layout shift.
4. Examiner transitions et feedback par enregistrement ou interactions, pas par capture seule.
5. Corriger la cause via token, primitive ou composition si partagée; documenter exceptions locales; re-observer les changements et vérifier les autres états.

## Critères observables
- Les détails répétés sont cohérents, sauf exception justifiée.
- Les différences visuelles ne sont pas toutes des régressions; la référence doit être approuvée.
- Aucune correction purement optique ne dégrade sémantique, focus ou hit-area.

## Limites
Ne pas confondre pixel-perfect et qualité utilisateur. Ne jamais inventer un screenshot ou des mesures. Toujours respecter le périmètre et les autorisations. En audit : aucune écriture dans le projet. Si preuve absente, UNVERIFIED.

## Exemple
Une icône de lecture peut nécessiter un décalage optique minime; conserver la zone de clic centrée et cohérente.

## Livrable
Constat ou décision, contexte, alternative, preuve ou hypothèse, impact, critère de vérification, statut et propriétaire. Pour le protocole détaillé lire [référence opérationnelle](references/operational.md).

## Visual Engineering
Vérifier alignements, lisibilité, troncature, densité, surfaces et affordance dans les images originales et différents états; pixels similaires ne prouvent pas la qualité.
Voir [protocole local](references/visual-engineering.md).
