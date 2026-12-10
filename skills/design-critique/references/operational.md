# Fiche de décision — design-critique

## Verdict et gravité
Blocker : tâche essentielle impossible, sécurité, intégrité, accès critique. Major : forte friction ou incohérence avec conséquence réelle. Minor : détail local à faible impact. Une préférence sans conséquence démontrée n'est pas un blocker. Aucune moyenne globale pour compenser.
**Constat** F-01 : sur écran X, état Y, viewport Z; preuve E-01; utilisateur ne peut pas accomplir T; gravité selon criticité; correction minimale; re-test concret. Une fermeture nécessite preuve de résolution. Une exception mineure exige raison et approbateur.
**Revue :** lire brief avant conclusion du builder, inspecter preuves et tâches, examiner alternatives et choix justifiés, vérifier les états, rapporter limitations. Une auto-critique ne devient pas indépendante par changement de nom. Le moteur vérifie structure, pas sincérité ou qualité.

Référentiel détaillé dans le package complet : `knowledge/design-excellence/design-review-protocol.md`. Suivre le contrat de conception, respecter le périmètre et distinguer observation/hypothèse.

**Sources à consulter selon la tâche**
- https://www.nngroup.com/articles/ten-usability-heuristics/
- https://www.w3.org/WAI/test-evaluate/
