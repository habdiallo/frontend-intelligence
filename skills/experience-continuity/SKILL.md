---
name: experience-continuity
description: "Garantir cohérence des parcours, états, navigation et langage entre écrans, sessions et plateformes web et mobiles."
---
# experience-continuity

## Mandat et routage
Responsable : experience-lead; web-responsive-specialist; mobile-platform-specialist. Garantir cohérence des parcours, états, navigation et langage entre écrans, sessions et plateformes web et mobiles. Ne charger que si la tâche touche ce domaine.

## Procédure
1. Tracer entrée, transitions, sorties, deep links, retour, actualisation, redimensionnement, interruption, expiration de session et reprise.
2. Identifier l’état utilisateur à conserver : sélection, filtre, position, saisie non soumise, opérations en cours; définir stockage avec confidentialité et durée.
3. Distinguer invariants (sens des actions, données, statuts, marque) et adaptations natives (navigation, gestes, safe areas, fenêtre).
4. Tester du contexte compact au large, clavier virtuel, rotation, arrière-plan et reconnexion selon plateforme; prévoir absence de connexion et conflits si concernés.
5. Contrôler cohérence des labels, états de sélection, erreurs, confirmations, chemins retour et liens directs sur chaque surface.

## Critères observables
- Aucune perte de travail silencieuse, impasse ou action essentielle cachée.
- L’adaptation respecte les conventions locales plutôt qu’une identité pixel à pixel.
- Les tests web émulés ne sont pas des preuves d’exécution native.

## Limites
Ne pas persister données sensibles pour une continuité apparente; pas de promesse cross-device sans support backend. Toujours respecter le périmètre et les autorisations. En audit : aucune écriture dans le projet. Si preuve absente, UNVERIFIED.

## Exemple
Un passage de détail seul à liste/détail conserve l’élément sélectionné; le retour fonctionne dans les deux orientations.

## Livrable
Constat ou décision, contexte, alternative, preuve ou hypothèse, impact, critère de vérification, statut et propriétaire. Pour le protocole détaillé lire [référence opérationnelle](references/operational.md).

## Visual Engineering
Comparer écrans et parcours, exiger assertions de préservation d’état; cohérence d’intention ne signifie pas uniformité visuelle native/web.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Theme switch preserves task, focus and route; verify preference, system change and cross-device/platform continuity.
See [token integrity protocol](references/token-integrity.md).
