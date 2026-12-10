# Definition of Excellence (en plus de la Definition of Done V4)
La grille mesure des responsabilités distinctes. Pas de score global qui compense un défaut bloquant. Les critères applicables sont déterminés par le plan V4.1. En mode concept, les résultats ne concernent que la proposition; en mode rendu, inspecter l'IHM réelle. Le verdict du moteur est structurel.
- **Utilité** : tâche réelle, contenu pertinent, données réalistes, objectif et réussite définis; hypothèses explicites.
- **Hiérarchie** : priorités visibles, actions claires, ordre sémantique et parcours cohérents.
- **Composition** : groupements signifiants, équilibre, rythme, espacements, proportions, densité.
- **Identité** : palette/typographie/surfaces justifiées, marque conservée ou évolution autorisée; aucun cliché non motivé.
- **Typographie et contenu** : rôles lisibles, chiffres et localisation, labels et messages précis, zoom/texte long.
- **Craft** : alignement optique, iconographie, traits, états visuels, clipping, transition et feedback.
- **Interaction** : états et erreurs, clavier/tactile, prévention/récupération, aucune action factice.
- **Continuité** : navigation, retour, état, interruption, cohérence entre surfaces.
- **Adaptation** : espace, input, fenêtres, thèmes, zoom, plateforme native; ne pas cacher la fonctionnalité.
- **Ergonomie cognitive** : charge mentale, reconnaissance, vocabulaire, divulgation progressive et efficacité.
- **Accessibilité** : exigences applicables et preuves distinctes; automatisation + vérifications manuelles; aucune conformité universelle déduite.
- **Système** : tokens, contrat composant, registre, Storybook, migrations et tests si concernés.
## Gravité et acceptation
Blocker : impossibilité d'accomplir tâche essentielle, perte de données, accès critique, sécurité/confidentialité, régression grave. Major : friction ou incohérence importante affectant l'usage, l'accessibilité ou un parcours fréquent. Minor : défaut local de finition/consistance dont l'impact est limité. Évaluer impact et contexte, pas la seule préférence.
Blocker/major ouverts → FAIL. Minor ouvert → UNVERIFIED; exception mineure seulement si impact, raison et approbateur explicités. Déclarer les critères non testés UNVERIFIED. Le reviewer ne se contente pas d'un adjectif esthétique. Utiliser les contrôles V4 sécurité, tests, responsive, Storybook, performance et architecture en parallèle. Aucune livraison sur la seule foi d'un STRUCTURAL_PASS.

## Six niveaux de maturité (diagnostic qualitatif, non score automatique)
1. Functional — la tâche et ses états fonctionnent réellement.
2. Usable — le parcours est compréhensible et efficient pour le public cible.
3. Accessible — les exigences applicables et le contexte d'assistance sont vérifiés.
4. Coherent — les décisions, termes, composants et comportements restent cohérents.
5. Refined — les détails, alignements optiques, proportions et transitions sont maîtrisés.
6. Distinctive — l'identité est reconnaissable et pertinente, sans nuire à la familiarité utile.
Ces dimensions se renforcent; un niveau esthétique élevé ne compense pas une tâche bloquée. La distinction n'est pas obligatoire pour une modification locale ou un service où la sobriété et les conventions priment.
