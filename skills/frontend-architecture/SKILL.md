---
name: frontend-architecture
description: "Architecture applicative frontend. Utiliser pour routing, SSR/CSR, hydration, state, data fetching, cache, frontières, build. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Architecture applicative frontend
## Mandat
Décisions techniques applicatives; pas les règles métier serveur.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Inspecter manifests, lockfiles, architecture et versions.
3. cartographier flux et responsabilités.
4. distinguer state serveur, URL, formulaire, local et global.
5. décider rendu selon contraintes.
6. traiter concurrence, annulation et cache.
7. vérifier frontières et erreurs.
## Décisions et livrables
ADR, diagramme des flux, plan de fichiers, stratégie de données et erreurs. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas changer framework, ajouter dépendance ou migrer sans justification et autorisation si structurante; ne pas inventer API. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier erreurs réseau, races, hydration, autorisations côté serveur, navigation, build et types. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Token Integrity
Integrate generated CSS/theme provider and safe first-paint/SSR/storage/CSP, protect CI and contract; resolve stack/version dependencies. No duplicate theme code.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour DAT, distinguer sélection locale ou globale, maintien de position et surveillance du déplacement lors de la virtualisation. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
