---
name: product-design-patterns
description: "Choisir un pattern UX d’application à partir des besoins, contraintes et références professionnelles; comparer les alternatives."
---
# product-design-patterns

## Mandat et routage
Responsable : experience-lead; component-architect. Choisir un pattern UX d’application à partir des besoins, contraintes et références professionnelles; comparer les alternatives. Ne charger que si la tâche touche ce domaine.

## Procédure
1. Décrire problème, fréquence, complexité, données, permissions, plateforme et risques; rechercher pattern existant dans projet et référentiel.
2. Comparer au moins deux patterns pour un changement structurant : liste/détail, tableau/cartes, filtres persistants/contextuels, inline/modal, wizard/page unique.
3. Lire la fiche métier pertinente; utiliser les produits de référence pour une hypothèse, non comme preuve que la solution fonctionne ici.
4. Définir anatomie, états, variantes, interaction, erreurs, adaptation, contrats de données et tests.
5. Réutiliser les primitives existantes; décider si le pattern relève d’un composant partagé, d’une composition ou d’un feature.

## Critères observables
- Le pattern résout le problème réel et conserve tâches essentielles, contrôle et récupération.
- Ne pas copier une UI propriétaire, ses visuels ni sa marque.
- Critères vérifiés sur scénarios représentatifs; les références ne remplacent pas le test.

## Limites
Ne pas assimiler une tendance, un exemple de galerie ou une image de produit à une validation UX. Toujours respecter le périmètre et les autorisations. En audit : aucune écriture dans le projet. Si preuve absente, UNVERIFIED.

## Exemple
Pour la messagerie, liste/détail peut devenir liste puis détail sur mobile; conserver sélection et retour.

## Livrable
Constat ou décision, contexte, alternative, preuve ou hypothèse, impact, critère de vérification, statut et propriétaire. Pour le protocole détaillé lire [référence opérationnelle](references/operational.md).
