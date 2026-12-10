---
name: design-critique
description: "Conduire une critique UI/UX structurée et contradictoire à partir d’un brief, des preuves et des alternatives; statuer sur les risques."
---
# design-critique

## Mandat et routage
Responsable : independent-ui-reviewer. Conduire une critique UI/UX structurée et contradictoire à partir d’un brief, des preuves et des alternatives; statuer sur les risques. Ne charger que si la tâche touche ce domaine.

## Procédure
1. Lire le brief et les critères avant les conclusions du constructeur; vérifier provenance, état du projet et périmètre.
2. Inspecter l’interface et tenter les tâches représentatives sans suivre uniquement le happy path; relever les constats par localisation, état et plateforme.
3. Examiner les alternatives et contester les choix génériques; distinguer défaut confirmé, préférence, hypothèse et non vérifié.
4. Pour chaque problème, enregistrer gravité, impact utilisateur, preuve, correction, critère de re-test; ne pas modifier soi-même si mandat de reviewer.
5. Revoir la correction et les régressions; refuser les blockers, ne pas compenser avec une note moyenne; déclarer si revue non indépendante.

## Critères observables
- Le jugement est relié au besoin et à une preuve, pas à une formule vague (« moderne »).
- Les preuves de concept ne deviennent pas preuves de fonctionnement.
- Les problèmes critiques et majeurs restent ouverts jusqu’à vérification; exceptions mineures explicites et approuvées.

## Limites
Une revue par le même modèle/contexte est une auto-critique; un nom de reviewer différent ne prouve pas l’indépendance. Toujours respecter le périmètre et les autorisations. En audit : aucune écriture dans le projet. Si preuve absente, UNVERIFIED.

## Exemple
Un tableau dont le bouton Relancer est inaccessible au clavier reste bloquant même si les couleurs et proportions sont excellentes.

## Livrable
Constat ou décision, contexte, alternative, preuve ou hypothèse, impact, critère de vérification, statut et propriétaire. Pour le protocole détaillé lire [référence opérationnelle](references/operational.md).

## Visual Engineering
Comparer les preuves sans connaître les conclusions du constructeur lorsque possible; chaque écart intentionnel doit être expliqué, aucun seuil pixel ne remplace la critique.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Challenge contract coverage, primitive/fallback bypass, theme parity, approved exceptions and runtime proofs; no structural pass mistaken for quality; independent approval only if real.
See [token integrity protocol](references/token-integrity.md).
