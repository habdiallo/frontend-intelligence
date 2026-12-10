# Méthode — Performance frontend
## Questions de cadrage
- Quel utilisateur, contexte, plateforme et contrat sont concernés ?
- Quels fichiers, comportements ou mesures attestent le problème ?
- Quelles conventions existantes faut-il conserver ?
- Quel risque demeure si aucune modification n’est faite ?
## Contrôles opérationnels
- [ ] Web: repères LCP ≤2,5 s, INP ≤200 ms, CLS ≤0,1 au 75e percentile terrain
- [ ] vérifier régressions et contextes
- [ ] natif budgets selon appareils
## Cas limites
Examiner selon pertinence données absentes, lentes, invalides, très longues, droits insuffisants, locales, thèmes, tailles et modes d’entrée. Ne pas imposer un cas sans rapport. Pour performance frontend, appliquer en priorité : Web: repères LCP ≤2,5 s, INP ≤200 ms, CLS ≤0,1 au 75e percentile terrain; vérifier régressions et contextes; natif budgets selon appareils.
## Contrat de restitution
- Mandat et périmètre effectivement inspectés.
- Faits observés avec chemins, lignes, captures, commandes ou mesures; séparer hypothèses.
- Décision, option écartée, justification, coût/risque et dépendances.
- Critères testables et statut de chacun, preuve, limite, prochaine action.
- Questions ouvertes et risque résiduel. Aucune certification ni test inventé.
## Sources à vérifier selon version
- https://web.dev/articles/vitals
