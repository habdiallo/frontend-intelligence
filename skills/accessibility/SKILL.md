---
name: accessibility
description: "Accessibilité. Utiliser pour WCAG 2.2 AA web, clavier, focus, lecteurs d’écran, contrastes, technologies d’assistance. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Accessibilité
## Mandat
Exigences d’accès et classification des obstacles; peut demander blocage.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Définir périmètre et référentiel.
3. examiner sémantique et noms.
4. tester clavier/focus, zoom/reflow, contraste, annonces, erreurs, réduction motion.
5. utiliser axe si disponible.
6. contrôler manuellement les interactions.
7. pour natif utiliser APIs et lecteurs adaptés.
## Décisions et livrables
Constats avec critère, reproduction, impact, remédiation, résultats manuels/automatisés. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas déclarer conformité globale sur axe, screenshots ou code; ne pas utiliser ARIA pour masquer une sémantique incorrecte. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier parcours essentiels clavier et AT, focus restauré, alternatives aux gestes, labels, erreurs et absence de blocage. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Design Excellence
L’accessibilité applicable ne peut pas être compensée par l’esthétique. Séparer critères WCAG et APG heuristique; revue manuelle et outils selon scope.

## Token Integrity
Check actual WCAG pairs and context in every supported palette, forced colors, focus, text scaling, native AT and states; token contrast subset is not conformance.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour ACC et SEL-04, confronter le scénario au critère web applicable, vérifier ses exceptions et distinguer les motifs APG des obligations. En natif, vérifier indépendamment les conventions de la cible. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
