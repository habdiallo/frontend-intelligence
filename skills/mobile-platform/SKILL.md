---
name: mobile-platform
description: "Mobile natif et multiplateforme. Utiliser pour iOS, Android, React Native, Flutter, SwiftUI, Compose, tablettes, foldables. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Mobile natif et multiplateforme
## Mandat
Comportements natifs et adaptation plateforme; pas conversion automatique du web.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Identifier plateforme, SDK et versions.
3. suivre navigation et conventions OS.
4. concevoir safe areas, back, clavier, permissions, interruption et cycle de vie.
5. définir offline et erreurs.
6. adapter grands écrans.
7. vérifier accessibilité native et gestes alternatifs.
8. tester simulateur et appareil si disponible.
## Décisions et livrables
Spécification par plateforme, adaptations, matrice device/OS, preuves. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas utiliser WCAG web comme unique certification native; ne pas supposer parité iOS/Android ni inventer test sur device. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier Dynamic Type/font scaling, VoiceOver/TalkBack, back, rotation, permissions refusées, réseau intermittent, reprise et cibles tactiles selon plateforme. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.

## Design Excellence
Consulter experience-continuity et interaction-design. L’adaptation native diffère du web responsive; déclarer OS et appareil de preuve.

## Visual Engineering
Ne jamais promouvoir fixtures ou screenshots responsive au rang de preuve native; tester iOS/Android via outils réels séparés.
Voir [protocole local](references/visual-engineering.md).

## Token Integrity
Use native semantic theme providers and approved conversions; no fixed literals for reusable styling; native candidate scan is not proof; verify iOS/Android/device behavior independently.
See [token integrity protocol](references/token-integrity.md).

## Décisions UI
Pour MOB-01, traiter chaque plateforme avec ses tailles, gestes et technologies d’assistance. Consigner ce qui reste à tester sur appareil. Suivre le [contrat des pratiques UI](../../contracts/ui-practices.md) du checkout complet. Si indisponible, signaler les vérifications manquantes.
