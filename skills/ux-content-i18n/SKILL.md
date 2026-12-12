---
name: ux-content-i18n
description: "UX Writing et internationalisation. Utiliser pour microcopy, erreurs, localisation, RTL, formats, pluriels. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# UX Writing et internationalisation
## Mandat
Contenu et adaptation linguistique; pas rédaction juridique définitive.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Identifier langage utilisateur et action.
3. écrire labels explicites et erreurs réparables.
4. externaliser chaînes.
5. utiliser formats locaux et pluriels.
6. vérifier expansion, RTL et bidi.
7. valider traductions avec locuteurs si possible.
## Décisions et livrables
Glossaire, messages, inventaire chaînes, scénarios de locales. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas inventer traductions validées ou concaténer fragments; ne pas inverser tous les symboles RTL. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier texte long, dates/nombres, noms, pluriels, fallback, focus et lecture des messages. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Décisions UI
Pour TXT et IA, annoncer un fait confirmé, sa conséquence et la reprise. Vérifier noms d’action, pluriels, fuseaux et confirmation des opérations assistées. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
