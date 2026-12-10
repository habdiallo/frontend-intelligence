# Fiche de décision — experience-continuity

## Matrice de transitions
| Transition | Invariant | Test |
|---|---|---|
| Liste/détail/retour | filtre, sélection, repérage | choisir, ouvrir, retourner |
| Compact/large | même tâche et état | redimensionner pendant interaction |
| Rotation/native | données et retour | tourner avec saisie en cours |
| Offline/reprise | statut honnête et récupération | interrompre, reconnecter |
| Deep link/session | contexte valide sans fuite | entrée directe, expiration |
| Traduction/RTL | sens et logique | langue, ordre de focus, contenu long |
Stocker seulement les données nécessaires, avec durée et sécurité appropriées. Les invariants d'expérience ne signifient pas une copie pixel-à-pixel. Tester web et natives séparément, déclarer OS et environnement.

Référentiel détaillé dans le package complet : `knowledge/design-excellence/interaction-and-continuity.md`. Suivre le contrat de conception, respecter le périmètre et distinguer observation/hypothèse.

**Sources à consulter selon la tâche**
- https://developer.apple.com/design/human-interface-guidelines/layout
- https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts
