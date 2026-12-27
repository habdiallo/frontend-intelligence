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

## Scénarios croisés

Choisir selon le risque de la tâche. Ces essais combinent des états de la matrice. Les [sources et limites](reference-products.md#veille-sur-les-interactions-du-27-décembre-2026) permettent de distinguer hypothèses de conception et exigences applicables.

| Situation à reproduire | Résultat à examiner |
|---|---|
| Une liste et son détail passent de deux volets à un écran. Pendant ce changement, le filtre exclut l’objet ouvert. | Suivre l’objet par son identifiant. Au retour, retrouver le filtre et un point de reprise logique, même si la ligne a disparu. Vérifier que le changement de disposition seul ne crée aucune étape parasite dans l’historique. |
| Un jeu d’onglets à activation manuelle montre A. Déplacer le focus sur B, puis réduire la largeur jusqu’au repli des commandes. | Avant activation, A et son panneau restent associés. Le focus reste repérable sur B ou sur le contrôle de repli prévu. Vérifier au clavier puis avec lecteur d’écran. Pour une activation automatique, tester la latence et la cohérence entre panneau et onglet actif. |
| Deux références ne diffèrent que par leur fin. Agrandir le texte, traduire les actions et ouvrir le clavier. | L’utilisateur peut distinguer les objets, consulter l’identifiant entier et vérifier la valeur exacte avec son unité avant confirmation. Comparer les retours à la ligne et l’empilement des actions. Réduire d’abord la place prise par l’illustration si elle gêne la correction. |
| Une validation de A est en attente. Saisir B avant la réponse, puis livrer les réponses dans l’ordre inverse. | Une erreur tardive de A ne s’attache pas à B. Une écriture réussie de A ne marque pas B comme sauvegardée. Simuler aussi un délai dépassé après envoi et vérifier l’état distant avant de répéter une opération sensible. |
| Une transition est interrompue par un retour, un second choix ou un changement de thème. | Comparer avec le mouvement réduit. Vérifier l’objet courant, les valeurs, le focus et le nombre d’actions déclenchées. La fin de l’animation ne doit jamais valider l’opération. |
| Une démonstration facultative mène à la première création réelle. | Quitter, relancer et terminer la visite avec des données identifiables comme exemples. Vérifier que les compteurs, recherches et envois réels n’incluent aucun exemple. |

### Vérifier la correction avec un utilisateur

Noter l’action attendue et le premier endroit où la personne hésite. En cas d’aide, consigner le moment et distinguer réussite assistée et autonome. Rejouer la même tâche après une modification isolée. Avec la même personne, signaler un éventuel effet d’apprentissage. Documenter les observations dans le rapport existant sans déduire une préférence générale d’un seul essai.
