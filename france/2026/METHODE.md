# Méthode

## Les recherches sur Soliguide

Soliguide est l'annuaire des lieux d'aide de l'association [Solinum](https://solinum.org), notre partenaire. Nous comptons les recherches faites sans connexion.

- Les saisons et les étés sont donnés en part des recherches de la période, ce qui neutralise la hausse générale de l'usage. Les régions, les heures et les mois sont des nombres de recherches.
- Les régions comptent toutes leurs recherches de janvier à novembre 2026. Le total de 3 843 634 recherches va jusqu'au 13 décembre 2026.
- « Alimentation » réunit six catégories : alimentation générale, colis, distributions de repas, épiceries sociales, bons alimentaires et frigos solidaires.
- Une recherche n'est pas une personne. On peut chercher plusieurs fois, ou pour quelqu'un d'autre.
- Un volume dépend de l'outil. Une région où Soliguide est mieux connu enregistre plus de recherches.
- Un lieu peut exister sans être encore dans l'annuaire.
- Les valeurs de moins de 30 recherches ne sont pas publiées.
- Les heures et les étés sont à l'heure de Paris. Les autres mois sont découpés à l'heure universelle. L'écart reste sous 0,5 % d'un mois.
- L'annuaire comptait 30 476 lieux le 13 décembre 2026. Nous n'en publions que des totaux.

### Le robot de Noël

Nous avons lu 5 360 034 recherches faites sans connexion du 1er janvier au 25 décembre 2026. Du 22 au 25 décembre, 1,3 million viennent d'un robot. Nous les écartons des analyses.

Il reste 4 049 683 recherches, le total affiché en haut de la page. C'est la différence entre les 5 360 034 recherches lues et les 1 310 351 que [`data/recherches_robot_noel.csv`](data/recherches_robot_noel.csv) attribue au robot. Cette table commence le 18 décembre et en compte 138 avant le 22.

On le reconnaît à son parcours. Il ouvre la page d'un lieu, lance une recherche à cette adresse, demande les onze grandes familles d'aide puis chaque besoin précis. Il recommence pour environ 11 000 adresses, de jour comme de nuit, toujours en français et sans jamais écrire un mot. Ces étapes suivent les liens affichés sur le site. Nous ne savons pas qui l'a envoyé.

À partir du 22 décembre, nous comptons comme robot les recherches faites sur le site depuis une même adresse, avec au moins 10 besoins différents dans la journée, ou depuis une même commune, avec au moins 15. C'est une estimation. Quelques recherches automatiques peuvent rester du côté des gens, surtout du 23 au 25 décembre. Avant le 22 décembre, les adresses qui dépassent 10 besoins dans la journée pèsent moins de 20 000 recherches en près d'un an. Quelques grandes villes dépassent 15 besoins sans robot. Du 22 au 25 décembre, environ 1 600 recherches de gens ont pu être écartées pour cette raison.

La part de l'alimentation porte sur les recherches où un besoin est choisi. Pour les gens, nous la comptons sur la webapp, que ce robot n'utilise pas.

### Les jours fériés

L'annuaire du 26 décembre 2026 compte 1 756 lieux qui distribuent des repas. 246 indiquent ouvrir les jours fériés, 1 055 indiquent fermer et 455 ne le précisent pas. L'ouverture est celle du lieu. Elle ne garantit pas un repas.

Nous comptons aussi les fiches consultées sur la webapp Soliguide du 1er janvier au 25 décembre 2026, à l'heure de Paris. Une fiche compte si elle propose des repas, même parmi d'autres services. Les samedis sont laissés de côté : la part y est proche de celle du dimanche. Les autres accès à Soliguide ne sont pas dans la table, car des consultations automatiques y sont possibles.

La part monte les jours fériés parce que les autres fiches sont moins consultées. Le 25 décembre ne sort pas du lot : le 1er novembre, la part atteint 40 %.

### Cinq étés

Nous comparons les recherches où un besoin est choisi, du 1er juillet au 30 septembre, de 2022 à 2026. Les autres recherches sont laissées de côté. La part de l'alimentation passe de 28 % à 37 %.

La hausse se retrouve dans 50 des 51 départements qui comptent au moins 300 de ces recherches chaque été. Elle tient aussi sans les trois départements les plus actifs. Le public de Soliguide a beaucoup grandi entre 2025 et 2026, et il a pu changer. Ces données ne disent donc pas pourquoi la part monte.

## Les témoignages de Services Publics +

Nous comptons les 39 629 témoignages publiés du 1er janvier au 25 décembre 2026, dont 2 798 en décembre. Les tables de témoignages suivent cette période, sauf celle par semaine. Elles se recomptent depuis l'[export public](https://www.data.gouv.fr/datasets/liste-des-experiences-partagees-par-les-usagers) avec [`scripts/temoignages.py`](scripts/temoignages.py).

- Le ressenti, les notes et les moyens de contact sont ceux que la personne a choisis.
- La table par moyen de contact ne compte que les récits qui en citent un seul. Le courrier est laissé de côté, faute d'un nombre suffisant.
- Témoigner est un choix. Les personnes qui publient ne représentent pas tous les usagers.
- Le sujet est celui du service que la personne a choisi. Le logement n'a pas de service à lui : nous le repérons par des mots. Un récit peut donc compter dans deux sujets.
- Les situations sont repérées par des mots-clés dans le titre et le texte. Un récit peut être mal rangé ou nous échapper. Il peut aussi évoquer plusieurs situations. Celles de moins de 50 témoignages ne sont pas publiées.
- Les expressions sont cherchées dans le titre et le texte, telles quelles, sans tenir compte des majuscules. Un site en panne regroupe des formules comme « ne fonctionne pas », « indisponible » ou « erreur technique ».
- Les paroles citées sur la page sont reformulées. Certains détails sont modifiés, les prénoms et les âges sont fictifs.
- La table par semaine suit la date d'écriture, du 30 décembre 2024 au 25 décembre 2026. Elle couvre deux ans pour comparer une même période. La dernière semaine s'arrête au 25 décembre. Elle compte aussi des récits publiés après, ce qui explique l'écart avec les autres tables. La déclaration de revenus est repérée par des mots parmi les récits sur les impôts. Le chèque énergie est le service choisi par la personne.
- Les récits sur l'assurance maladie montent en mars 2026, sur tous ses sujets à la fois : 314 la semaine du 9 mars. Nous n'en connaissons pas la cause et la page ne montre pas ce pic.
- L'histoire de Samia vient d'un ensemble plus large, publié entre décembre 2024 et novembre 2026.

### La cyberattaque d'avril

[`data/temoignages_ants_par_semaine.csv`](data/temoignages_ants_par_semaine.csv) compte les récits sur l'ANTS, l'agence des titres sécurisés, du 5 janvier au 31 mai 2026. La table vient de l'export public lu le 28 décembre 2026.

- Un récit compte s'il parle d'un site fermé, inaccessible ou piraté. Des mots repèrent les récits, puis Claude Opus 5.6 écarte ceux qui parlent d'autre chose, comme une ligne de téléphone ou le site d'un autre service. Le même tri sert pour toutes les semaines.
- La semaine du 27 avril en compte 36 sur 112. Les seize semaines d'avant en comptent 38 sur 1 527.
- D'autres récits le disent avec d'autres mots. Ces chiffres sont donc des minimums.
- Personne n'a relu ce tri.
- Le nombre de comptes touchés, 11,67 millions, et les treize jours de fermeture viennent de la [réponse du ministre délégué](https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QOSD727) à l'Assemblée nationale, le 13 mai 2026. Selon lui, aucune pièce justificative ni donnée biométrique n'est concernée.
- Le retour a été progressif. Une personne raconte un site rouvert le 29 avril après-midi, puis de nouveau inaccessible (récit 7348112). La figure montre donc une période, sans date de réouverture.

### Les comptes piratés

La page raconte quatre personnes dont le compte ou l'identité a servi à quelqu'un d'autre. Ce sont des exemples, sans aucun décompte.

- Nous les avons choisis parmi les récits de 2026 qui parlent de piratage, d'usurpation d'identité, d'arnaque ou de fraude. Des mots les repèrent, et beaucoup parlent d'autre chose. Nous ne publions donc pas leur nombre.
- Chaque récit est reformulé et porte un lien vers l'original. Le 28 décembre 2026, deux récits avaient une réponse. Celle de la gendarmerie, du 8 avril, porte la mention « générée par une IA à 100 % et vérifiée par un agent ». L'Anah invite la personne à appeler ses conseillers.
- Aucun des quatre ne parle de l'attaque de l'ANTS. Deux racontent des faits plus anciens. Rien dans nos sources ne relie cette attaque à une fraude.
- Les deux IBAN dessinés sont inventés et trop courts pour exister.

### L'histoire de Dominique

La CAF rappelle que son simulateur ne donne qu'une estimation. L'erreur inverse, un droit annoncé puis refusé, revient plus souvent dans les témoignages.

### Le chèque énergie

Les demandes de chèque étaient ouvertes du 15 octobre 2025 au 28 février 2026, puis depuis le 1er avril 2026. Celles de 2024 fermaient [le 31 décembre 2024](https://www.energie-info.fr/cheque-energie-2024-je-dois-le-demander-avant-la-fin-de-lannee-si-je-ne-lai-pas-recu/), d'où les récits de la première semaine de 2025.

### Les 309 récits où la situation avance

Ils ont été repérés dans l'export du 17 décembre 2026, qui comptait 40 786 témoignages. L'IA nous a aidés à les lire et à les trier, avec un seul motif par récit. Nous avons ensuite regroupé les motifs : le service répond ou corrige (89), quelqu'un aide (91), la personne trouve en réessayant (66), le récit ne le dit pas (63). « Quelqu'un » peut être un agent, un conseiller ou un proche. Ces récits ne permettent pas de mesurer la part de toutes les démarches qui aboutissent.

## Les groupes d'entraide

Un programme a lu 8 484 messages de groupes d'entraide francophones sur Facebook. Il y compte des mots, sans conserver leur texte. L'accès à certains groupes demande une inscription. Nous publions uniquement des totaux, sans nom, ni profil, ni message, ni lien. Nous ne citons pas les groupes. Le dédoublonnage est approximatif.

Depuis le 27 décembre 2026, nous gardons aussi les textes d'un de ces groupes, soit 811 messages, pour les analyser avec l'IA. Ils servent seulement à compter les cinq situations décrites plus bas.

- Chaque texte est chiffré avant d'être enregistré, avec son mois. Nous ne relevons ni l'auteur, ni le lien, ni les photos, ni les commentaires.
- Un programme masque les liens, les courriels, les numéros et les noms qui suivent une civilité. Un nom écrit autrement peut rester. Ces textes restent donc des données personnelles.
- Une fois masqués, ils sont lus par deux modèles : Mistral 5 Flash, de Mistral, et Claude Opus 5.6, d'Anthropic.
- Ils ne sont ni publiés, ni cités.
- Nous les gardons jusqu'à la publication de l'édition 2027, pour comparer les deux années. Nous les effacerons ensuite.

### Les cinq situations

Elles viennent des 811 messages gardés, écrits de décembre 2025 à décembre 2026.

- Claude Opus 5.6 a lu 300 messages et proposé quatorze situations, chacune avec sa définition.
- Mistral 5 Flash a testé chaque situation sur les 811 messages, deux fois. Dix situations comptaient au moins 30 messages.
- Claude Opus 5.6 a ensuite relu 424 messages sans voir ces réponses : les 324 qui entraient dans une de ces dix situations, et 100 où Mistral n'en voyait aucune.
- Un message compte si les trois lectures disent oui. Claude Opus 5.6 confirme 306 cas sur 386, soit 79 %.
- Nous ne publions pas les situations qui restent sous 30 messages. Cinq sont publiées, dans [`data/entraide_situations.csv`](data/entraide_situations.csv).

Un message peut entrer dans plusieurs situations. 185 messages entrent dans au moins une des cinq. Le compte peut en manquer : sur les 100 messages sans situation, Claude Opus 5.6 en voit une dans 2.

Personne n'a relu ces comptes. Ils viennent d'un seul groupe, où l'on écrit surtout quand on a un problème. Ils ne disent pas combien de personnes en France vivent ces situations.

### Les 5 163 messages classés

Les autres messages lus ne sont pas encore classés. Le sujet est celui du groupe où le message est publié. Quatre thèmes sont repérés par des mots :

- **Papier** : pièce, justificatif, document, attestation, courrier, envoi.
- **Joindre** : contact, appel, téléphone, guichet, rendez-vous.
- **Attente** : attente, délai, sans réponse, relance.
- **Blocage** : bloqué, impossible, refus, erreur, « je n'arrive pas ».

Un message peut citer plusieurs thèmes, ou aucun. Un mot peut aussi être employé dans un autre sens. Le nombre de messages par sujet dépend des groupes lus et de leur activité. Il ne dit pas quel sujet compte le plus en France. D'un sujet à l'autre, on peut donc comparer les parts, pas les volumes.

### Les 983 conversations

Nous avons lu 1 156 conversations en décembre 2026 et écarté celles qui étaient interrompues ou hors sujet. Pour les 983 autres, l'IA nous a aidés à noter la difficulté principale, l'aide principale et la suite connue. Nous ne gardons que ces codes et quelques mots-clés, jamais le texte.

- « Plusieurs services » veut dire que la conversation met en jeu au moins deux organismes.
- « Avis contraires » veut dire que des réponses se contredisent.
- « Vécu des autres » veut dire que l'aide principale est le récit de quelqu'un qui est passé par là.
- Pour une preuve à fournir, 43 conversations sur 56 citent plusieurs services, soit 77 %. L'échantillon est petit : l'intervalle de confiance à 95 % va de 64 % à 86 %. Pour le reste, la part est de 35 %.
- Une suite inconnue ne veut pas dire que rien n'a avancé. La personne n'est pas revenue le raconter.

Dans ces tables, les valeurs de moins de 30 messages ou conversations sont laissées vides.

## Les démarches et les événements de la vie

Nous avons relevé 5 604 démarches sur des sites publics en décembre 2026. La liste contient encore des doublons. Nous publions leur nombre par thème, pas la liste. Le thème « Impôts » n'est relié à aucun besoin, car il réunit ce que l'on paie et ce que l'on reçoit. Une démarche précise peut en avoir un.

Les quatre événements de la vie sont des exemples que nous avons composés. Chacun réunit six démarches courantes, le service qui les traite et le besoin auquel elles répondent. Tout le monde n'a pas à les faire toutes, et un service peut changer selon la commune ou le régime.

## Les délais de Démarche Numérique

[Démarche Numérique](https://demarche.numerique.gouv.fr) accueille les formulaires en ligne de nombreux services de l'État et des collectivités. Les impôts, la CAF et l'ANTS ont leurs propres sites. Ces chiffres ne couvrent donc pas toutes les démarches de France.

### Le catalogue

Le [descriptif publié sur data.gouv.fr](https://www.data.gouv.fr/datasets/descriptif-des-demarches-publiees-sur-demarche-numerique-gouv-fr) compte 45 731 formulaires le 26 décembre 2026, dont 13 895 ouverts. Une même démarche a souvent un formulaire par département. Quelques formulaires d'essai restent dans la liste.

- Un formulaire ouvert a une médiane de 17 questions et 3 pièces. Un bloc que l'on peut répéter compte pour une question, mais les pièces qu'il contient sont comptées. Les questions posées sous condition comptent aussi : une personne en voit souvent moins.
- L'année est celle de la date de publication, que le formulaire soit encore ouvert ou non. 2026 s'arrête au 26 décembre. Nous n'avons pas vérifié si cette date change quand un formulaire est rouvert.

### Les durées

Nous avons lu, les 26 et 27 décembre 2026, les statistiques publiques de 12 628 démarches ouvertes. Nous avions écarté environ 1 560 formulaires, surtout internes aux administrations. Ils pèsent 3 % des dossiers. 2 989 démarches ont les trois durées. Les autres n'ont pas de délai récent, ou un délai incomplet.

Une première version portait sur 1 036 démarches prises parmi les 1 200 plus grosses. Sa démarche médiane donnait 9 et 42 jours.

- Une durée va du dépôt à la fin du traitement, pour les dossiers fermés dans les 30 jours précédents. Les dossiers en attente ne comptent pas. Une démarche bloquée peut donc paraître rapide, ou n'avoir aucune durée.
- Démarche Numérique trie les dossiers du plus rapide au plus lent, les coupe en trois tiers et donne le 90e centile de chaque tiers. Nous lisons ces durées comme 3 dossiers sur 10, 6 sur 10 et presque tous (environ 97 %).
- « 13 jours » et « 42 jours » sont des médianes de démarches. Une petite démarche y pèse autant qu'une grosse. Dans un groupe pair, nous prenons la plus basse des deux durées du milieu. Certaines durées reposent sur peu de dossiers.
- La courbe montre cent points. Un point représente une démarche sur cent, placé au délai de ses réponses les plus lentes. Pour 41 démarches sur 100, ce délai dépasse 60 jours. Ce ne sont pas 41 réponses sur 100, ni 41 personnes. Les colonnes couvrent des durées de plus en plus longues.
- Une réponse peut être un accord, un refus ou un classement sans suite.
- Un délai long n'est pas toujours un retard. Certaines démarches suivent un calendrier fixe.

### Les deux récits

La page raconte aussi deux attentes publiées sur Services Publics +, reformulées : [une licence de transport](https://www.plus.transformation.gouv.fr/experiences/7635351_blocage-depuis-5-mois-dun-renouvellement-de-licence-de-transport) et [un titre de séjour](https://www.plus.transformation.gouv.fr/experiences/7270054_absence-de-convocation-pour-renouvellement-de-titre-de-sejour-malgre-relances). Dans le premier, 161 jours séparent le dépôt, le 14 juillet 2026, du récit, le 22 décembre. Ces récits ne disent pas combien de personnes attendent autant.

### Avec et sans l'immigration

Nous repérons les démarches d'immigration à partir de leur titre et du nom de leur service : séjour, asile, naturalisation, récépissé, autorisation de travail. Claude Opus 5.6 a relu ce tri titre par titre, sans relecture humaine. Le groupe comprend aussi les rendez-vous et la vérification des titres par les employeurs. Quelques erreurs de tri sont possibles.

La table donne une ligne par démarche, sans titre, numéro ni service, car des démarches différentes ne permettent pas de comparer des préfectures. Les six démarches nommées sont nationales.

## Les communes et les associations

Le [notebook 7](notebooks/7-communes-et-associations.ipynb) refait la figure, puis montre le calcul sur 400 pages fictives. Les parts par besoin et les liens entre organismes ne sont pas encore publiés ici.

- 20 796 pages sont tirées au hasard en décembre 2026 parmi celles des communes et des intercommunalités. Ce ne sont pas des sites complets. Claude Opus 5.6 les a lues. Claude Sonnet 5.6 a trié les noms d'associations, Mistral 5 Flash a lu deux fois le besoin. Claude Opus 5.6 a contrôlé ce tri à l'aveugle. Le juge et le lecteur des noms viennent donc de la même maison. Aucune personne n'a relu.
- Une association compte quand elle agit : un fait de la page dépend d'elle. La voir nommée dans un annuaire ne suffit pas.
- La figure compte 1 005 pages. Elle laisse de côté les annuaires. Le besoin est lu deux fois et compte si les deux lectures sont d'accord. L'âge et le handicap sont un public, pas un besoin.
- Une page est un annuaire si elle cite au moins 8 associations ou si son adresse le dit. 103 pages sont dans ce cas.
- Le graphe montre des liens que nous avons trouvés. Il manque à peu près quatre associations sur dix. Une absence ne veut rien dire.
- Sur 3 037 noms relus, 1 320 sont gardés. Au contrôle, 149 noms gardés sur 150 sont des associations, et le dernier est indécidable (99,3 %, marge de 96,3 à 99,9). Sur 50 noms écartés, 23 sont des associations, 9 n'en sont pas et 18 sont indécidables.
- Le tri retrouve donc environ 62 % des associations (marge de 56 à 71). C'est un maximum : un nom qu'aucune première lecture n'avait dit « association » n'entre pas dans ce compte.
- Le besoin est confirmé 123 fois sur 134 quand les deux lectures sont d'accord (91,8 %, marge de 85,9 à 95,4). Le seuil de 85 % était écrit avant.
- La marge à 95 % retire au hasard des sites entiers, car les pages d'un même site se ressemblent.
- Le type des organismes est contrôlé à l'aveugle avant toute publication. Le graphe demande 95 % de noms justes. Une part de pages demande aussi 90 % d'associations retrouvées. Au départ, les deux seuils valaient pour tout. Nous les avons séparés le 26 décembre 2026, après un premier contrôle : les noms étaient justes, mais la liste incomplète. Le calcul est dans [`scripts/associations.py`](scripts/associations.py).
- Nous mesurons ce que les sites disent. Cela ne dit pas quelle part des services les associations assurent.
- Le texte des pages, leur adresse et le nom des communes ne sont pas publiés.

## Aller au guichet sans voiture

Nous comptons, commune par commune, les jours de la semaine où l'on peut aller dans une maison France services et rentrer sans voiture. Le calcul porte sur la région Centre-Val de Loire et sur la semaine du 11 au 15 janvier 2027, une semaine d'école.

- **Le départ** est la mairie. On marche 20 minutes au plus jusqu'à un arrêt ou un guichet, soit 1 026 mètres à vol d'oiseau à 4 km/h avec 30 % de détour.
- **Le guichet** est une maison France services fixe, à moins de 40 km. On y passe une heure pendant ses horaires d'ouverture. Les bus France services de passage dans les villages ne sont pas comptés.
- **Sans réserver**, on prend les cars Rémi, les trains et les réseaux urbains, avec correspondance. L'aller-retour tient en cinq heures, de porte à porte.
- **En réservant la veille**, on ajoute les courses de ligne à réserver et le car à la demande de la Région, qui vient à domicile. Il laisse quatre heures au plus sur place.
- **Les communes** sont les 1 241 communes rurales, au sens de la grille de densité de l'Insee, des 65 intercommunalités où la Région propose son car à la demande dans au moins la moitié des communes. Les 374 autres communes rurales de la région ne sont pas mesurées. D'autres réseaux peuvent les desservir.

| | Aucun jour | Un ou deux jours | Trois jours ou plus |
|---|---|---|---|
| Sans réserver | 852 communes, 43 % des habitants | 37 | 352 |
| En réservant la veille | 107 communes, 5 % des habitants | 632 | 502 |

Dans 139 communes, le car à la demande arrive au moins un jour par semaine quand le guichet est fermé, et rien d'autre n'y mène ce jour-là. Dans [`data/guichets_sans_voiture.csv`](data/guichets_sans_voiture.csv), 147 communes ont un tel jour, car la table compte aussi 8 communes où le guichet est ouvert moins d'une heure pendant le passage. Parmi les 107 communes sans aucun jour, 72 ont un car à la demande qui ne va que dans des bourgs sans guichet fixe.

Le résultat dépend du temps accordé. Sans réserver, 75 % des communes n'ont aucun jour si l'on s'arrête à quatre heures et 60 % si l'on va jusqu'à sept. Avec réservation, la part reste entre 8 et 11 %. Ces essais portent sur un périmètre un peu plus large, 1 281 communes.

Limites :

- Les horaires sont ceux que les services publient. Un guichet peut fermer plus tôt ou demander un rendez-vous.
- Le nombre de places du car à la demande n'est pas connu.
- Pendant les vacances scolaires, les cars de ligne sont moins nombreux. Nous n'avons pas compté cette semaine-là en jours.
- Nous mesurons un trajet possible. Nous ne savons pas combien de personnes l'ont fait.

La part des ménages sans voiture vient de l'Insee : 8,6 % dans le rural éloigné des villes en 2023, pour toute la France. Dans la région, le même calcul sur le recensement donne 8,8 %.

Le calcul est dans [`scripts/sans_voiture`](scripts/sans_voiture). Les fichiers d'horaires, la liste des guichets et le recensement se téléchargent aux adresses de [`data/sources.csv`](data/sources.csv).

## Les enquêtes et rapports

Leur liste, leurs licences et leurs liens sont dans [`data/sources.csv`](data/sources.csv). Leurs volumes ne s'additionnent pas avec ceux des autres sources.

- **Défenseur des droits.** En 2024, on ne peut plus répondre « rarement » à la question sur les difficultés. Nous comparons donc les personnes qui répondent « jamais » : 61 % en 2016, 39 % en 2024. Joindre quelqu'un pose problème à 38 % puis à 72 % des personnes qui ont eu du mal à régler un problème avec une administration. Les réponses proposées à cette question ont elles aussi évolué. Les quatre chiffres viennent du [rapport publié en 2025](https://www.defenseurdesdroits.fr/sites/default/files/2025-10/ddd_EAD-2024_volume-2_relations-usagers-services-publics.pdf), pages 10 et 18 du PDF.
- **Pimms Médiation.** Le réseau compte des demandes. Une même personne peut en faire plusieurs, et 46 % des motifs relèvent de France services.
