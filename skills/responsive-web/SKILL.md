---
name: responsive-web
description: "Responsive web et PWA. Utiliser pour layout fluide, CSS grid/flex, container queries, écrans, zoom, tactile, PWA. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Responsive web et PWA
## Mandat
Adaptation web selon espace et capacités; pas navigation native.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Identifier contraintes de contenu et appareils.
3. définir transformations par espace disponible.
4. préférer CSS et progressive enhancement.
5. tester largeur étroite/large, zoom, orientation, tactile et clavier.
6. vérifier viewport dynamique, safe areas, clavier virtuel.
7. pour PWA traiter offline et mise à jour si scope.
## Décisions et livrables
Matrice viewport/contenu/input, règles de layout et captures. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas choisir breakpoints par modèles de téléphone uniquement, désactiver zoom, masquer fonctionnalités essentielles ou assimiler émulation à appareil réel. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier débordement à 320 CSS px quand applicable, textes longs, tableaux, menus, focus, orientation et zoom. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Design Excellence
Consulter spatial-design et experience-continuity; adapter la composition sans perte d’action et vérifier les transitions d’espace.

## Visual Engineering
Définir matrice de contextes à partir du risque; inspecter viewport, thèmes, contenu, overflow et adaptation fonctionnelle. Compléter tests de zoom, tactile réel et multi-navigateurs.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Centralize breakpoints; distinguish fluid structural layout from design size/spacing; require identical light/dark viewport pairs and preference contexts.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour VIS-17 et VIS-18, changer largeur utile du conteneur et sens de lecture. Maintenir commandes, données longues et ordre clavier. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
