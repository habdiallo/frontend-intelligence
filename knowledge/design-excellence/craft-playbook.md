# Design craft — du brief aux pixels
## Méthode de composition
1. Écrire le besoin principal dans la langue du produit. Lister les informations et actions qui aident à l'accomplir. Séparer contenu indispensable, utile et secondaire; ne pas reléguer une action essentielle sous prétexte de réduire le bruit.
2. Composer avec des zones et axes avant les composants. Tester des alternatives sans modifier contenu, permissions ni fonctionnalités. Un écran de travail peut avoir une liste centrale et un inspector; un écran éditorial peut donner priorité au texte et à l'image; une carte est utile pour un objet autonome, pas pour tout groupe.
3. Grouper par proximité et similitude. Réserver bordures, fonds et ombres aux relations, limites d'interaction et superpositions qu'ils clarifient. Vérifier équilibre et échelle visuelle; réduire la saillance des éléments secondaires plutôt que supprimer leurs informations.
4. Hiérarchiser l'action dans son contexte, pas nécessairement par un seul bouton coloré global. Des choix symétriques peuvent avoir la même importance. Confirmer le caractère destructif par le texte et le comportement, pas seulement la couleur.
## Typographie
- Définir des rôles sémantiques (titre, sous-titre, corps, aide, libellé, données, code), une hauteur de ligne adaptée et des tailles adaptées à l'usage; éviter une échelle décorative surdimensionnée dans un écran dense.
- Comparer textes de longueurs réalistes, langues avec expansion, RTL et chiffres localisés. Réserver la police monospace aux données ou à une intention justifiée. Prévoir fallback, glyphes, licence et chargement; éviter que les polices introduisent des déplacements.
- Contrôler alignements de lignes de base, contraste, retours de ligne, mots longs, ellipses et accès à la chaîne complète. Les libellés accessibles ne dispensent pas d'une information visuelle utile.
- Ne pas imposer Inter, une serif, 16 px partout, une longueur de ligne unique ou un nombre arbitraire de tailles; appliquer les exigences web ou natives et les préférences utilisateur. Vérifier zoom/reflow et Dynamic Type.
## Spatial design
- Distinguer marges de page, gouttières, gap interne/externe et hit-area. Établir des tokens cohérents; une correction optique n'est pas automatiquement une dette.
- Densité selon tâche répétitive, lecture longue, toucher, vision, taille d'écran et volume. Une densité compacte doit conserver cibles, focus et compréhension; une densité confortable n'autorise pas le gaspillage d'espace.
- Utiliser largeur utile, max-width, flux naturel, contraintes de contenu et container queries si supportées. Tester les dimensions intermédiaires et limites, pas uniquement un téléphone et un desktop.
- Protéger les zones sûres, clavier virtuel, scroll, sticky éléments, textes longs; prévoir expansion, déplacement ou changement de composition sans perte d'état.
## Détails
| Point | Comment observer | Correction typique |
|---|---|---|
| Alignement optique | comparer glyphes de taille égale et baseline | décalage local documenté, sans déplacer hit-area |
| Icônes | sens, poids, tailles, alignement, label | bibliothèque existante, texte si ambigu |
| Bordures/ombres | inspecter niveaux réels | utiliser un rôle de surface ou séparateur |
| États | focus, hover, pressé, disabled, busy, sélection | distinguer états par plusieurs signifiants |
| Images | recadrage avec contenu varié, ratio, alt | asset approprié et layout stable |
| Nombres | signes, devises, valeurs nulles et longues | chiffres tabulaires/alignement, format local |
| Motion | vidéo ou trace répétée et reduced-motion | transition liée à action ou résultat |
| Copy | titres, instructions, messages, actions | langage métier; pas de « Welcome back » par défaut |
## Séquence de revue
Comparer avant/après, zoom normal puis détails; inspecter une page dense, une page simple, un état vide et une erreur. Faire la même tâche au clavier et au tactile si concernés. Contrôler une modification sur plusieurs régions partageant les tokens/composants. Ne jamais présenter la revue visuelle comme un test utilisateur. Une préférence esthétique reste négociable, une perte de tâche ne l'est pas.
