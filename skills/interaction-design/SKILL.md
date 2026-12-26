---
name: interaction-design
description: "Spécifier et vérifier les comportements, transitions, affordances, retours, erreurs, focus et micro-interactions."
---
# interaction-design

## Mandat et routage
Responsable : experience-lead; component-architect. Spécifier et vérifier les comportements, transitions, affordances, retours, erreurs, focus et micro-interactions. Ne charger que si la tâche touche ce domaine.

## Procédure
1. Décrire intention, déclencheur, état initial, transition, retour perceptible, état final et retour arrière.
2. Cartographier les états selon contexte : initial, vide, chargement, erreur, succès, permissions, annulation, offline et conflit.
3. Définir clavier/tactile/pointeur, focus, fermeture, clic extérieur si approprié, sélection et annonces; utiliser conventions HTML/OS.
4. Prévenir double soumission et perte de saisie; distinguer validation, erreur serveur, succès optimiste et rollback.
5. Tester la séquence réelle avec lenteur, erreurs et répétition; choisir animation fonctionnelle et alternative reduced-motion.

## Critères observables
- L’utilisateur sait ce qui a changé, ce qui est en cours et ce qu’il peut faire.
- Les actions destructrices suivent risque, confirmation ou undo; aucune action factice.
- Un état désactivé a une raison compréhensible, sans piège clavier.

## Limites
Ne pas prétendre qu’un prototype valide comportement serveur, ni introduire un ARIA custom si HTML natif suffit. Toujours respecter le périmètre et les autorisations. En audit : aucune écriture dans le projet. Si preuve absente, UNVERIFIED.

## Exemple
Dans un formulaire, conserver les valeurs après erreur réseau, montrer une action Réessayer, empêcher les doublons en cours de soumission.

## Livrable
Constat ou décision, contexte, alternative, preuve ou hypothèse, impact, critère de vérification, statut et propriétaire. Pour le protocole détaillé lire [référence opérationnelle](references/operational.md).

## Visual Engineering
Définir actions et résultats attendus, états intermédiaires et récupération; locators accessibles, pas de test fondé uniquement sur clic.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Document semantic roles for hover, focus, pressed, disabled, loading, error and selection. Check each state in every supported palette.
See [token integrity protocol](references/token-integrity.md).
