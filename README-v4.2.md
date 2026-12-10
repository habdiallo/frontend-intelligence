# Frontend Intelligence 4.2 — Visual Engineering & Experience Assurance

**Version 4.2.0.** 12 agents, 31 Skills, 8 références Design Systems, 6 profils produit. Toutes les capacités V4.1 sont conservées. La V4.2 ajoute la boucle de validation du rendu réel, des tests de parcours, des comparaisons avant/après, des contrats de cohérence entre écrans et un benchmark apparié. Elle ne prétend pas produire une interface parfaite par décret. Pas de nouveau style obligatoire, pas de nouveau rôle concurrent, pas de dépendance à un framework frontend.

## Démarrage

1. Extraire l'archive entière dans un dossier stable accessible à l'agent, de préférence hors du projet à auditer. Conserver `engine/`, `skills/`, `knowledge/`, `contracts/`, etc. ensemble. Fusionner les instructions d'`AGENTS.md` avec les instructions existantes (ne pas les écraser). Pour Codex copier les 31 répertoires de Skills dans `.agents/skills/`, pour Claude Code dans `.claude/skills/`, selon la version installée. Les adaptateurs exemples des 12 agents dans `adapters/` sont facultatifs, vérifier les droits et la compatibilité dans l'hôte. Ne pas déclarer de délégation/indépendance si non supportée. Consulter [README V4.1](README-v4.1.md) pour les prérequis, commandes et capacités conservées.
2. Depuis le dossier extrait (Python 3.10+ recommandé; testé avec la version de `validation/v4.2/summary.json`):

```sh
python -m unittest discover -s engine
python engine/v4.py scan /chemin/projet
```

3. Pour les captures et comparaisons, installer **facultativement**, dans un environnement virtuel isolé et après autorisation, les versions testées ci-dessous. Le package ne lance aucune installation. Les tests d'images sont ignorés sans Pillow/NumPy. Les moteurs V4.1 et le benchmark peuvent fonctionner sans navigateur.

```sh
python -m venv .venv
# activer .venv (Windows ou Unix selon environnement)
python -m pip install -r requirements-visual.txt
python -m playwright install chromium
```

Alternativement utiliser `--executable /chemin/chromium` avec un Chromium déjà disponible et compatible. Les versions épinglées sont celles testées, pas des versions garanties les plus récentes. Ne pas contourner les restrictions réseau/sandbox d'un environnement d'exécution. En cas de blocage, déclarer UNVERIFIED.

## Workflow recommandé : création / refonte / évolution visuelle

1. Comprendre les besoins réels, la marque, le métier et l'existant. Pour nouvelle expérience importante : brief V4.1, deux alternatives structurelles, critères d'acceptation, évaluation et choix avant JSX/CSS. Conserver 25 signaux anti-génériques contextuels, pas d'interdiction systématique de cartes, couleur ou police.
2. Établir plan V4.1 et contrat visuel V4.2, garder les fichiers hors du projet et figer avant les changements. Pour une refonte utiliser une référence avant modification; pour une création, comparer concepts avant rendu. Un changement simple ne mobilise pas tous les experts.
3. Observer les écrans et états réellement rendus dans le serveur de développement autorisé. Exécuter actions/asserter résultats; examiner les contextes, préférences et rôles sémantiques cohérents. Vérifier Storybook construit pour les composants concernés.
4. Comparer les captures, faire examiner les images originales et les écarts par un reviewer compétent (IA multimodale ou humain) et appliquer la V4.1 Definition of Excellence. Aucune note automatique de beauté. Ne jamais approuver une baseline automatiquement; ne pas affaiblir les tests. Les petits écarts critiques restent à revoir.
5. Corriger dans le scope (deux cycles par défaut), retester. Vérifier les preuves et les rapports V4.1/V4.2. Exécuter les contrôles complémentaires réels (accessibilité, performances, E2E, natifs). Escalader défauts majeurs, limites et décisions irréversibles.

### Exemple de plan et capture réelle

```sh
python engine/v41.py plan /chemin/projet --mode implement --platform web --risk M --design-scope flow visual > /tmp/fi41-plan.json
```

Créer `/tmp/fi42-spec.json` à partir de `fixtures/visual42/runtime-spec.json`. Remplacer les routes, locators, étapes, contextes, attentes et préférences par les **besoins réels** du projet, et mettre `parent_plan_id` à l'ID du plan V4.1. Ajouter des assertions utilisateur après toute action et des contrats de cohérence pour les rôles qui doivent être identiques. Utiliser un serveur local de test déjà démarré et isolé, données fictives. Pas d'utilisation en production, sur compte réel ou URL externe. Aucun démarrage de serveur/installation automatique par le runner. Consulter le [contrat](contracts/visual-engineering.md).

```sh
python engine/v42.py plan /tmp/fi42-spec.json
python engine/v42.py capture /chemin/projet /tmp/fi42-spec.json /tmp/fi42-before --origin http://127.0.0.1:3000 --font-environment environnement-fixture-r1 --authorize-test
# Implémentation autorisée dans le périmètre, mêmes données, navigateur, fonts et spec
python engine/v42.py capture /chemin/projet /tmp/fi42-spec.json /tmp/fi42-after --origin http://127.0.0.1:3000 --font-environment environnement-fixture-r1 --authorize-test
python engine/v42.py compare /tmp/fi42-spec.json /tmp/fi42-before /tmp/fi42-after /tmp/fi42-diff
python engine/v42.py packet /tmp/fi42-spec.json /tmp/fi42-after /tmp/fi42-review --before /tmp/fi42-before
python engine/v42.py verify /chemin/projet /tmp/fi42-spec.json /tmp/fi42-after
```

Les répertoires de sortie doivent être nouveaux. Les captures sont des PNG viewport, non la page entière, avec rendu de contrôle répété. Le rapport contient dimensions, overflow, erreurs, états, assertions et mesures CSS explicites. Le paquet `packet` fournit les images pleine résolution et des planches avant/après/diff; ouvrir les images pour une vraie critique, utiliser `templates/visual-review-v42.md` et `contracts/design-excellence.md`. Les contrôles sont bornés aux contextes déclarés. Le runner n'envoie pas de données à un modèle externe. Les screenshots peuvent contenir des données sensibles; vérifier avant partage.

Pour intégrer les preuves de rendu à V4.1 :

```sh
python engine/v42.py evidence /tmp/fi42-spec.json /tmp/fi42-after > /tmp/fi42-evidence-refs.json
python engine/v41.py draft /chemin/projet /tmp/fi41-plan.json --builder frontend-agent > /tmp/fi41-report.json
# Remplir rapport V4.1, assertions, critique, gates et références réelles; respecter evidence-root.
python engine/v41.py validate /chemin/projet /tmp/fi41-plan.json /tmp/fi41-report.json --evidence-root /tmp/fi42-after
python engine/v42.py assess /chemin/projet /tmp/fi42-spec.json /tmp/fi42-after /tmp/fi41-plan.json /tmp/fi41-report.json /tmp/fi42-after
```

`evidence` refuse les fixtures HTML autonomes. `assess` ne dispense pas de la revue visuelle avant/après, des tests natifs, d'accessibilité, de l'approbation des écarts et de QA indépendante. Le verdict combiné ne prouve ni le rendu de la bonne version déployée ni la qualité finale. L'empreinte projet héritée est heuristique; conserver l'identifiant de build/commit réel.

### Démonstration reproductible (sans serveur)

Exécuter depuis le package extrait avec dépendances et Chromium. Les exemples utilisent des données fictives. `mode: fixture` rend les fichiers HTML locaux autonomes via Chromium; aucun serveur n'est contacté. Ce mode démontre les capacités du runner, **pas** un test de l'application de l'utilisateur.

```sh
python engine/v42.py capture fixtures/visual42/before fixtures/visual42/spec.json /tmp/fi-demo-before --font-environment demo-local --authorize-test
python engine/v42.py capture fixtures/visual42/after fixtures/visual42/spec.json /tmp/fi-demo-after --font-environment demo-local --authorize-test
python engine/v42.py compare fixtures/visual42/spec.json /tmp/fi-demo-before /tmp/fi-demo-after /tmp/fi-demo-diff
python engine/v42.py packet fixtures/visual42/spec.json /tmp/fi-demo-after /tmp/fi-demo-review --before /tmp/fi-demo-before
```

Le deuxième `capture` et `compare` doivent retourner un code non nul (`FAIL` attendu). Il y a volontairement un changement du montant d'une facture et une divergence de couleur/radius du bouton primaire sur la page Clients. Les 7 cas de chaque version s'exécutent, dont un filtrage testé via les locators et assertions; 6 contrôles de cohérence échouent sur la version modifiée. Le scénario `failing-flow-spec.json` attend volontairement un résultat faux et doit échouer. Les vrais résultats du navigateur sont inclus dans `validation/v4.2/`. Le test de navigation vers serveur local a été bloqué par `ERR_BLOCKED_BY_ADMINISTRATOR` dans l'environnement de création; la démonstration autonome est distinguée de cet échec, pas une substitution de preuve runtime.

## Commandes supplémentaires

```sh
# Cross-reference check only (export fictif fourni)
python engine/v42.py mapping templates/figma-code-map-v42.json templates/component-registry.json fixtures/visual42/mapping-story-index.json
# Benchmark: modèle volontairement incomplet, résultat UNVERIFIED
python engine/v42.py benchmark evals/v42-protocol-template.json evals/v42-trials-template.json
```

Benchmark : suivre [protocole](evals/v42-protocol.md), 12 tâches × 3 configurations (baseline, V4.1, V4.2) × 3 essais = 108 essais à exécuter sur projets contrôlés. Le moteur analyse les essais fournis, ne lance pas les agents. Comparer résultats, échecs critiques, qualité indépendante, coûts, activation, répétabilité. Ne jamais qualifier V4.2 de statistiquement supérieure sur la seule foi des tests logiciels.

## Architecture et état réel

| Couche | Disponible | Limites |
|---|---|---|
| 12 agents / 31 skills | Conservés et enrichis | Runtime Codex/Claude non testé |
| V4.1 Design Excellence | Conservée | Critique réelle requise |
| V4.2 capture/interaction | Chromium fixture exécuté | Navigation serveur local bloquée ici; Chromium seul; pas d'accessibilité complète |
| Diff PNG / review packet | Implémenté, tests et captures | Analyse visuelle multimodale par reviewer, pas de modèle autonome intégré |
| Cohérence entre pages | CSS calculé des rôles explicitement contractés | Pas d'analyse exhaustive automatique, pas de sémantique inférée |
| Benchmark | Analyse appariée, protocole, templates | Essais d'agents non exécutés |
| Storybook | Contrats V4, routes runtime explicites | Pas de Storybook réel démarré ici |
| Figma / code / Storybook | Intégrité de références hors ligne | Pas de synchronisation live, ni preuve de fidélité |
| Mobile natif | Protocoles existants | Aucun simulateur/appareil exécuté ici |

`validation/v4.2/summary.json` et `unit-tests.txt` documentent les résultats réels, `runtime-attempt/` le blocage, `comparison/` le diff et `review-packet/` les images. Les autres logs historiques sont conservés sans les présenter comme des exécutions nouvelles. Aucun résultat esthétique ni conformité WCAG garanti. `compare` utilise une différence RGB simple, pas une mesure perceptuelle; environnement identique obligatoire. `verify` revalide des artefacts locaux, pas leur provenance. Autoriser uniquement des environnements de test jetables; l'interception réseau ne constitue pas un sandbox.

## Prompt d'activation

> Utilise Frontend Intelligence V4.2 et frontend-orchestrator. Préserve toutes les exigences V4.1 Design Excellence; comprends le métier, les parcours, la marque, l'existant et les plateformes avant de concevoir. Sélectionne uniquement les expertises pertinentes. Pour un parcours important, brief et alternatives; pour une modification visuelle, contrat de contextes et baseline, actions et assertions utilisateur, comparaison et critique indépendante. Inspecte les captures réelles pleine résolution, ne confonds pas les fixtures avec le runtime, ni le responsive web avec le mobile natif. Vérifie la cohérence des rôles, les détails, l'accessibilité et le comportement; justifie les écarts visuels, n'interdis aucun style en soi. Préserve les baselines, ne fabrique pas de preuve, n'assouplis pas les tests, n'annonce pas une validation complète si les outils manquent. Limite les corrections, documente les risques. Commence en lecture seule, sans modifier le projet pendant l'audit.

Voir [sources](SOURCES.md), [changelog](CHANGELOG.md), [contrat visuel](contracts/visual-engineering.md), [référentiel](knowledge/visual-engineering/README.md), [V4.1](README-v4.1.md), [V4.0](README-v4.0.md).
