# Contrat de décision
Une décision a un propriétaire unique, un scope, un contexte de version, un objectif utilisateur, des contraintes et des alternatives (inclure statu quo si pertinent). Séparer faits, hypothèses et préférences. Consigner preuve, impact, réversibilité, coût, dépendances, critères de validation et rollback. En cas de conflit, sécurité et accessibilité applicable ne sont pas compensables; escalader les compromis irréversibles au responsable humain. Le reviewer ne peut pas approuver son propre travail.

## Décisions par contexte

Appliquer le [contrat des pratiques UI](ui-practices.md). Identifier les tags `forms`, `selection`, `feedback`, `navigation`, `motion`, `drag` et `ai-ui` selon les tâches affectées. Pour le gate `ui-practices`, chaque décision de `plan.practices` reçoit un statut et les références requises dans le rapport unique. Distinguer les identifiants externes par `FI/` dans les restitutions lorsque le projet possède ses propres règles.
