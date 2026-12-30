# Data Points

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

**Chaque point de donnée est une histoire humaine.**

[Data Points](https://www.bayesimpact.org/datapoints) raconte ce que vivent les personnes qui cherchent de l’aide. Ce qu’elles cherchent, ce qui les bloque et ce qui les aide à avancer.

## À propos de Bayes Impact

[Bayes Impact](https://www.bayesimpact.org/fr/) est une association technologique qui construit de l’IA pour les personnes qui ont besoin d’aide et celles qui les accompagnent. [Bayes Platform](https://www.bayesimpact.org/fr/platform/) aide les institutions publiques et les associations à construire leurs propres assistants.

## Notre démarche

- **Raconter le terrain** : réunir les traces d’usage, les données publiques et la recherche.
- **Des éditions par pays et par année** : explorer les besoins, les obstacles et les solutions dans leur contexte.
- **Une recherche ouverte** : partager les chiffres, le code, les sources et leurs limites.

## Éditions

| Pays | Année | Lire | Explorer |
|---|---|---|---|
| France | 2026 | [Une année de solidarité](https://www.bayesimpact.org/datapoints/france/2026) | [Données, notebooks et méthode](france/2026) |
| Royaume-Uni | 2026 | [A year of waiting](https://www.bayesimpact.org/datapoints/uk/2026) | [Données, notebooks et méthode](uk/2026) |

## Méthodologie et sources

[Civic Ontology](https://www.bayesimpact.org/fr/research/#civic-ontology) explore comment rendre l’information publique compréhensible et utilisable par l’IA. [Le code et les exemples sur GitHub](https://github.com/bayesimpact/civic-ontology-toolkit) montrent comment relier chaque information à sa source et repérer ce qui doit être revu quand elle change.

- [Méthode commune](methodology/README.md) et [ontologie](ontology/README.md)
- [Catalogue des sources](methodology/source-catalog.csv) et [droits et attribution](methodology/SOURCES.md)
- [Registre des chiffres, France 2026](france/2026/EVIDENCE.md)

## Démarrer

Python 3.11+ et [uv](https://docs.astral.sh/uv/) sont nécessaires.

```bash
git clone https://github.com/bayesimpact/datapoints.git
cd datapoints
uv sync --locked
uv run --locked pytest
uv run --locked jupyter lab
```

La [structure du dépôt](methodology/README.md) associe une méthode, une ontologie et du code communs à des éditions organisées par pays et par année.

## Contribuer

Corrections, nouvelles sources, notebooks et nouvelles éditions sont les bienvenus. Voir [Contribuer](CONTRIBUTING.md).

## Licence

Le code et les notebooks sont sous [licence MIT](LICENSE). Les données restent soumises aux conditions de chaque source. Toutes les données sous-jacentes ne sont pas redistribuables ou reconstructibles indépendamment.

## Citation et crédits

Data Points est développé et publié par Bayes Impact. Lorsque vous réutilisez nos travaux, citez l’édition concernée et ses sources. Voir [CITATION.cff](CITATION.cff).

Le développement et les travaux de recherche bénéficient de l’assistance d’outils d’IA, dont Claude et Codex. Bayes Impact assume la responsabilité des travaux publiés. L’historique Git retrace les contributions individuelles.

*[Read in English](README.md)*
