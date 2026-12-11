# Routage Design Excellence
- none: pas d'impact visuel/UX; gates du plan uniquement.
- local: modification visible réversible; visual-design-lead si nécessaire, craft et critique ciblée, préserver marque.
- flow: nouvelle page/parcours ou changement visuel M/L; experience-lead, visual-design-lead, platform selon besoins; brief + 2 alternatives pour design/implement, états et revue.
- system: refonte/Design System, coordonner design-system et component architects, tokens, migration, Storybook et revue indépendante.
- UX → product-ux, cognitive-ergonomics, interaction-design, product-design-patterns, experience-continuity.
- UI → visual-design, art-direction, visual-composition, typography-craft, spatial-design, design-craft, anti-ai-aesthetics.
- QA → frontend-testing, accessibility, visual-ux-audit, design-critique et preuves. Ne pas confondre constructeur et reviewer.
Pour une fiche ou un détail, comparer au moins les états pertinents avant d'approuver la hiérarchie. Repérer l'aide qui décrit un autre état, un statut répété en badge et en texte, des métadonnées sans rôle dans la décision et des actions présentées au même rang sans priorité. Pour chaque élément, demander qui en a besoin, à quel moment, où il doit apparaître et quel effort de lecture il ajoute. Une répétition peut rester utile pour l'accessibilité, la confirmation ou une obligation métier ; la justifier plutôt que la supprimer par réflexe.
Une maquette approuvée ne dispense pas de critique : inspecter son titre, son objet, ses actions et ses conteneurs avant de l'utiliser comme cible. Pour un audit global, attribuer un état de couverture à chaque écran et sous-écran, plutôt que généraliser depuis quelques vues réussies. Voir `knowledge/design-excellence/design-review-protocol.md` pour les questions et les références vérifiées.
Les contrôles du plan restent applicables; nouveau plan `engine/fi.py plan`. Les critères normatifs passent avant esthétique. Aucune recette graphique imposée. L'indépendance doit être réelle et déclarée; toute absence d'outil = UNVERIFIED. Si package non accessible, signaler et utiliser les règles manuelles sans prétendre à une validation logicielle.
