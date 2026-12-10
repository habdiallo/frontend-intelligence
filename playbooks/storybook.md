# Playbook Storybook
1. Détecter renderer, version, config, scripts, catalogue, tokens et composants publics.
2. Cartographier foundations, primitives, composants par fonction, patterns et templates; ne pas déplacer tout le catalogue pour imposer Atomic Design.
3. Pour chaque composant partagé: objectif, anatomie/slots, props, défaut, variants, tailles, states pertinents, composition, edge cases, thèmes, accessibilité et usages déconseillés.
4. Fixtures locales et déterministes, providers nécessaires, réseau simulé, horloge contrôlée si utile. Utiliser API de la version installée; pas d'addon arbitraire.
5. Tester interactions clavier et pointeur, focus, feedback, erreur et récupération; documenter tests manuels manquants.
6. Build Storybook, tests et captures sur les stories à risque; conserver preuve. Ne pas multiplier les stories par toutes les permutations.
Exemple Select: default, disabled, required/error, long labels, empty options, keyboard selection, async loading si réellement supporté, RTL si applicable. Tester ouverture, flèches, Escape, sélection, focus et annonce selon pattern choisi.
