---
name: typography-craft
description: "Définir ou corriger les systèmes typographiques, lisibilité, rythme, texte dense, hiérarchie, troncature et localisation."
---
# typography-craft

## Mandat et routage
Responsable : visual-design-lead. Définir ou corriger les systèmes typographiques, lisibilité, rythme, texte dense, hiérarchie, troncature et localisation. Ne charger que si la tâche touche ce domaine.

## Procédure
1. Inventorier familles, rôles, tailles, graisses, hauteur de ligne, largeur de lecture et chiffres. Définir les rôles titre, corps, libellé, aide, données et code selon besoin.
2. Choisir des polices licenciées et adaptées aux langues; garder des fallbacks métriquement acceptables et tester le chargement.
3. Régler contraste et alignement; utiliser des chiffres tabulaires si la comparaison le demande; privilégier une casse et une ponctuation naturelles.
4. Vérifier textes longs, zoom, redimensionnement, Dynamic Type, RTL et nombres/devises locales. Autoriser retour à la ligne et accès au texte complet.
5. Comparer rendu normal, dense, compact, thème et langue; mesurer les défauts de clipping et les décalages de layout.

## Critères observables
- La hiérarchie ne dépend pas uniquement de la couleur ou de la taille.
- Le texte reste lisible et utilisable après agrandissement; pas de taille minimale universelle imposée à toutes plateformes.
- Pas de texte à faible contraste pour masquer de l’information nécessaire.

## Limites
Le choix de famille n’est pas un indicateur d’origine IA. Les exigences de contraste normatives relèvent du skill accessibilité. Toujours respecter le périmètre et les autorisations. En audit : aucune écriture dans le projet. Si preuve absente, UNVERIFIED.

## Exemple
Un tableau financier combine alignement des montants, chiffres tabulaires, devise et format local cohérents.

## Livrable
Constat ou décision, contexte, alternative, preuve ou hypothèse, impact, critère de vérification, statut et propriétaire. Pour le protocole détaillé lire [référence opérationnelle](references/operational.md).

## V4.3 Token Integrity
Centralize families, weights, sizes, line height and tracking in approved typed semantic tokens; preserve Dynamic Type/native scaling. Distinguish font-face asset metadata from UI values.
See [token integrity protocol](references/token-integrity.md).
