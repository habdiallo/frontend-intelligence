# Bibliothèque de patterns orientée décisions
Les références produits ou Design Systems inspirent des structures, pas des copies d'écran. Pour une nouvelle composition importante comparer les alternatives avec les mêmes contenus et fonctionnalités. Chaque pattern a besoin d'un contrat d'états, d'interactions, d'accessibilité et d'adaptation.
| Problème | Pattern candidat | Contre-indication / alternative | Adaptation et preuve |
|---|---|---|---|
| Parcourir de nombreux objets et comparer | tableau, liste dense | carte si exploration visuelle, grille si objets autonomes | tri, filtres, colonnes, sélection, accès clavier; horizontal interne si nécessaire |
| Trouver puis inspecter un objet | list-detail | page distincte si détail indépendant ou complexe | liste/détail en compact; préserver sélection/retour |
| Prendre une décision d'exploitation | dashboard orienté exceptions | écran de travail direct si KPI ne guident aucune action | indicateurs reliés à décisions et périodes, données réalistes |
| Paramètres nombreux | sections, liste et sous-pages | cartes uniquement pour domaines autonomes | recherche, repérage, back, sauvegarde |
| Rechercher des produits | grille/liste et facettes | recherche seule si petit catalogue | garder filtres accessibles, zéro résultat et critères actifs |
| Saisir un dossier complexe | sections, wizard si étapes liées | page unique si comparaison et relecture essentielles | validation, résumé, reprise, retour sans perte |
| Action en lot | sélection + toolbar contextuelle | menu individuel pour usage rare | nombre sélectionné, impact, permissions, succès partiel |
| Manipuler un objet visuel | canevas + inspector | formulaire si manipulation directe n'apporte rien | clavier, zoom, focus, panes adaptatifs, undo |
| Confirmer action irréversible | dialogue centré sur conséquence | undo si réellement réversible | focus, annulation, description et statut |
| Choisir un élément | select natif, combobox si recherche | champ libre si pas de liste finie | APG si custom, clavier, valeur inexistante |
| Parcours transactionnel | étapes, récapitulatif et validation | paiement express si besoins simples | erreurs, session, coûts transparents, preuve de succès |
| Navigation produit | shell + sections, tabs, barre native | menu unique si peu de sections | état actif, retour, liens directs, tailles de fenêtre |
| Contenu éditorial | grille souple, texte/image | cartes si comparaison d'articles nécessaire | lecture, titres, contrastes, images, bande passante |
| Assistance IA | composer et flux, citations, contrôles | formulaire déterministe si réponse structurée suffit | streaming, annulation, erreurs, provenance, approbation des actions |
| Notifications | inline, toast ou inbox selon durée | ne pas utiliser toast pour erreur bloquante | annonce assistive, délai lisible, retrouver l'information |
| Accès refusé | explication et issue légitime | masquer actions non pertinentes si pas d'impasse | API autorise correctement; pas d'accès indu |
| Collaborer | commentaires contextuels et historique | champ libre pour collaboration simple | auteurs, conflits, permissions et changements |
| Planifier sur calendrier | vues chronologique/liste | liste si dates ne sont que métadonnées | tactile, clavier, fuseaux et chevauchements |
| Données analytiques | chart choisi selon question | tableau/texte si précision prioritaire | échelles, unités, incertitude et équivalent accessible |
| Navigation mobile | barre native ou rail selon espace | sidebar répliquée sans adaptation | gestes, back OS, safe areas, texte agrandi |
## Recommandation transversale
Une composition peut rester propre à une feature. Ne créer un composant générique qu'en présence d'un contrat stable, d'usages réels ou d'une nécessité systémique. Le registre de composants V3 et Storybook décrivent le code réutilisable; les tests E2E couvrent les parcours réels.
