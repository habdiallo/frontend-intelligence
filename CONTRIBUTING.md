# Politique d'évolution — Latest Only

Frontend Intelligence est un outil externe, pas une bibliothèque publique dont chaque ancienne API doit rester compatible. Le commit actif est la source de vérité. Les applications créées ou auditées restent autonomes; leur propre politique de compatibilité et de migration reste à respecter.

- Faire évoluer les modules par responsabilité et remplacer les implémentations devenues obsolètes. Pas de fichier moteur nommé par version, de CLI de compatibilité, de fallback sur une ancienne politique, ni de nouvelle couche qui appelle une version précédente pour chaque gate.
- Conserver les fonctionnalités utiles et les exigences critiques. Quand une implémentation change, reporter les tests pertinents sur le contrat courant; supprimer uniquement les tests portant sur un comportement abandonné ou redondant, expliquer la décision et ajouter les cas de régression observés.
- Un seul plan courant, un seul rapport de mission; contrats spécialisés par domaine. Les changements de schéma incompatibles sont permis; rejeter les anciennes données avec une erreur explicite. Replanifier et revalider avec le commit actif, garder les anciennes preuves avec leur commit d'origine. Ne jamais les promouvoir en preuves actuelles.
- `VERSION` et changelog servent à tracer les releases; historique, comparaison des commits et rollback par Git. Ne pas recopier les anciens README et résultats de validation dans les instructions maintenues. Les comparaisons comportementales peuvent utiliser des checkouts Git distincts, sans maintenir plusieurs moteurs dans main.
- Corriger une limitation dans le module et la source canonique concernés. Vérifier les points d'entrée, docs, fixtures, contrats et adaptateurs générés dans le même changement. Regénérer les adaptateurs à partir de `agents/` via `python tooling/sync_adapters.py`; vérifier avec `--check`. Ne pas éditer uniquement une copie générée.
- Avant de modifier un critère d'audit ou de conception, consulter les pages actuelles de références pertinentes (voir `knowledge/design-excellence/reference-products.md`), noter date, pages et limites de transfert, puis vérifier que la règle répond au défaut observé. Les références inspirent la décision et ne remplacent pas les preuves du produit cible.
- Un nouveau skill doit avoir un domaine distinct et un déclencheur précis. Éviter la multiplication de rôles et les protocoles redondants. Mesurer activation, qualité, coût et limites par essais reproductibles. Ne pas intégrer les secrets, marques, code ou preuves confidentielles d'un client dans ce dépôt public.
- Préparer les changements significatifs sur une branche, tester et examiner le diff avant fusion. Ne pas réécrire l'historique. Ne jamais affaiblir les contrôles pour faire passer une implémentation. Utiliser des outils de validation réels; exposer explicitement les capacités non vérifiées et ne pas annoncer un benchmark non exécuté.

## Critères d'acceptation d'une évolution

1. Pas d'entrée obsolète dans le code actif; un seul chemin de validation de la tâche.
2. Contrats, documentation, tests, exemples et CLI cohérents; refus des anciens formats si remplacés.
3. Non-régression sur sécurité, accessibilité, intégrité des preuves, tokens, thèmes et rendu selon impact; test ciblé du défaut corrigé.
4. Preuves d'exécution liées au commit et à l'environnement; résultats non vérifiés distincts des échecs.
5. L'outil reste externe à tout produit client; aucune dépendance obligatoire au runtime ou au build des projets générés.
