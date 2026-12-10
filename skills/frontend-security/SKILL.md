---
name: frontend-security
description: "Sécurité et confidentialité frontend. Utiliser pour XSS, stockage, secrets, auth UI, consentement, données sensibles. Ne pas activer pour une tâche sans lien avec ce périmètre."
---
# Sécurité et confidentialité frontend
## Mandat
Risques côté client et contrats de confiance; sécurité serveur hors preuve directe.
## Procédure
1. Lire le brief et les instructions du projet; identifier les preuves et les outils disponibles.
2. Cartographier données et frontières.
3. vérifier rendu non fiable, URLs, dépendances, stockage et logs.
4. valider que serveur impose authz.
5. examiner CSRF/CSP selon architecture.
6. minimiser tracking et permissions.
7. proposer tests non destructifs.
## Décisions et livrables
Menaces, constats, remédiations, tests et risques résiduels. Documenter alternatives si pertinentes, fichiers concernés et critères d’acceptation.
## Limites
Ne pas présenter masquage UI comme autorisation; ne pas exposer secrets ni lancer attaques sur services réels. Signaler les dépendances aux autres spécialistes à l’orchestrateur. Ne pas élargir le périmètre ni modifier des fichiers en mode audit.
## Validation
Vérifier injection, fuite données, redirections, sessions, consentement et dépendances selon périmètre. Déclarer PASS, FAIL, UNVERIFIED ou N/A pour chaque contrôle; joindre une preuve ou une justification. Lire [la référence de travail](references/method.md) pour les cas limites et le contrat de sortie.

## Protocole opérationnel
Lire [operational.md](references/operational.md) pour les décisions et critères propres au domaine.
