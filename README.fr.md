# Data Points

Que cherchent les gens quand ils ont besoin d'aide ? Que vivent-ils, et qu'est-ce qui les débloque ?

[Data Points](https://www.bayesimpact.org/fr/datapoints) y répond avec des données, un pays et une année à la fois. Ce dépôt contient ce qu'il y a derrière les histoires : les chiffres, les notebooks qui les recalculent et la méthode.

*[Read in English](README.md)*

## Éditions

| Pays | Année | Page | Notebooks | Données | Méthode |
|---|---|---|---|---|---|
| [France](france) | [2026](france/2026) | [Une année de solidarité](https://www.bayesimpact.org/datapoints/france/2026) | [notebooks](france/2026/notebooks) | [CSV](france/2026/data) | [méthode](france/2026/METHODE.md) |
| [Royaume-Uni](uk) | [2026](uk/2026) | [Une année à attendre](https://www.bayesimpact.org/datapoints/uk/2026), en anglais | [notebooks](uk/2026/notebooks) | [CSV](uk/2026/data) | [méthode](uk/2026/METHOD.md) |

La France ouvre la série. La structure est prévue pour accueillir d'autres pays.

## Pourquoi nous le faisons

[Bayes Impact](https://www.bayesimpact.org) est une ONG technologique. Nous mettons l'IA au service des personnes qui ont besoin d'aide et de celles qui les accompagnent, avec les services publics et les acteurs de terrain.

« Où manger ce soir ? » « Pourquoi mon allocation s'est arrêtée ? » Ces questions disent ce qu'aucun organigramme ne montre : le besoin, avec les mots de la personne, au moment où il se présente.

Ces signaux existent. Ils sont dispersés entre des annuaires, des plateformes de témoignages, des groupes d'entraide et des enquêtes. On les lit rarement ensemble. Pour nous, une IA qui aide les gens doit commencer par là. Il faut :

1. **Savoir ce que les gens demandent vraiment.** Leurs questions reprennent rarement les mots de l'administration.
2. **Savoir où ça bloque.** Une réponse claire sert peu quand c'est le dossier qui est arrêté.
3. **Savoir quand il faut quelqu'un.** Souvent, ce qui aide est une personne à l'accueil, au téléphone ou dans une association.
4. **Accepter d'être vérifié.** Un chiffre sur la vie des gens doit venir avec sa source, son calcul et ses limites.

## Un besoin, plusieurs catégories

Une personne perd son emploi. Pour elle, c'est une seule situation. Pour les services, c'est une inscription, une demande d'allocation, un dossier de logement et une couverture santé, avec chacun son vocabulaire.

Chaque source a aussi ses propres catégories. Pour les lire ensemble, il faut un vocabulaire commun et simple : une petite ontologie. La nôtre part du **besoin**. Elle y relie ce que les gens cherchent, ce qu'ils racontent et ce qui les a aidés.

```mermaid
flowchart LR
  P([Une personne]) -->|a| B[Besoin]
  B -->|se voit dans| S[Signal<br/>recherche, témoignage, message, réponse]
  S -->|passe par| C[Canal]
  S -->|décrit| O[Obstacle]
  O -->|levé par| A[Aide]
  A -->|mène à| I[Issue]
```

Les définitions, nos choix et ce qu'ils laissent de côté sont dans [ontology](ontology/README.md), en anglais.

## Comment c'est rangé

Ce qui est commun est à la racine. Ce qui est propre à un pays reste dans son dossier, puis dans un dossier par année, car les sources changent d'un pays à l'autre.

```
datapoints/            la librairie, la même pour tous les pays
ontology/              le vocabulaire commun et la liste des besoins
france/                un dossier par pays : ses sources et leur fonctionnement
  2026/                un dossier par année
    data/              les totaux, en CSV
    notebooks/         une question par notebook
    views/             les graphiques produits, en SVG
    scripts/           les comptages refaits depuis un export public
    METHODE.md         d'où viennent les données, comment les lire
    datapackage.json   chaque fichier et chaque colonne, décrits
tests/                 les calculs, et des chiffres clés de la page
```

Ce dépôt contient des totaux et une table avec une ligne par page web publique, sans son site, son adresse ni sa commune. Il ne contient ni témoignage, ni message, ni donnée personnelle.

## Relancer les calculs

Il faut [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/bayesimpact/datapoints.git
cd datapoints
uv run jupyter lab france/2026/notebooks
```

`uv run pytest` vérifie la librairie, la structure de chaque édition et des chiffres clés affichés sur la page.

Dans le dossier d’un pays, les fichiers Markdown propres à ce pays peuvent porter un nom dans sa langue. Le fichier d’accueil reste `README.md`. Pour ajouter un pays ou une année, suivez les étapes du [README anglais](README.md#add-a-country-or-a-year).

Une erreur, une meilleure source, un pays à proposer ? [Ouvrez une issue](https://github.com/bayesimpact/datapoints/issues).

## Licence

Le code, les notebooks et l'ontologie sont sous [licence MIT](LICENSE). Les chiffres de `data/` viennent des sources listées dans le `sources.csv` de chaque édition et restent soumis à leurs conditions. La colonne `licence` les indique pour chaque source. Ceux de Démarche Numérique viennent de son catalogue ouvert, sous licence [ODC-BY](https://opendatacommons.org/licenses/by/1-0/), et de ses statistiques publiques.
