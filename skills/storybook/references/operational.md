# Protocole opérationnel — Contrat de documentation

## Exécution
Inventorier stories par composant et état; distinguer docs/controls/play; isoler réseau, horloge et fixtures; vérifier renderer et version.

## Critères observables
Build et interactions réellement exécutés si possibles; variantes pertinentes et limites couvertes.

## Frontière
Ne pas confondre couverture Storybook et couverture E2E.

## Sortie
Fournir au coordinateur: constat, preuve, option, contre-option, risque, contrôle, statut et propriétaire. Ne pas modifier hors mandat.

## Tester une transition

Choisir un [scénario croisé](../../../knowledge/design-excellence/interaction-and-continuity.md#scénarios-croisés). Garder identiques le contenu et l’état initial, puis faire varier un facteur, par exemple l’ordre des réponses. Piloter leur arrivée explicitement dans le test. Avec un renderer compatible, utiliser `play` pour saisir deux valeurs, terminer la seconde validation avant la première et vérifier le champ, le message associé et le nombre d’appels. Un délai fixe rend ce test dépendant de la machine.

Comparer les rôles de tokens réellement résolus pour le focus, la sélection et leur combinaison dans chaque thème applicable. Pour le mouvement, comparer les états finaux avec et sans transition puis contrôler les courbes et durées via les tokens existants. Si un défaut témoin est utile, le réserver aux fixtures négatives de test.

Joindre le résultat des assertions à l’identifiant de story et à la version testée. Rejouer dans l’application les étapes dépendantes de la navigation, du clavier système ou du serveur et consigner séparément les résultats non vérifiés.
