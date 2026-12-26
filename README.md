# Frontend Intelligence

Agent externe de conception UI/UX et d'ingénierie frontend web, responsive et mobile. Il aide à prendre des décisions, à développer des interfaces intentionnelles, à vérifier Design Systems, composants, Storybook, rebranding, tokens et thèmes, et à collecter des preuves. Il ne fait pas partie du code métier ou du runtime des applications.

**Une seule implémentation active.** Utiliser le checkout courant (identifié par son commit Git), pas une accumulation d'anciennes versions. Les changements incompatibles sont permis lorsqu'ils simplifient ou améliorent l'outil. Les anciennes implémentations restent accessibles dans l'historique Git, pas dans les instructions actives. `VERSION` identifie une release; ce n'est pas une option de routage. Voir [politique d'évolution](CONTRIBUTING.md) et [changelog](CHANGELOG.md).

## Installation externe

- Conserver ce dépôt séparé du projet cible. Installer les skills nécessaires dans l'emplacement pris en charge par l'agent (`.agents/skills/` pour Codex ou `.claude/skills/` pour Claude Code, selon environnement) et les adaptateurs de `adapters/` lorsque le runtime les prend en charge. Garder un checkout complet accessible pour les contrats et moteurs. Lors d'une mise à jour remplacer **la suite complète** et ses adaptateurs installés, pas fusionner d'anciens fichiers. Ne pas écraser les autres skills ni instructions projet. Définir un chemin de checkout dans les instructions locales de l'agent. Aucune dépendance Frontend Intelligence dans le produit.
- Outils de contrôle : Python 3.10+; environnement dédié, sans charger le projet. Installer les dépendances après autorisation. TypeScript API dans un chemin d'outillage approuvé. Les contrôles visuels nécessitent Playwright/Chromium et les bibliothèques d'images. Les versions dans les requirements sont des versions d'outillage, pas un support multi-version de Frontend Intelligence.

```bash
python -m pip install -r requirements-tokens.txt
npm install --prefix /tmp/fi-tools --ignore-scripts --no-audit typescript@5.8.3
export FI_TYPESCRIPT_NODE_PATH=/tmp/fi-tools/node_modules
# Optionnel pour observation et comparaison d'images
python -m pip install -r requirements-visual.txt
python -m playwright install chromium
```

### Installer ou mettre à jour les agents Codex

Depuis le checkout de confiance, à la première installation **et après chaque mise à jour**, exécuter les deux commandes suivantes. Elles utilisent uniquement la bibliothèque standard de Python.

```bash
python tooling/sync_adapters.py --install-codex
python tooling/sync_adapters.py --install-codex --check
```

La commande vérifie les adaptateurs générés à partir de `agents/`, puis installe les TOML sous `$CODEX_HOME/agents` (par défaut `~/.codex/agents`). Une mise à jour Git seule ne copie aucun profil. Ne jamais installer les TOML par lien symbolique. Codex peut lister les rôles puis refuser leur chargement avec `Too many levels of symbolic links`.

Les liens vers les adaptateurs de ce checkout sont remplacés par des fichiers ordinaires. Le manifeste `.frontend-intelligence-agents.json` sous le répertoire Codex conserve les empreintes des copies gérées. Les fichiers identiques sont conservés. Une modification locale, un lien étranger ou un profil retiré du catalogue demandent une vérification manuelle avant toute mise à jour. Sauvegarder les personnalisations en dehors du répertoire des profils avant de résoudre le conflit. Les profils tiers restent intacts.

Le contrôle avec `--check` est en lecture seule. Sans `--install-codex`, le script vérifie ou régénère uniquement les adaptateurs du dépôt. Après changement, ouvrir une nouvelle session si nécessaire et demander un lancement par nom de rôle pour vérifier le chargement effectif. La simple liste des rôles ne le garantit pas.

## Un seul point d'entrée

Depuis le checkout de l'outil (`/tmp` représente un dossier de travail hors du projet) :

```bash
python engine/fi.py --help
python engine/fi.py --version
python engine/fi.py scan /chemin/projet > /tmp/fi-discovery.json
python engine/fi.py plan /chemin/projet --mode audit --platform web --risk M --design-scope flow visual > /tmp/fi-plan.json
python engine/fi.py draft /chemin/projet /tmp/fi-plan.json --builder frontend-agent > /tmp/fi-report.json
python engine/fi.py brief-template /chemin/projet /tmp/fi-plan.json > /tmp/fi-brief.json
```

Définir l'intention et les tags selon la tâche; ne pas les minimiser pour éviter des gates. Un plan de design (concept) ne réclame pas de preuve runtime. Pour implémentation, garder le plan approuvé séparé de la cible. Un seul plan `fi.plan`, un seul rapport `fi.report` avec `gates`, `brief` et `design_review`. Le plan fixe les critères; le rapport initial est UNVERIFIED. Les références de preuve contiennent `path`, `sha256`, `method`, plus le contexte requis selon leur nature. Les anciens formats sont rejetés; refaire plan/rapport au besoin avec le checkout courant. Les contrats et rapports des différentes disciplines sont complémentaires, non des générations de la suite.

### Décisions UI et portée des règles

Le [registre](knowledge/ui-practices.md) associe chaque pratique à un contexte, un niveau, un agent, un skill, des limites et un test. Le [contrat de décision](contracts/ui-practices.md) décrit les déclencheurs et les preuves du gate `ui-practices`. Lire le [bilan d’intégration](knowledge/ui-practices-review.md) pour les sources et les arbitrages.

```bash
python engine/fi.py plan /chemin/projet forms selection feedback shared storybook --mode audit --platform web --risk M > /tmp/fi-plan.json
python engine/fi.py draft /chemin/projet /tmp/fi-plan.json --builder frontend-agent > /tmp/fi-report.json
```

Le plan ne choisit pas les fonctionnalités d’après le nom du framework. Déclarer explicitement les tâches touchées. Lire `practices`, compléter `decisions` et les preuves du gate dans le rapport. Refaire le plan après mise à jour du registre. Les missions sans pratique applicable conservent leur parcours. Après une mise à jour du checkout, suivre la procédure [Installer ou mettre à jour les agents Codex](#installer-ou-mettre-à-jour-les-agents-codex).

### Tokens et thèmes

```bash
python engine/fi.py tokens contract /tmp/design-contract.json
python engine/fi.py tokens css /tmp/design-contract.json > /tmp/tokens.generated.css
python engine/fi.py tokens check /chemin/projet /tmp/design-contract.json --node-path "$FI_TYPESCRIPT_NODE_PATH"
python engine/fi.py tokens check /chemin/projet /tmp/design-contract.json --node-path "$FI_TYPESCRIPT_NODE_PATH" --partial-contract --source-root src --exclude-root src/api/generated
python engine/fi.py tokens theme-plan /tmp/design-contract.json /tmp/visual-spec.json /tmp/theme-map.json
python engine/fi.py tokens theme-runtime /chemin/projet /tmp/design-contract.json /tmp/visual-spec.json /tmp/theme-map.json /tmp/after
```

La politique de thème se déclare au moment du plan et dans les deux contrats `fi.tokens` et `fi.storybook`. Les valeurs sont `light-only`, `dark-only` et `multi-theme` (par défaut). Une palette unique reste stable si la préférence du système change. Les couleurs forcées restent disponibles.

```sh
python engine/fi.py plan /chemin/projet tokens theme storybook --mode audit --platform web --risk M --theme-policy light-only
```

Utiliser le champ `"theme_policy": "light-only"` dans les contrats correspondants et conserver uniquement la clé `light` dans `themes`. Pour mémoriser le choix localement, renseigner la racine exacte dans le [fichier externe de politiques](contracts/token-integrity.md). Une palette manquante ne suffit jamais à choisir une politique.

Contrat adapté au projet et approuvé, à partir de [templates/token-contract.json](templates/token-contract.json). Ne pas appliquer la marque de démonstration au projet. `css_variables` permet de reprendre les noms de variables existants. `tokens aliases` analyse les graphes DTCG simples (pas un substitut au contrat strict). Déclarer `--partial-contract` pour un candidat incomplet : la couverture globale reste UNVERIFIED, les défauts locaux indépendants peuvent rester FAIL. `--source-root` et `--exclude-root` sont répétables et leurs chemins exclus figurent au rapport. Pour `assess`, utiliser `--token-root`, `--token-source-root`, `--token-exclude-root` et `--partial-token-contract` avec la même portée. Consulter [Token integrity](contracts/token-integrity.md). Support partiel CSS/JS/TS/JSX/TSX, HTML/SVG; les syntaxes non résolues doivent rester UNVERIFIED. Vue/Svelte/SCSS/LESS, Angular templates, CSS-in-JS dynamiques, Tailwind compilé et natif nécessitent des analyseurs adaptés. Le contrôle des contrastes est limité aux paires opaques sRGB déclarées. La persistance des préférences, SSR, forced colors, les états et les comportements natifs nécessitent des tests réels.

### Observation, comparaison, Storybook

```bash
python engine/fi.py visual plan /tmp/visual-spec.json --plan /tmp/fi-plan.json --root /chemin/projet
python engine/fi.py visual capture /chemin/projet /tmp/visual-spec.json /tmp/after --plan /tmp/fi-plan.json --origin http://127.0.0.1:3000 --font-environment test-r1 --authorize-test
python engine/fi.py visual verify /chemin/projet /tmp/visual-spec.json /tmp/after --plan /tmp/fi-plan.json
python engine/fi.py visual compare /tmp/visual-spec.json /tmp/before /tmp/after /tmp/comparison
python engine/fi.py visual packet /tmp/visual-spec.json /tmp/after /tmp/review --before /tmp/before
python engine/fi.py storybook coverage storybook-static/index.json story-contract.json
python engine/fi.py storybook matrix storybook-static/index.json /tmp/storybook-contract.json /tmp/storybook-spec.json
```

Environnement de test autorisé et données fictives uniquement. Utiliser la même racine de projet pour plan, capture, vérification et `assess` ; dans un monorepo, conserver la racine du plan et mettre les chemins frontend dans la spec. Le préflight lié vérifie `parent_plan_id` avant capture. Le color scheme du navigateur n'atteste pas du thème applicatif ; `visual packet` le signale et `theme-runtime` demande des probes calculées. Contrat de capture explicite, scope local, pas de démarrage de serveur ni de navigateur distant automatiquement. Comparaison identique de contexte; les différences doivent être critiquées et approuvées, pas simplement tolérées. Les outils ne déclenchent pas de modèle multimodal. [Visual engineering](contracts/visual-engineering.md) · [Design Excellence](contracts/design-excellence.md).

### Évaluation et qualité

```bash
python engine/fi.py validate /chemin/projet /tmp/fi-plan.json /tmp/fi-report.json --evidence-root /tmp/evidence
python engine/fi.py assess /chemin/projet /tmp/fi-plan.json /tmp/fi-report.json --evidence-root /tmp/evidence \
  --token-contract /tmp/design-contract.json --visual-spec /tmp/visual-spec.json \
  --capture-dir /tmp/after --theme-map /tmp/theme-map.json --node-path "$FI_TYPESCRIPT_NODE_PATH"
python engine/fi.py evaluate evals/protocol-template.json evals/trials-template.json
```

Pour le gate Storybook web, fournir en plus `--storybook-index`, `--storybook-contract`, `--storybook-spec`, `--storybook-capture-dir`, `--storybook-theme-map`. Spécification et captures Storybook séparées de l'application. `assess` choisit les contrôles déterministes requis d'après le plan. Un rapport structurel seul ne remplace pas les contrôles recalculés. `STRUCTURAL_PASS`, `STATIC_PASS`, `OBSERVED_PASS` et `CHECKS_PASS` ont des périmètres différents; aucun ne certifie une livraison, l'accessibilité complète, l'utilisabilité ou l'origine du build. Les inputs manquants ou contrôles non exécutés restent UNVERIFIED; FAIL/INVALID/UNVERIFIED sortent avec un code non nul. Évaluer les comportements utilisateur, la performance, la sécurité, l'accessibilité, les préférences et la plateforme native avec les tests réels et une revue indépendante si nécessaire.

## Organisation

- `agents/`: mandats des agents, source des adaptateurs; `skills/`: compétences à charger selon besoin.
- `engine/fi.py`: seule CLI. `routing.py` / `practices.py` / `workflow.py`: politique, plan et rapport; `discovery.py`: inventaire et Storybook; `visual.py`, `observation.py`, `visual_review.py`: capture/contrôles; `tokens.py`, `token_lint.py`, `token_audit.py`, `theme.py`: token integrity; `evaluation.py`: comparaison appariée; `dtcg.py`: analyse limitée des alias DTCG.
- `contracts/`, `knowledge/`, `playbooks/`, `profiles/`, `templates/`: références métier; `fixtures/`: démonstrations et cas négatifs; `evals/`: évaluation des agents.
- `integrations/`: exemples de CI et de contrôle de thème. Les projets cibles doivent conserver leurs propres outils de qualité. Aucun déploiement ou test distant automatique.

## Tests du dépôt

```bash
python -m unittest discover -s engine -v
python tooling/sync_adapters.py --check
python engine/fi.py tokens check fixtures/tokens/good fixtures/tokens/contract.json --node-path "$FI_TYPESCRIPT_NODE_PATH"
# Doit échouer : fixture volontairement non conforme
python engine/fi.py tokens check fixtures/tokens/bad fixtures/tokens/contract.json --node-path "$FI_TYPESCRIPT_NODE_PATH"
```

Les résultats doivent être régénérés pour chaque commit; l'historique de rapports n'est pas une preuve actuelle. Les scénarios comportementaux, l'orchestration réelle Codex/Claude et la validation native sur projets clients exigent un environnement dédié. Ne jamais déduire une amélioration UI/UX des seuls tests unitaires. Les limites connues sont consignées dans [SOURCES.md](SOURCES.md), les contrats et la [politique d'évolution](CONTRIBUTING.md).
