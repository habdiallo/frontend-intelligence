# Méthode — Tests frontend
## Questions de cadrage
- Quel utilisateur, contexte, plateforme et contrat sont concernés ?
- Quels fichiers, comportements ou mesures attestent le problème ?
- Quelles conventions existantes faut-il conserver ?
- Quel risque demeure si aucune modification n’est faite ?
## Contrôles opérationnels
- [ ] Vérifier isolement, locators sémantiques, données non production, absence de waits arbitraires, CI et tests des régressions
## Cas limites
Examiner selon pertinence données absentes, lentes, invalides, très longues, droits insuffisants, locales, thèmes, tailles et modes d’entrée. Ne pas imposer un cas sans rapport. Pour tests frontend, appliquer en priorité : Vérifier isolement, locators sémantiques, données non production, absence de waits arbitraires, CI et tests des régressions.
## Contrat de restitution
- Mandat et périmètre effectivement inspectés.
- Faits observés avec chemins, lignes, captures, commandes ou mesures; séparer hypothèses.
- Décision, option écartée, justification, coût/risque et dépendances.
- Critères testables et statut de chacun, preuve, limite, prochaine action.
- Questions ouvertes et risque résiduel. Aucune certification ni test inventé.
## Sources à vérifier selon version
- https://playwright.dev/docs/best-practices
- https://storybook.js.org/docs/writing-tests/
