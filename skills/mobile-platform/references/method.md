# Méthode — Mobile natif et multiplateforme
## Questions de cadrage
- Quel utilisateur, contexte, plateforme et contrat sont concernés ?
- Quels fichiers, comportements ou mesures attestent le problème ?
- Quelles conventions existantes faut-il conserver ?
- Quel risque demeure si aucune modification n’est faite ?
## Contrôles opérationnels
- [ ] Vérifier Dynamic Type/font scaling, VoiceOver/TalkBack, back, rotation, permissions refusées, réseau intermittent, reprise et cibles tactiles selon plateforme
## Cas limites
Examiner selon pertinence données absentes, lentes, invalides, très longues, droits insuffisants, locales, thèmes, tailles et modes d’entrée. Ne pas imposer un cas sans rapport. Pour mobile natif et multiplateforme, appliquer en priorité : Vérifier Dynamic Type/font scaling, VoiceOver/TalkBack, back, rotation, permissions refusées, réseau intermittent, reprise et cibles tactiles selon plateforme.
## Contrat de restitution
- Mandat et périmètre effectivement inspectés.
- Faits observés avec chemins, lignes, captures, commandes ou mesures; séparer hypothèses.
- Décision, option écartée, justification, coût/risque et dépendances.
- Critères testables et statut de chacun, preuve, limite, prochaine action.
- Questions ouvertes et risque résiduel. Aucune certification ni test inventé.
## Sources à vérifier selon version
- https://developer.apple.com/design/human-interface-guidelines/
- https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts
