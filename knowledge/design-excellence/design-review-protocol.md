# Protocole de conception et critique indépendante
## Avant le code
Pour flow/system nouveau ou refonte : brief (audience, métier, tâche, preuve/hypothèse, contraintes, non-objectifs), deux alternatives structurelles à contenu égal (ex. tableau vs liste détaillée), rationale et compromis. Respecter l'existant comme alternative si pertinent. Ne pas générer deux variantes complètes si une esquisse suffit. Définir critères et matrice des états avant implémentation.
## Observer
Conserver baseline et plan hors projet. Obtenir captures et traces autorisées de l'interface actuelle et cible, sans données personnelles; noter route/état, viewport, thème, navigateur/appareil, OS, langue, contexte de test. Utiliser les outils du projet; séparer rendu web émulé et appareil natif. Pour les décisions majeures, examiner une tâche principale aux dimensions compactes et larges, et toutes plateformes cibles; la matrice minimale du moteur n'est pas la matrice complète de risque.
## Contester
Le reviewer lit brief et critères avant le résumé du builder, inspecte preuve et rendu, tente tâche principale et cas limites, vérifie les signaux anti-génériques. Pour chaque finding : localisation, constat, impact, preuve, gravité, correction proposée, re-test. Distinguer jugement visuel, mesure et recherche utilisateur. Un défaut majeur n'est pas compensé par un rendu séduisant. Toute exception mineure doit être approuvée et documentée.
Sur une fiche, relier chaque aide, badge, métadonnée et action à la tâche et à l'état affiché. Comparer les états où l'objet est vide, disponible, indisponible ou en erreur selon le produit : une aide valable dans un état peut contredire un autre. Vérifier si une information répète un statut déjà lisible, si son emplacement aide la décision et si son coût de lecture détourne de l'action principale. Distinguer répétition utile (accessibilité, confirmation, exigence métier) et doublon sans apport ; conserver l'information nécessaire en la regroupant ou en ajustant sa saillance si besoin.
Références vérifiées le 11 décembre 2026 : [GOV.UK Summary list](https://design-system.service.gov.uk/components/summary-list/) propose de regrouper les faits clé et leurs valeurs ; [GOV.UK Back link](https://design-system.service.gov.uk/components/back-link/) place la navigation de retour tôt dans le parcours avec un libellé explicite pour les trajets complexes ; [Apple HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout) ordonne et groupe selon l'importance. Ces exemples étayent la question de hiérarchie, pas l'obligation de copier leurs composants ou d'effacer une donnée nécessaire.
## Corriger
Le builder corrige la cause avec le minimum de modifications, réutilise tokens/composants, préserve la fonction. Réexécuter tests pertinents et actualiser les preuves; limiter à deux cycles par défaut. Stop si pas de progrès, scope dépassé, absence d'outil, arbitrage humain nécessaire ou risque de régression.
## Évaluer les agents
Comparer avec/sans Design Excellence sur tâches identiques, même modèle/outils/budget, projets remis à zéro, ordre de variantes masqué et plusieurs essais. Évaluer réussite, accessibilité, régressions, pertinence de structure et finition indépendamment, temps, tokens et changements hors scope. Les tests de moteur n'évaluent pas l'intelligence; les captures ne prouvent pas comportement. Ne pas entraîner ou modifier automatiquement les skills sur retours non approuvés.

## Douze questions du reviewer (choisir celles applicables)
1. Pourquoi cette structure, pour cette tâche et cette audience ?
2. Pourquoi cette information ici, et quel est son rang ? Est-elle vraie et utile dans l'état courant, ou répète-t-elle un signal déjà clair ?
3. Quel objet ou groupe justifie ce conteneur ?
4. Pourquoi cette action est-elle prioritaire ?
5. Que communique la couleur, le contraste ou le niveau de surface ?
6. Pourquoi cette taille, ce rythme, cette densité et cet alignement ?
7. Quel niveau de complexité peut être retiré sans perte d'usage ?
8. Quel bénéfice utilisateur est attendu, et comment l'éprouver ?
9. Comment l'interface s'inscrit-elle dans le parcours et le système ?
10. Les détails viennent-ils d'une intention, d'une convention justifiée ou d'une recette automatique ?
11. Que se passe-t-il avec des données longues, vides, denses, imparfaites, et en cas d'erreur ?
12. La solution préserve-t-elle accès et conventions sur web, iOS et Android concernés ?
Un choix peut être conservé pour des raisons de familiarité, de coût, de cohérence ou de stabilité; ne pas exiger une justification écrite de chaque pixel lors d'une correction simple.
