# Contrat de revue des pratiques UI

Le [registre](../knowledge/ui-practices.md) est la source commune des décisions et des contrôles du plan. Garder une ligne par intention et un seul propriétaire par ligne. Le second terme du titre de groupe désigne le skill. Ne jamais copier ce registre dans le produit, son build ou sa CI.

## Déclenchement

L’orchestrateur identifie les tâches réellement affectées pendant le scan en lecture seule. Déclarer les tags avant le plan. Une règle s’active si au moins un de ses déclencheurs est présent, sous réserve de plateforme. Les tags fonctionnels impliquent une revue visuelle. Un système ne possède pas automatiquement toutes les fonctionnalités. Compléter le périmètre si la tâche s’étend et refaire le plan avant de réutiliser les preuves.

| Tâche observée | Tags à associer selon le périmètre |
|---|---|
| Palette, identité ou thèmes | `tokens`, `theme`, `system` pour une décision structurelle |
| Nouveau composant réutilisable documenté | `shared`, `storybook`, `registry` si le cycle de vie évolue |
| Formulaire avec choix et erreurs | `forms`, `selection`, `feedback`, `content` pour l’écriture |
| Données et déplacement | `data`, `drag`, `navigation` si la vue change |
| Mouvement et orientation | `motion`, `visual`, `content` pour un changement de langue |
| Expérience assistée | `ai-ui`, `feedback`, `critical` si l’action est sensible |

Les missions sans déclencheur conservent leurs contrôles existants. Les critères WCAG web et les contrats de combobox web ne sont pas projetés automatiquement sur des vues natives. En mission mixte, documenter explicitement la plateforme de chaque preuve, exercer séparément les conventions de chacun des systèmes et conserver le contrôle d’accessibilité commun.

## Revue des messages et de la composition

Pour les décisions retenues par le plan, utiliser le [protocole du système de design](../skills/design-system-intelligence/SKILL.md) et les champs de preuve existants. En conception, décrire les variantes étudiées. En audit ou en réalisation, distinguer les écrans réellement observés des cas à vérifier.

- **TXT-04** · Le responsable de l’expérience compare la tâche avec et sans l’explication. Dans `reason`, préciser l’information perdue ou le risque évité, ou indiquer pourquoi le texte peut être retiré. Par exemple, un rappel générique sous des filtres visibles peut disparaître. Une exception de calcul susceptible de fausser une décision mérite une précision ciblée.
- **VIS-20** · Le responsable visuel compare à contenu constant les formats applicables, y compris les largeurs intermédiaires. Relever l’action prioritaire, les alignements, le regroupement des commandes et l’espace laissé aux résultats. Par exemple, passer de zéro à plusieurs filtres puis choisir le tri au libellé le plus long. Vérifier la lisibilité et la hauteur des commandes voisines, y compris avec texte agrandi. Justifier tout décalage intentionnel.

Rattacher ces observations aux preuves de chaque décision. Si un contrôle applicable n’a pas été exercé, conserver `UNVERIFIED`. L’absence de débordement horizontal ou une capture à une seule largeur ne démontre pas à elle seule une composition adaptative réussie.

## Arbitrage

- **N · Normatif** dans le cadre visé, ici les critères WCAG 2.2 web cités. Vérifier niveau, périmètre, textes complets et exceptions prévues par le critère. Une exception documentée qui satisfait le critère relève de PASS avec preuve. Aucune dérogation esthétique. Une exigence applicable manquée doit échouer.
- **B · Bonne pratique** retenue par défaut. Justifier toute adaptation par une alternative, une contrainte et un résultat vérifié.
- **C · Contextuel** lorsque le problème et les conditions décrits se présentent. Comparer les solutions disponibles avec la tâche et le comportement de la plateforme.
- **E · Esthétique** exprime une direction. Comparer les options à contenu constant. Un goût personnel ne suffit pas à rejeter la solution. Imputer les défauts mesurables au critère concerné.

Les préférences ne remplacent jamais une exigence de sécurité, un contrat de marque validé ou un impératif d’accessibilité. Les guides APG illustrent des motifs et la façon de les implémenter. Vérifier le HTML ou le contrôle natif avant une construction personnalisée. Les critères du registre complètent les autres gates, notamment token integrity, observation et critique indépendante. Ils ne constituent pas une certification.

## Contrat exécutable

1. Lire `plan.practices`. Chaque entrée fige propriétaire, skill, niveau, déclencheurs, contexte, recommandation, contre-exemple, raison, limite, vérification et sources. Tout changement du registre invalide le plan antérieur. Replanifier avec le checkout courant.
2. Partager le même contrat avec les spécialistes. Avant réalisation, préciser le comportement attendu et les états à vérifier. En conception, conserver les preuves conceptuelles séparées des constats runtime. L’auteur ne signe pas sa propre revue indépendante.
3. Compléter dans le rapport unique de `draft` le gate `ui-practices`. Référencer les artefacts vérifiables dans sa liste `evidence` avec chemin relatif, méthode et SHA-256 selon [le contrat de preuve](evidence.md). Une preuve peut couvrir plusieurs points si le contexte et les observations permettent de les distinguer.
4. Pour chaque entrée de `decisions`, inscrire `status`, `reason` et `paths`. Les chemins sont ceux des artefacts du gate. Dans la justification, indiquer ce qui a été fait ou évité, le contexte, l’observation et les limites. Un point non examiné reste UNVERIFIED. PASS et FAIL exigent une observation. ADAPTED décrit la solution différente vérifiée et son compromis. OUT_OF_SCOPE documente l’absence du contexte, avec une preuve, jamais le manque de temps ou d’appareil. Toute décision autre que UNVERIFIED requiert une justification et au moins un chemin valide.
5. Le gate doit refléter les décisions. FAIL est prioritaire, puis UNVERIFIED, sinon PASS. La section `gates.practices` de la validation présente `planned`, `in_scope` et `by_status`. Le nombre dans le périmètre inclut les décisions non vérifiées. La revue indépendante confirme les choix de périmètre. Rapporter séparément les dénominateurs envisagés, applicables, exercés, adaptés et non vérifiés. Une décision hors périmètre ne compte pas comme vérifiée. Le validateur contrôle la structure et les empreintes. Il ne juge ni la vérité des observations, ni la pertinence des exclusions ou des choix visuels.

Exemple de forme pour une seule décision, à renseigner uniquement après observation réelle et inscription de l’artefact dans le gate.

```json
{
  "SEL-03": {
    "status": "UNVERIFIED",
    "reason": "Réponse tardive à provoquer avant validation",
    "paths": []
  }
}
```

## Identifiants dans les comptes rendus

Lorsque le produit possède son propre référentiel, préfixer les citations humaines du registre externe par `FI/`, par exemple `FI/VIS-17`, et celles du produit par son nom de convention local. Ne jamais supposer que deux numéros identiques portent la même exigence. Les clés des fichiers structurés restent les identifiants exacts du plan.
