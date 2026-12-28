# Repères tirés des deux guides Wikipédia

Consultés le 28 décembre 2026. Les signes proviennent d’observations sur Wikipédia, surtout en anglais. Le format, le registre et l’époque changent leur valeur. Pour les appliquer au frontend, comparer au contexte du produit et à la langue du passage.

## Signes à examiner

| Famille | Observations | Vérification frontend |
|---|---|---|
| Communication de chatbot | Offre d’aide en fin de texte, commentaire destiné au demandeur, mention d’un prompt, consigne d’édition ou espace réservé oublié. | Comparer au contexte livré. Une transcription ou une interface conversationnelle peut contenir ces formes volontairement. |
| Références | Lien cassé, source décalée, identifiant incohérent, citation qui ne soutient pas l’affirmation, paramètre associé à un assistant. | Vérifier le document et sa relation précise avec l’affirmation. Un lien partagé via un assistant renseigne sur le lien, et la provenance du texte demande une preuve propre. |
| Contenu | Importance disproportionnée, commentaire superficiel, attribution à des experts non identifiés, conclusion générique sur les défis à venir. | Rattacher chaque affirmation importante à une spécification, un test, une source éditoriale ou un résultat réel. |
| Forme | Parallélismes répétés, séries de trois, densité de tournures stéréotypées, balisage inattendu ou changement brusque de registre. | Chercher des occurrences dans plusieurs passages et comparer au guide de ton, au gabarit et aux versions connues. Une bonne grammaire, un mot isolé ou la ponctuation courante n’établissent rien. |

[Wikipedia — Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)

## Vérification et correction

Partir du passage modifié, vérifier en priorité les affirmations qui accompagnent des indices et retracer leur première apparition. Distinguer les indices de style, la justesse du contenu et la preuve de provenance. Recouper les déclarations, les révisions et les sources accessibles. Les textes courts ou mêlant plusieurs contributions se prêtent mal à une attribution. Échanger sur le passage et sa provenance, puis faire restaurer une version vérifiée ou faire reprendre le passage à partir de faits contrôlés.

[Wikipedia — WikiProject AI Cleanup, Guide and resources](https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup/Guide_and_resources)

## Cas de décision

- Une aide publiée contient une invitation typique de chatbot. Une trace autorisée montre la même sortie, puis son insertion dans la version examinée. `FAIL`.
- Une FAQ reprend trois formulations vagues et cite une page qui ne soutient pas une affirmation. L’origine du passage reste inconnue. `UNVERIFIED` et signalement éditorial de l’affirmation.
- Un lien d’aide contient un marqueur de suivi associé à un assistant. Le libellé lui-même provient d’un catalogue dont la version et l’origine humaine sont documentées, et la revue ne trouve aucune preuve contraire sur le texte. `PASS` pour ce libellé.
- Le seul élément fourni est un bouton « Continuer ». Demander le catalogue ou la provenance éditoriale. `UNVERIFIED` jusqu’à vérification.
