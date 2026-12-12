---
name: motion-design
description: "Motion et interaction. Utiliser pour transitions, feedback animé, gestes, reduced motion. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Motion et interaction
## Mandat
Intention et règles de mouvement; pas décoration automatique.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Identifier fonction du mouvement.
3. définir durée et easing via système.
4. gérer interruptions et états.
5. privilégier transformations peu coûteuses.
6. fournir équivalent réduit.
7. tester transitions et focus.
## Décisions et livrables
Spécification motion, états et fallback. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas animer sans objectif, bloquer action, ou exiger gestes complexes. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier reduced motion, absence de clignotement dangereux, interruption, performance et alternatives. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Token Integrity
Use centralized durations/easings and respect reduced motion; no raw animation timing in reusable components.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour VIS-14 à VIS-16, inverser une transition et basculer la réduction du mouvement en session. Observer la confirmation sans animation. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
