# Bilan d’intégration des pratiques UI · 13 décembre 2026

## Diagnostic avant modification

| Situation | Constat reproductible | Décision |
|---|---|---|
| Couvert | Les contrats de tokens, d’observation et de revue distinguaient déjà rôles, thèmes, preuves et revue indépendante. | Conserver ces gates. Le registre ne les remplace pas. |
| Partiel | La référence Atlassian du skill de système se concentrait sur l’écriture. Les critères visuels restaient génériques pour une sélection asynchrone ou un déplacement. | Associer les pratiques aux tâches, aux agents et à des essais observables. |
| Absent | Un plan ne distinguait pas sélection, saisie, retour, navigation, mouvement, déplacement et assistance IA. Un justificatif de gate pouvait rester muet sur les choix individuels. | Ajouter sept déclencheurs, les décisions dans le plan et les preuves individuelles dans le rapport courant. |
| Tension | Un guide de composants recommande ses propres contrôles. Un service public peut préférer des options visibles. Les pratiques web ne prescrivent pas les dimensions natives. | Comparer les solutions à tâche égale. Limiter les critères web à leur plateforme. Garder les obligations d’accessibilité indépendantes des préférences. |
| À consolider | Une préférence de densité pouvait être présentée comme une obligation. Une exclusion pouvait être confondue avec un résultat positif. | Distinguer quatre niveaux, refuser le veto esthétique et séparer les exclusions dans les comptes. |

## Sources et limites de transfert

Lecture de guides publics, sans reproduction de composants ni d’actifs. Les sources directes figurent sur chaque ligne du [registre](ui-practices.md). Les règles de routage, la typologie et le protocole de preuve sont des décisions propres à cet outil.

- [Atlassian Tokens](https://atlassian.design/components/tokens/all-tokens) et [DTCG](https://www.designtokens.org/tr/2025.10/format/) éclairent respectivement les rôles et le format d’échange. Les deux ne déterminent pas la palette ni le vocabulaire du produit.
- [Select chez Atlassian](https://atlassian.design/components/select/usage), [GOV.UK](https://design-system.service.gov.uk/components/select/) et [Carbon](https://carbondesignsystem.com/components/dropdown/usage/) servent à distinguer choix visible, menu natif, filtrage et multisélection. La quantité seule ne suffit pas à décider. Pour une saisie composite web, vérifier [combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) et [listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/) puis exercer le clavier et la lecture assistée.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) fournit les critères web cités. Les [conventions Android](https://developer.android.com/guide/topics/ui/accessibility/apps) illustrent la nécessité d’une vérification native indépendante. Aucune équivalence automatique entre pixels CSS et unités natives.
- [Grille](https://atlassian.design/foundations/grid), [propriétés logiques](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_logical_properties_and_values), [mouvement](https://atlassian.design/components/motion/accessibility/code) et [déplacement accessible](https://atlassian.design/components/pragmatic-drag-and-drop/accessibility-guidelines) guident les essais en conteneur, en lecture inversée, après bascule de préférence et sans glisser.
- [Messages](https://atlassian.design/foundations/content/designing-messages) et [erreurs de formulaire](https://design-system.service.gov.uk/components/error-summary/) inspirent les scénarios de reprise. [Storybook](https://storybook.js.org/docs/writing-stories) apporte les exemples isolés qui restent à vérifier dans le produit. [Cycle de vie](https://atlassian.design/release-phases) guide le traitement des API expérimentales et en retrait.

## Périmètre modifié

- [88 décisions](ui-practices.md) avec contexte, action, contre-exemple, raison, limite, vérification, source, niveau et responsabilité. Les familles couvrent les tokens, la hiérarchie, la géométrie, l’adaptation, les actions, le statut, les formulaires, la sélection, la navigation, les tableaux, le déplacement, les retours, la rédaction, l’IA, l’accessibilité, le mobile, les composants et la gouvernance.
- Les propriétaires des lignes sont désignés dans le registre. L’orchestrateur et la revue indépendante assurent la coordination et la contestation. Les profils de performance ne changent pas. Les mandats sont synchronisés dans les adaptateurs Codex et Claude. Aucun agent ni skill additionnel.
- [Contrat](../contracts/ui-practices.md), [routage](../engine/routing.py), [politique](../engine/policy.json), [lecture et validation](../engine/practices.py) et [workflow](../engine/workflow.py). Le plan conserve la décision complète. Le rapport cite les preuves. Toute politique modifiée impose un nouveau plan.
- [Tests de pratiques](../engine/test_practices.py) et ajustement des rapports synthétiques dans les tests existants. Pour obtenir le détail exact des fichiers d’un commit, lancer `git show --stat <commit>`.

## Vérification et limites

Depuis le checkout externe, utiliser l’environnement de validation indiqué dans le README. Exécuter `python -m unittest discover -s engine -v` et `python tooling/sync_adapters.py --check`. Dans un projet d’essai, comparer un plan sans interface, un plan de sélection web et un plan natif. Générer les brouillons, vérifier que les décisions attendues restent non vérifiées et que le retrait d’une ligne invalide le rapport.

Les résultats portent sur le contrat et l’intégrité des références. Le choix des tags demande l’inspection réelle de la tâche. Les cas synthétiques ne démontrent ni la qualité des interventions d’un agent sur un produit ni une conformité globale. Les exclusions, l’authenticité des preuves, les plateformes natives et les exceptions normatives exigent une revue humaine. Le catalogue peut évoluer lorsque les références changent.

## Responsabilités et preuves de la révision

Les décisions comprennent six critères web normatifs, 41 bonnes pratiques, 39 recommandations contextuelles et deux préférences. Les identifiants sont propres à ce registre, à citer avec le préfixe `FI/` en présence de conventions locales. Les thèmes couverts par la même personne peuvent donner lieu à un seul mandat.

| Agent dans `agents/` | Skills enrichis dans `skills/` | Responsabilité |
|---|---|---|
| frontend-orchestrator | frontend-orchestrator | Cadrage, déclencheurs, arbitrage et synthèse |
| design-system-architect | design-system-intelligence, design-system, storybook | TOK, GOV, catalogue et cycle de vie |
| component-architect | component-architecture | ACT, OBJ et contrat SEL |
| visual-design-lead | visual-design, data-visualization, motion-design | VIS pour composition, données et transitions |
| web-responsive-specialist | responsive-web | VIS pour conteneurs et sens de lecture |
| accessibility-specialist | accessibility | ACC et sélection assistée |
| experience-lead | product-ux, ux-content-i18n | FOR, NAV, RET, TXT et IA |
| mobile-platform-specialist | mobile-platform | MOB et preuves natives |
| frontend-architect | frontend-architecture | DAT, état et manipulation de données |
| frontend-quality-engineer | frontend-testing | QA et limites de couverture |
| independent-ui-reviewer | visual-ux-audit | Contre-vérification des preuves et des exclusions |

**Essai du 13 décembre 2026.** Les 241 tests initiaux et les 20 nouveaux tests structurels passent avec Python 3.11, TypeScript et les bibliothèques visuelles facultatives. Les 24 adaptateurs ont été vérifiés après synchronisation. Les fixtures de tokens ont produit STATIC_PASS pour le cas valide et FAIL pour le cas volontairement invalide. Sur fixture, la combinaison web de l’exemple du README sélectionne 57 décisions, un plan natif de conception avec `forms selection` en sélectionne 26 et un audit web de sécurité seul zéro. Les tags diffèrent, ces chiffres servent uniquement à reproduire le routage. Le brouillon sans preuve reste UNVERIFIED dans les deux commandes de validation. Ces essais n’exécutent ni les agents hébergés ni un écran natif.

## Complément du 15 décembre 2026 · Utilité du texte et composition

Documentation consultée pour TXT-04 et VIS-20. Les scénarios ci-dessous servent à la revue et ne constituent pas une mesure d’utilisabilité.

- Les [indications de saisie](https://design-system.service.gov.uk/patterns/question-pages/) et les [détails à la demande](https://design-system.service.gov.uk/components/details/) de GOV.UK distinguent les précisions utiles à la plupart des personnes de l’aide occasionnelle. Tester le retrait d’une phrase redondante et le maintien d’une conséquence non déductible. Ne pas masquer les prérequis nécessaires à la décision.
- La [mise en page GOV.UK](https://design-system.service.gov.uk/styles/layout/) et le [réagencement web du W3C](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) motivent l’examen de la largeur disponible. Comparer une barre de commandes avec et sans compteur au changement de largeur. La hiérarchie visuelle et l’alignement relèvent ici de bonnes pratiques. Aucune hauteur universelle ne découle du critère de réagencement, et les 320 px CSS ne fixent pas une dimension native.
