# Interaction design, ergonomie cognitive et continuité
## Contrat de parcours
Décrire acteur, objectif, préconditions, point d'entrée, décisions, étapes, résultat, sortie, annulation et reprise. Pour chaque décision : informations à comparer, vocabulaire connu, alternatives, erreurs possibles. Déduire les besoins d'aide et de feedback; signaler les hypothèses non validées.
## Matrice d'états (sélectionner ceux applicables)
| État | Interaction attendue | Vérification |
|---|---|---|
| Initial/prêt | action accessible et nommée | navigation clavier/tactile |
| Chargement | statut annoncé, structure stable, annulation si possible | réseau lent, activation répétée |
| Vide initial | expliquer le manque et proposer un premier pas | compte neuf |
| Aucun résultat | préserver recherche et filtres, réinitialisation | requête sans résultat |
| Succès | confirmer le résultat réel, destination claire | assertion sur données/état |
| Erreur validation | indiquer le champ et correction; conserver valeurs | invalides et longs |
| Erreur réseau | reprise ou retry sans doublon | timeouts et reconnexion |
| Permissions | expliquer l'absence de capacité et option autorisée | rôle réduit et API |
| Conflit | éviter écrasement silencieux, résoudre ou recharger | modification concurrente |
| Session expirée | reprise sûre après authentification | données sensibles non persistées |
| Offline | lecture/écriture selon capacités réelles; synchronisation explicite | offline puis retour réseau |
| Annulation/undo | retour compréhensible; ne pas promettre réversibilité inexistante | annuler et répéter |
## Charge cognitive et affordance
- Évaluer tâches de novices et d'experts avec le même objectif; limiter rappel mémoire et changements de contexte. Les règles comme Hick et Fitts sont des modèles conditionnels, pas des seuils universels pour le nombre d'options ou taille de cible.
- Conserver filtres, sélection et saisie selon contexte et confidentialité. Rendre l'état du système visible sans notifications répétitives; éviter les confirmations inutiles pour actions réversibles simples.
- Prévenir erreurs graves; proposer des actions utiles dans les messages d'erreur. Ne pas désactiver une action sans expliquer la condition si l'utilisateur doit agir.
- Utiliser les primitives natives, respecter comportements clavier (Tab, navigation interne, Escape, activation) selon pattern APG, retour focus, labels et noms accessibles. Un geste a une alternative accessible quand requis.
## Continuité
| Transition | Vérifier |
|---|---|
| Page liste → détail → retour | filtre, sélection, scroll, focus et historique |
| Compact → large | même objet, même état, pane adapté |
| Rechargement/deep link | contexte valide, états et erreurs de chargement |
| Rotation/multitâche mobile | safe areas, état et interaction retour |
| App background/reprise | actualisation et état selon sécurité |
| Session/permissions changent | pas de fuite ni action inappropriée |
| Traduction/RTL | langage, formats, ordre visuel et logique |
## Validation utilisateur
Préparer tâches neutres sans indiquer le chemin; mesurer réussite, erreurs, abandon, temps si pertinent, et recueillir compréhension. Avec des personnes représentatives et consentement approprié. Un test réalisé par l'agent n'est ni une mesure utilisateur ni une preuve de préférence. Si la recherche n'est pas disponible, qualifier les résultats comme heuristiques et documenter les hypothèses.
