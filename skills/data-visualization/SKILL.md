---
name: data-visualization
description: "Visualisation de données. Utiliser pour charts, dashboards, tables, encodages, données manquantes. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Visualisation de données
## Mandat
Choix d’encodage et lisibilité des données.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Identifier question analytique, unités et granularité.
3. choisir table ou graphique selon tâche.
4. définir échelles, légendes, états manquants.
5. fournir alternative accessible.
6. tester densité mobile et valeurs extrêmes.
## Décisions et livrables
Spécification graphique, données exemples, alternatives. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas inventer données, tronquer axes trompeusement ou compter sur couleur seule. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier unités, zéro si nécessaire, incertitude, formats locaux, clavier et équivalent textuel. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Token Integrity
Map chart series and states to approved color roles and test actual contrast/meaning; do not assume semantic colors for arbitrary data.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour VIS-12 et VIS-13, vérifier la stabilité des séries, les repères sans couleur, les unités et les valeurs accessibles après filtrage. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
