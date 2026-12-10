# Fiche de décision — interaction-design

## Contrat d'une action asynchrone
État prêt → activation accessible → opération en cours (statut et prévention doublon) → succès réel/échec → récupération. Distinguer validation locale et erreur serveur; conserver saisie si permis. Tester répétition, annulation et réseau interrompu. Ne pas présenter un retour optimiste comme confirmation définitive si rollback possible.
**Pour un widget composite :** comparer comportement natif/APG, nom, focus initial et retour, clavier, sélection, annonce et gestes. Pour un dialogue : modalité réelle, sortie, contenu et action destructrice compréhensible. Pour motion : montrer changement pertinent; alternative reduced-motion.
**Preuve :** trace de parcours, assertions sur état réel et tests de récupération. Une capture ne prouve pas une interaction.

Référentiel détaillé dans le package complet : `knowledge/design-excellence/interaction-and-continuity.md`. Suivre le contrat de conception, respecter le périmètre et distinguer observation/hypothèse.

**Sources à consulter selon la tâche**
- https://www.nngroup.com/articles/ten-usability-heuristics/
- https://www.w3.org/WAI/ARIA/apg/
- https://vercel.com/design/guidelines
