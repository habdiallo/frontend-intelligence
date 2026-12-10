# Frontend Intelligence 4.3.0 — Token-First & Design System Integrity

**12 agents, 31 skills, toutes les capacités V4.2 conservées.** V4.3 rend la centralisation des valeurs de design, la parité Light/Dark et les contrôles de thème exécutables et stricts dans le périmètre analysé. Aucun résultat n'est une certification UI/UX ni WCAG. Lire [contrat](contracts/token-integrity.md) et [référentiel](knowledge/token-integrity/README.md). Les documents V4.2 et précédents restent disponibles ([V4.2](README-v4.2.md), [V4.1](README-v4.1.md), [V4.0](README-v4.0.md)).

## Installation / intégration
1. Extraire le ZIP en dehors du projet à auditer. Conserver le package accessible à l'orchestrateur. Installer les Skills dans `.agents/skills/` (Codex) ou `.claude/skills/` (Claude Code) selon version; adaptateurs dans `adapters/`. Fusionner AGENTS.md sans écraser les instructions existantes. Voir README-v4.2 pour les versions et limitations. Aucun agent runtime n'a été exécuté ici.
2. Préparer Python 3.10+ avec dépendances dans un venv dédié, Node et TypeScript dans un environnement d'outillage approuvé (pas de chargement du projet). Versions exercées: tinycss2 1.5.1, TypeScript 5.8.3, Node 22.16.0, Python 3.13.5. Pour visualisation V4.2, installer en plus `requirements-visual.txt` et navigateur Playwright. Exécuter uniquement après autorisation dans votre environnement; aucune installation automatique par le moteur.

```bash
python -m pip install -r requirements-tokens.txt
# Installer TypeScript dans un répertoire d'outillage dédié, pas dans le projet.
npm install --prefix /tmp/fi-tools --ignore-scripts --no-audit typescript@5.8.3
export FI_TYPESCRIPT_NODE_PATH=/tmp/fi-tools/node_modules
```

3. Auditer le projet en lecture seule: scanner V4, inventaire de la stack, des tokens, du provider, des bibliothèques et du Storybook. Préserver les conventions. Construire/faire approuver le contrat à partir du modèle `templates/token-contract-v43.json`, hors cible pendant audit. `css_variables` permet de reprendre les noms de variables existants; le format du contrat est spécifique, un export DTCG arbitraire doit être adapté. Ne pas remplacer un Design System existant sans autorisation.

## Commandes (répertoire racine du package)

```bash
# Examiner la complétude, les alias, les types, les paires de contraste.
python engine/v43.py contract /tmp/design-contract.json
# Générer uniquement vers un fichier temporaire, pour revue (pas écriture dans projet pendant audit).
python engine/v43.py css /tmp/design-contract.json > /tmp/tokens.generated.css
# Après revue et autorisation d'implémentation, copier le fichier au chemin généré prévu par contrat.
python engine/v43.py check /chemin/projet /tmp/design-contract.json \
  --node-path "$FI_TYPESCRIPT_NODE_PATH" > /tmp/token-report.json
```

Toute erreur, violation ou limite détectée retourne nonzero; `STATIC_PASS` = contrôle statique du sous-ensemble déclaré. Ne pas masquer le code de sortie. L'absence de TypeScript alors que des sources JS/TS existent produit UNVERIFIED. Le scanner ne lance pas de code, build, réseau ou script projet. Une valeur brute doit être dans le registre primitif (ou asset/exception spécifique), pas dans une déclaration de composant. Une variable CSS inconnue, un token primitif utilisé dans composant, une référence de mauvais type, un fallback brut, un override de token ou une modification du CSS généré déclenche un contrôle. Les utilitaires explicitement mappés sont générés en CSS; une classe Tailwind arbitraire ou non reliée à un mapping vérifié n'est pas acceptée. Une expression dynamique non résolue est non vérifiée. Le rapport contient fichiers, règles, empreintes, graph de candidats imports/noms et répertoires exclus. Les rapports peuvent contenir du code; ne pas partager de données sensibles sans revue.

### Démonstration reproductible
```bash
python engine/v43.py check fixtures/tokens43/good fixtures/tokens43/contract.json --node-path "$FI_TYPESCRIPT_NODE_PATH"
python engine/v43.py check fixtures/tokens43/bad fixtures/tokens43/contract.json --node-path "$FI_TYPESCRIPT_NODE_PATH"
```
Le second doit échouer (hardcodes CSS/TSX, fallback, primitive, classes arbitraires et styles dynamiques). Le premier utilise exactement le CSS généré et le même composant dans les deux thèmes. Les résultats effectivement exécutés sont dans `validation/v4.3/`.

### Exceptions et CI
Aucune exception par défaut, pas de baseline automatique. Pour un élément legacy ou asset justifié, consulter `templates/token-exceptions-v43.json` et contrat; fournir le fingerprint exact du rapport, le nombre maximal, ticket, propriétaire, approbateur distinct déclaré, échéance <=90 jours. Aucun bypass des références, thèmes incomplets, contrastes, styles non analysés ou artefacts générés. Protéger contrat, exceptions, workflow et outil (CODEOWNERS, approbations, branches protégées); identité déclarée n'est pas authentifiée. Ne pas générer d'exceptions pour de nouveaux choix arbitraires.
```bash
bash integrations/ci43/token-gate.sh . /chemin/projet /tmp/design-contract.json /tmp/token-report.json
# Optionnel cinquième argument = politique d'exceptions approuvée externe
```
Modèle GitHub Actions dans `integrations/ci43/github-actions.example.yml` à adapter et activer dans le dépôt; non exécuté sur GitHub ici. CI ne garantit pas sa propre intégrité si les fichiers et checks ne sont pas protégés. Toujours exécuter les gates existants, tests projets et runtime.

## Light / Dark / System et preuve de rendu
Le CSS généré comporte des sélecteurs Light/Dark explicites et une préférence système par media query. `integrations/theme43/theme-controller.js` est une implémentation web de référence (optionnelle) pour la sélection, changement OS, stockage si disponible et événement storage. L'intégrer dans le framework réel avec CSP, SSR/hydratation, rendu initial, contrôle accessible. Ce fichier ne constitue pas un composant React ou natif universel. Le test offline Chromium `test_fixture.py` utilise un stockage simulé; vérifier la vraie persistance et le flash au premier rendu en projet.
```bash
python integrations/theme43/test_fixture.py /tmp/fi-theme-demo
```

Pour le runtime, adapter `fixtures/tokens43/runtime-spec.example.json` aux vraies routes/états/probes et joindre le plan parent V4.1; chaque cas doit posséder les deux modes à contextes identiques. `theme-map.example.json` mappe les probes calculées aux tokens (mettre à jour le `token_contract_id` depuis `contract` après approbation). Ce sont des modèles, pas le Storybook ou l'application de l'utilisateur.
```bash
python engine/v43.py theme-plan /tmp/design-contract.json /tmp/spec.json /tmp/theme-map.json
python engine/v42.py capture /chemin/projet /tmp/spec.json /tmp/fi-after \
  --origin http://127.0.0.1:3000 --font-environment approved-font-env --authorize-test
python engine/v43.py theme-runtime /chemin/projet /tmp/design-contract.json /tmp/spec.json /tmp/theme-map.json /tmp/fi-after
```
Le moteur refuse les fixtures et vérifie les valeurs RGB opaques réellement relevées par V4.2, selon le mode et la liaison approuvée. Le contrôle CSS statique ne prouve pas qu'un fichier est chargé au runtime. Pour les composants partagés, construire le Storybook réellement, fournir son index et la liste des stories requises; l'index et le plan ne constituent pas une preuve d'exécution.
```bash
python engine/v43.py storybook-matrix /chemin/storybook-static/index.json /tmp/required-stories.json /tmp/story-spec.json
# Capturer réellement les stories avec V4.2 et theme-runtime sur le serveur Storybook autorisé, tester les interactions/a11y.
```
Évaluation combinée (V4.1 + V4.2 + V4.3) pour rendu web; lire aussi README-v4.2 pour avant/après, contrat, rapport, preuve, critique et limites:
```bash
python engine/v43.py assess /chemin/projet /tmp/design-contract.json /tmp/spec.json /tmp/theme-map.json \
  /tmp/fi-after /tmp/fi41-plan.json /tmp/fi41-report.json /tmp/evidence \
  --node-path "$FI_TYPESCRIPT_NODE_PATH"
```
`V43_CHECKS_PASS` indique seulement les contrôles structurés, statiques et d'observation déclarés. Le contrôle Storybook, accessibilité, vérification de préférences, native et release restent séparés quand requis. Ne pas revendiquer une indépendance de revue inexistante.

## Couverture et limites
| Couche | État |
|---|---|
| Alias, types, parité, core roles, contraste sRGB opaque | Implémentés, testés |
| CSS généré, noms existants, classes mappées, font-face contrôlé | Implémentés, testés (métadonnées, pas qualité de police) |
| CSS et JS/TS/JSX/TSX AST, HTML/SVG basique | Implémentés dans un sous-ensemble, testés |
| Vue/Svelte/SCSS/LESS et native Swift/Kotlin/Dart | Détection partielle de candidats, bloque en UNVERIFIED si non analysé |
| Tailwind / CSS-in-JS dynamiques, graph de dépendances complet | Pas de compilation/résolution complète; règles restrictives et UNVERIFIED |
| Thème système et changement explicite | Chromium fixture testé, stockage simulé |
| Paire de contextes et mapping de couleurs | Moteur et contrats testés; aucune application réelle exécutée |
| CI | Script gate testé localement; exemple workflow non exécuté sur GitHub |
| Storybook réel | Contrat index/matrice testé, pas de serveur Storybook démarré |
| App native, Figma synchronisation, agent benchmark | Non testés / non intégrés automatiquement |

Le scanner est volontairement conservateur : des valeurs structurelles ou des styles dynamiques légitimes peuvent nécessiter un adaptateur vérifié; ne pas contourner en renommant les fichiers, excluant des dossiers, ou en ajoutant des exemptions globales. La couverture n'est pas universelle; elle ne prouve pas l'absence de valeurs cachées via un runtime, une bibliothèque externe, un code généré, un autre langage ou un chemin non scanné. Aucun contrôle ne remplace revue indépendante et tests réels. Lire le contrat pour les restrictions et le protocole de migration.

## Activation des agents
> Utilise Frontend Intelligence V4.3 et frontend-orchestrator. Comprends le projet, conserve l'identité, les exigences V4.1/V4.2 et la qualité UI/UX. Pour tout travail UI, applique Token-First/Theme-Agnostic : centralise chaque décision graphique réutilisable, réutilise tokens sémantiques avant création, interdiction des valeurs arbitraires, y compris fallbacks et utilitaires. Vérifie parité Light/Dark, mode System, contraste, tous états, préférences et responsive/natif. Gèle et fais approuver le contrat, exécute check et contrôles framework, observe le rendu réel dans les deux modes et vérifie Storybook quand applicable. Ne prétends pas avoir vérifié une expression dynamique ou plateforme non prise en charge. Ne modifie pas les gates pour les faire réussir. Rapport des preuves et risques, corrections bornées, aucune validation finale si un contrôle obligatoire échoue ou manque. Commence en lecture seule.

[SOURCES.md](SOURCES.md) · [CHANGELOG.md](CHANGELOG.md) · [Contrat](contracts/token-integrity.md) · [Résultats de validation](validation/v4.3/summary.json)
