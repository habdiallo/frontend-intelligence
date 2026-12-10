---
name: frontend-performance
description: "Performance frontend. Utiliser pour Core Web Vitals, bundle, rendu, réseau, images, mémoire, batterie mobile. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Performance frontend
## Mandat
Budgets et diagnostic mesuré; pas optimisation spéculative.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Mesurer baseline, distinguer laboratoire et terrain.
3. identifier coût dominant réseau/CPU/rendu.
4. définir budget projet.
5. optimiser par impact.
6. répéter mesures comparables.
7. sur mobile profiler jank, mémoire et énergie si outils disponibles.
## Décisions et livrables
Baseline, budgets, diagnostic, mesures avant/après. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas promettre score ou gain sans mesure; ne pas sacrifier accessibilité ni fonctionnalité pour un score. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Web: repères LCP ≤2,5 s, INP ≤200 ms, CLS ≤0,1 au 75e percentile terrain; vérifier régressions et contextes; natif budgets selon appareils. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Token Integrity
Verify fonts, rendering and theme switching performance; avoid flash/reflow and unnecessary duplicate CSS; no style exceptions merely for speculative speed.
See [token integrity protocol](references/token-integrity.md).
