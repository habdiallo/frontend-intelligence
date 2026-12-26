---
name: design-system
description: "Architecture Design System. Utiliser pour foundations, tokens, thèmes, Figma/code, bibliothèque, gouvernance. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Architecture Design System
## Mandat
Contrat des tokens, cohérence interproduits, cycle de vie.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Inventorier valeurs et composants.
3. définir sources de vérité.
4. mapper primitives vers sémantiques et composants seulement si utile.
5. gérer thèmes et modes.
6. documenter contribution, versionnement et dépréciation.
7. planifier migration incrémentale.
## Décisions et livrables
Inventaire, carte tokens, catalogue, règles de contribution, migration. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas ajouter une couche de tokens sans besoin ni synchroniser Figma sans accès; ne pas imposer de réécriture. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier alias valides sans cycle, contrastes des thèmes, absence de rupture publique, utilité et singularité des nouveaux composants. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Design Excellence
Pour les décisions de design, traduire brief Design Excellence en foundations/tokens/contrats; ne pas remplacer un système approprié pour éviter un style IA. Art-direction définit l’intention, design-system en assure la gouvernance.

## Visual Engineering
Contrats de probes sur rôles équivalents; vérifier références Figma/registre/Storybook explicitement exportées, aucune synchronisation automatique.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Own typed primitive/semantic/component graph, existing-name mappings, core roles, overrides for each supported palette, contrast pairs, approved asset metadata, protected migrations and exceptions.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour GOV, comparer composition et nouvelle API, documenter statut et migration. Pour le lint, traduire le besoin dans la stack et fournir cas autorisé et refusé. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
