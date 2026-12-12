---
name: visual-ux-audit
description: "Audit indépendant UI/UX. Utiliser pour revue finale, heuristiques, cohérence, preuves visuelles, régressions. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Audit indépendant UI/UX
## Mandat
Évaluation indépendante et décision recommandée; pas auto-approbation.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Lire brief et critères avant solution.
3. examiner diff et rendus.
4. reproduire parcours et exceptions.
5. comparer aux contraintes.
6. classer impact et confiance.
7. proposer corrections minimales.
8. vérifier correction sur preuve nouvelle.
## Décisions et livrables
Rapport avec constats, preuve, sévérité, action, verdict. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas modifier pendant audit sauf demande explicite; ne pas confondre préférence et défaut; ne pas se dire indépendant si même contexte/agent. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier critères, traces, captures, non-régression, couverture et blockers; verdict PASS/FAIL/UNVERIFIED. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Design Excellence
Utiliser design-critique et anti-ai-aesthetics selon plan courant. Revue indépendante si possible, localiser/étayer findings; ne pas assimiler STRUCTURAL_PASS à qualité.

## Visual Engineering
Préparer review packet et rapport courant; contrôler contexte, preuves et anomalies; ne pas inventer d’analyse multimodale réalisée.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Challenge contract coverage, primitive/fallback bypass, theme parity, approved exceptions and runtime proofs; no structural pass mistaken for quality; independent approval only if real.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Vérifier indépendamment les justifications et les chemins de preuve. Rejouer les décisions sensibles et attribuer les défauts à un effet sur la tâche plutôt qu’à une préférence. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
