---
name: component-architecture
description: "Architecture des composants. Utiliser pour primitives, composition, API, slots, états, Atomic Design, réutilisation. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Architecture des composants
## Mandat
API et frontières des composants; pas l’état applicatif global.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Rechercher équivalents.
3. choisir réutiliser/composer/étendre/créer.
4. séparer API publique et détails.
5. classifier par usage ou complexité selon projet.
6. modéliser états et variantes impossibles.
7. documenter controlled/uncontrolled si pertinent.
## Décisions et livrables
Spécification d’API, anatomie, dépendances, exemples, plan de compatibilité. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas sur-abstraire ni exposer toutes les options internes; ne pas imposer React ou Atomic Design. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier sémantique, contrats typés, composition, états, compatibilité et usage indépendant. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Design Excellence
Les patterns Design Excellence sont des solutions UX, pas automatiquement des composants partagés. Réutiliser et composer avant abstraction.

## Token Integrity
Enforce semantic/component aliases in source, no raw styling or fallback/primitive bypass; use named variants rather than inline values; update Storybook for all supported palettes and applicable states.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour ACT, OBJ et SEL, établir intention, valeur vide, identité stable, cardinalité, états et effet métier. Distinguer sélection simple, multiple, saisie libre, filtrage distant et suggestion. Tester annulation et retour de focus. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
