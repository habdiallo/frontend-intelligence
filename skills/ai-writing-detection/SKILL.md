---
name: ai-writing-detection
description: "Examiner la provenance d’un texte avec les guides Wikipédia sur les signes de rédaction par IA. Utiliser pour vérifier un texte suspect, appliquer une règle sans IA générative ou contrôler les formulations nouvelles ou modifiées d’un produit et de ses traductions."
---
# Détection de rédaction par IA

Appliquer cette revue en lecture seule au texte final, y compris les traductions, titres, libellés, messages, aides et promesses produit. La règle Frontend Intelligence couvre la génération, la réécriture et la traduction génératives des passages livrés. Lire [les catégories de signes et les cas de référence](references/wikipedia.md). Pour une mission Frontend Intelligence, renseigner le gate `ai-use-review` dans le rapport courant.

1. Délimiter les ajouts ou modifications à vérifier et identifier la version exacte, les écrans ou chemins, les langues et les sources éditoriales autorisées. Écarter du périmètre les citations clairement signalées, les exemples de détection et le texte de démonstration exclu du livrable.
2. Repérer des passages précis. Distinguer traces conversationnelles, anomalies de références, ruptures de contexte et formes stylistiques répétées. Examiner les explications plausibles, dont le ton de marque, la langue, les modèles de contenu et le format attendu. Pour un libellé court, partir du catalogue ou de la source éditoriale.
3. Vérifier les affirmations importantes contre les sources qui les étayent. Comparer le texte à sa version approuvée, aux brouillons ou à l’historique disponible. Demander au responsable l’origine de la formulation et les outils utilisés si elle reste incertaine. Consulter uniquement les éléments autorisés et garder les textes confidentiels hors des détecteurs tiers.
4. Rendre un verdict sur la version examinée. Dans les preuves, consigner le périmètre, la provenance consultée, le passage et son emplacement, les signes et contre-indices, les sources vérifiées et leurs limites. Citer le minimum nécessaire. Ne pas assigner de probabilité ni imputer une faute à l’auteur.

| Statut | Critère | Suite |
|---|---|---|
| `PASS` | La provenance humaine du texte concerné est documentée et aucune preuve contraire ne reste à traiter. | Joindre la déclaration ou la trace éditoriale pertinente, liée à la version et au périmètre. |
| `FAIL` | L’usage génératif dans les passages livrés est établi par une déclaration explicite ou une trace vérifiable reliant la sortie au texte. | Bloquer la validation. Demander un texte rédigé par une personne à partir des sources, puis revoir la nouvelle version. |
| `UNVERIFIED` | La preuve de provenance manque, la couverture est partielle ou des éléments crédibles restent à vérifier. | Suspendre la validation et préciser l’élément attendu. |

Un signe stylistique, un lien de suivi, une erreur factuelle ou un score de détecteur ne suffit jamais à établir l’usage pour `FAIL`. Remonter séparément les erreurs de contenu au contrôle éditorial. Ne pas générer le texte final sous cette règle ni tenter de lever le blocage en retouchant les signes. Enregistrer dans le gate le `status`, un `reason` concret et les références d’`evidence` disponibles (`path`, `sha256`, `method`, avec artefacts conservés hors du projet cible). Relancer la validation sur les preuves courantes.
