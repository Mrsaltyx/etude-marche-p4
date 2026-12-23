# Discours de présentation — « La poule qui chante »
## Expansion internationale à l'exportation de volaille

> **Mode d'emploi** : ce document est un discours rédigé, prêt à être lu ou paraphrasé
> tel quel à l'oral. Chaque section correspond à une slide du support
> `Thouvenin_Thomas_03_presentation_072026.pptx` (17 slides).
> Durée totale : **environ 17 minutes**, suivies de 2 à 3 minutes de questions.
> Les passages entre parenthèses sont des indications de scène, pas à lire.

---

## Slide 1 — Titre *(30 secondes)*

Bonjour à toutes et à tous, et merci d'être là. Je vais vous présenter aujourd'hui l'étude de marché que j'ai réalisée pour **La poule qui chante**, une entreprise française de volaille qui souhaite se développer à l'international. La question qui a guidé tout ce travail est simple : **vers quels pays orienter nos efforts d'exportation ?** Pour y répondre, je me suis appuyé sur une démarche entièrement data-driven, construite à partir des données de la FAO et de la Banque Mondiale, et non sur une intuition commerciale.

*(Transition : avancer vers la slide 2.)*

---

## Slide 2 — Contexte et objectif *(1 minute 30)*

Pour bien situer le contexte : le marché mondial de la volaille est un marché extrêmement concurrentiel, avec des enjeux sanitaires et logistiques considérables. Quand on veut exporter du poulet français, on ne peut pas simplement viser les plus gros marchés du monde. Ce serait une erreur de stratégie.

Notre objectif est donc plus subtil : nous ne cherchons pas le plus gros marché, nous cherchons le marché **le plus propice à l'entrée** d'un exportateur comme nous. C'est une nuance importante, et c'est elle qui a structuré toute l'analyse.

Concrètement, ma démarche s'articule en trois temps : d'abord, j'ai rassemblé et croisé des données de la FAO et de la Banque Mondiale en appariant les pays grâce aux codes ISO3 ; ensuite, j'ai appliqué des méthodes statistiques de réduction de dimension et de classification — une ACP et un clustering ; et enfin, j'ai construit un score d'attractivité global inspiré de l'analyse PESTEL.

---

## Slide 3 — Données et filtrage métier *(2 minutes)*

Venons-en aux données. J'ai mobilisé deux grandes sources ouvertes. D'un côté, la **FAO**, avec ses bilans alimentaires de 2017, qui nous renseignent sur la production, la consommation et le commerce de volaille dans le monde. De l'autre, la **Banque Mondiale**, qui nous fournit les dimensions économiques, politiques et sociales : le PIB par habitant, la stabilité politique, le taux d'urbanisation et la prévalence de la sous-nutrition.

Sur cette base brute, j'ai appliqué des filtres métier, et je veux être transparent sur ce point parce que c'est un choix qui engage. Nous avons exclu les pays de moins d'un million d'habitants, parce que les frais logistiques y seraient prohibitifs par rapport à la taille du marché. Nous avons exclu les pays qui importent moins de 5 000 tonnes de volaille par an, parce qu'en dessous de ce seuil, il n'y a tout simplement pas de canal d'importation établi. Et nous avons bien sûr exclu la France, puisque c'est notre pays d'origine.

Au final, nous obtenons **96 pays**, qui couvrent environ 52 % de la population mondiale. Si l'on me demande pourquoi pas davantage, la réponse tient en une phrase : nous avons préféré un échantillon de pays réellement actionnables plutôt qu'une liste plus longue mais remplie de marchés inaccessibles.

---

## Slide 4 — Boxplots des variables positives *(1 minute)*

Première étape de l'exploration : regarder comment nos variables se distribuent. Ce graphique montre les boîtes à moustaches des variables strictement positives — la population, les importations, le PIB, la consommation — en échelle logarithmique.

Ce qu'il faut retenir ici, c'est la **très forte asymétrie** de toutes ces variables. On voit immédiatement des outliers comme la Chine, les États-Unis ou les pays du Golfe, qui écrasent littéralement les échelles. Sans échelle logarithmique, ces graphiques seraient illisibles. Et surtout, cette asymétrie nous envoie un message méthodologique clair : il faudra **standardiser** nos données avant toute modélisation, sinon les grands pays domineraient toute l'analyse.

---

## Slide 5 — Boxplots des variables standardisées *(1 minute)*

Ici, ce sont les variables signées — celles qui peuvent être négatives — que nous avons standardisées en z-score. Deux d'entre elles se révèlent particulièrement discriminantes : la **stabilité politique** et le **taux de dépendance aux importations**, que j'appellerai le TDI dans la suite.

Je m'arrête une seconde sur le TDI, parce que c'est un indicateur que nous avons construit nous-mêmes et qui porte une vraie logique métier : un pays qui dépend déjà fortement des importations de volaille est un pays où les canaux logistiques, réglementaires et commerciaux de l'import fonctionnent déjà. Autrement dit, la porte est déjà ouverte — et pour un exportateur, c'est une opportunité en or.

---

## Slide 6 — Histogrammes des variables clés *(1 minute)*

Les histogrammes confirment et précisent cette lecture. La consommation de volaille se centre autour de 20 kilos par habitant et par an, ce qui nous donne un ordre de grandeur de référence. Le PIB par habitant révèle clairement **deux mondes** : un groupe de pays riches et un groupe de pays à faible revenu. Et le taux d'urbanisation est bimodal, ce qui reflète la coexistence de pays encore très ruraux et de pays massivement urbanisés.

Ces distributions ne sont pas anodines : elles guident directement les transformations que nous allons appliquer dans la modélisation.

---

## Slide 7 — Matrice de corrélations *(1 minute)*

Avant de modéliser, il faut vérifier un point crucial : nos variables ne se disent-elles pas toutes la même chose ? La matrice de corrélations répond à cette question, et la réponse est oui, en partie.

Nous avons une corrélation quasi parfaite, à 0,99, entre la consommation de volaille et la disponibilité calorique globale — autrement dit, ces deux variables sont redondantes. Les deux mesures de croissance démographique, court terme et long terme, sont corrélées à 0,87. En revanche, le TDI affiche une corrélation de 0,73 avec les importations par habitant, ce qui valide sa cohérence sans redondance totale.

Cette situation justifie à elle seule l'étape suivante : plutôt que de jeter des variables à la main, nous allons utiliser une **analyse en composantes principales**, qui élimine mathématiquement la collinéarité.

---

## Slide 8 — Éboulis des valeurs propres *(1 minute)*

Voici l'éboulis des valeurs propres de notre ACP. Deux règles nous aident à décider combien de composantes retenir : le critère de Kaiser et la lecture du coude dans la courbe. Les deux convergent vers le même résultat : **trois facteurs**.

Ces trois composantes capturent environ **67 % de la variance totale** de nos treize variables. Et notez le poids du premier facteur : à lui seul, il concentre 36 % de l'information. Nous allons voir dans un instant ce qu'il représente concrètement.

---

## Slide 9 — Cercle des corrélations F1 × F2 *(1 minute 30)*

Ce cercle des corrélations est probablement le graphique le plus important de toute l'analyse, alors prenons le temps de le lire ensemble.

Le premier axe, F1, qui porte 36 % de l'information, oppose d'un côté les pays **riches et consommateurs** — avec le PIB par habitant, l'urbanisation, l'accessibilité financière et la stabilité politique — et de l'autre les pays pauvres et producteurs. C'est un axe de **développement économique**.

Le deuxième axe, F2, avec 18 % de l'information, oppose la croissance démographique à la **dépendance aux importations**. C'est un axe de **dynamique commerciale**.

La lecture métier est maintenant directe : les pays situés en haut à droite de ce plan sont à la fois riches **et** dépendants des importations. Ce sont nos cibles naturelles. Et cela nous dit aussi que notre score final devra combiner ces deux dimensions : la capacité d'achat d'un côté, l'opportunité commerciale de l'autre.

---

## Slide 10 — Plan factoriel des individus *(1 minute)*

Quand on projette les 96 pays sur ce plan factoriel, la structure du marché mondial apparaît sous nos yeux. **Hong Kong et les Émirats arabes unis** se détachent nettement comme des points extrêmes : ce sont des marchés riches et massivement importateurs. À l'opposé, en bas à gauche, se regroupent les pays africains, à faible pouvoir d'achat et faible consommation.

Entre les deux, on distingue déjà des familles de pays : le Golfe, l'Asie de l'Est, l'Europe. Mais plutôt que de tracer ces groupes à l'œil, nous allons les faire émerger statistiquement.

---

## Slide 11 — Dendrogramme de la CAH *(1 minute)*

C'est le rôle de la classification ascendante hiérarchique. Nous l'avons entraînée avec la méthode de Ward, non pas sur les données brutes, mais sur les coordonnées des pays dans les trois premiers axes de l'ACP — c'est un choix délibéré, qui élimine le bruit et la collinéarité avant de regrouper.

Le dendrogramme fait émerger **quatre groupes naturels** : les pays du Golfe, riches et importateurs ; l'Europe développée, avec les Pays-Bas et l'Allemagne ; les pays africains, à faible consommation ; et l'Asie émergente. La CAH valide donc visuellement ce que le plan factoriel laissait deviner.

---

## Slide 12 — Choix du nombre de clusters *(1 minute)*

Pour le K-means, il faut choisir un nombre de clusters, et nous avons croisé deux critères. La méthode du coude suggère **K égal à 4**. Le score de silhouette, lui, est maximal à K égal à 2 — mais à deux clusters, on ne fait que séparer les pays riches des pays pauvres, ce qui n'aide pas commercialement.

Nous avons donc retenu K égal à 4, parce que cette granularité permet de distinguer des profils réellement actionnables : le Golfe n'appelle pas la même stratégie que l'Europe, et les pays émergents n'appellent pas la même stratégie que les pays à faible revenu.

---

## Slide 13 — Clusters K-means sur le plan factoriel *(1 minute)*

Voici le résultat du K-means projeté sur le plan factoriel. Le **cluster 4**, en gris, isole les outliers riches : Hong Kong et les Émirats arabes unis. Le **cluster 3**, en orange, regroupe l'Europe développée. Le **cluster 2**, en violet, rassemble les pays africains et asiatiques à faible revenu. Et le **cluster 1**, en rouge, correspond aux pays émergents dynamiques.

---

## Slide 14 — Profils standardisés des clusters *(1 minute)*

Cette heatmap nous permet de caractériser précisément chaque cluster. Le cluster 4 se distingue par des importations par habitant extrêmes et une urbanisation proche de 90 % : ce sont des **pays riches et dépendants**. Le cluster 3 affiche un PIB élevé mais aussi une forte production locale — ce qui signifie une concurrence domestique plus sérieuse. Les clusters 1 et 2, eux, présentent soit une consommation trop faible, soit un pouvoir d'achat insuffisant.

La conclusion s'impose d'elle-même : **la priorité stratégique se situe dans les clusters 3 et 4**.

---

## Slide 15 — Top 15 des pays cibles *(2 minutes)*

Arrivons au résultat que vous attendez tous : le classement final. Pour le construire, nous n'avons pas limité le score au seul cluster cible. Nous avons d'abord défini un périmètre de **64 pays éligibles**, en appliquant des seuils PESTEL minimaux : au moins 20 000 tonnes d'importations, au moins 3 kilos de consommation par habitant, un PIB par habitant supérieur à 1 500 dollars, et un indice de stabilité politique supérieur à moins 1,5.

Sur ce périmètre, nous avons calculé un score global pondéré, qui combine neuf critères : les volumes d'importation, la consommation, le TDI, le PIB, la stabilité, la croissance démographique, l'urbanisation et l'accessibilité financière.

Le podium est le suivant : **Hong Kong domine largement avec un score de 0,895**, suivi des **Émirats arabes unis à 0,653** et des **Pays-Bas à 0,560**. Derrière, on trouve le Koweït, l'Arabie saoudite, le Japon, puis les grandes économies européennes et nord-américaines.

Ce que j'aime dans ce classement, c'est son équilibre : il mélange des marchés matures à fort pouvoir d'achat — l'Europe, le Japon, l'Amérique du Nord — et des marchés du Golfe très dépendants des importations. Le seuil que nous retenons pour la priorisation est un **score supérieur à 0,40**.

*(Si la question vient sur Hong Kong :)* Hong Kong arrive en tête parce que c'est un cas statistique exceptionnel — 907 000 tonnes d'imports, 124 kilos importés par habitant, 100 % d'urbanisation — mais c'est une région administrative spéciale de Chine, avec un contexte politique et commercial particulier qu'il faudra creuser avant toute décision.

---

## Slide 16 — Recommandations stratégiques *(2 minutes)*

De cette analyse, je tire quatre recommandations opérationnelles.

**Premièrement**, concentrer nos efforts sur le Top 15, c'est-à-dire les pays dont le score dépasse 0,40, en adaptant la stratégie à chaque région plutôt qu'en appliquant une recette unique.

**Deuxièmement**, pour les pays du Golfe, adopter un **positionnement premium** : ces marchés ont le pouvoir d'achat et la structure de distribution moderne — grandes et moyennes surfaces — qui correspondent parfaitement à un produit français de qualité.

**Troisièmement**, pour les marchés asiatiques, jouer la carte des **volumes**, ce qui suppose de construire dès maintenant une logistique portuaire robuste et efficace.

**Quatrièmement et dernièrement**, avant tout engagement concret, vérifier les **barrières non tarifaires** — normes sanitaires, circuits de distribution locaux, concurrence domestique — et ré-actualiser cette analyse avec des données plus récentes, car les données 2017 ne reflètent pas le monde post-COVID.

---

## Slide 17 — Limites et perspectives *(1 minute 30)*

Pour terminer, je veux être honnête sur les limites de ce travail, parce qu'une bonne décision suppose de connaître les marges d'incertitude.

D'abord, nos données datent de **2017** : elles ne capturent ni la guerre en Ukraine, ni la pandémie, ni l'inflation mondiale récente. Ensuite, les **pondérations du score** restent un choix méthodologique, assumé et transparent, mais arbitraire — elles pourraient être scénarisées différemment selon que l'entreprise privilégie une stratégie de volume ou une stratégie premium. Enfin, nous ne disposons pas de données sur la **concurrence locale** ni sur les barrières réglementaires spécifiques à chaque pays.

Les perspectives d'amélioration sont claires : intégrer les coûts de transport, ajouter des indicateurs de facilité de faire des affaires, et surtout passer d'une photographie 2017 à une **analyse temporelle** sur plusieurs années pour identifier les tendances plutôt que les situations.

Pour conclure en une phrase : la combinaison de l'ACP, du clustering et du scoring PESTEL nous a permis de transformer un classement grossier des pays en une véritable **segmentation stratégique**, appuyée sur des critères économiques, démographiques et institutionnels. Je vous remercie de votre attention, et je suis maintenant à votre disposition pour répondre à vos questions.

---

## Annexe — Questions probables et réponses rédigées

**« Pourquoi des données de 2017 ? »**
C'est la dernière année pour laquelle l'ensemble de nos sources — FAO et Banque Mondiale — offrait une couverture complète et cohérente au moment de l'étude. Nous sommes parfaitement conscients que le monde a changé depuis, et c'est précisément pour cela que la ré-actualisation de l'analyse figure dans nos recommandations.

**« Pourquoi passer par une ACP avant le clustering ? »**
Parce que nos variables brutes sont fortement corrélées entre elles — jusqu'à 0,99 entre la consommation de volaille et la disponibilité calorique. Clusteriser sur des variables redondantes reviendrait à donner plusieurs fois le même poids à la même information. L'ACP nous fournit des axes orthogonaux, donc statistiquement propres, sur lesquels le clustering est beaucoup plus robuste.

**« Pourquoi 4 clusters alors que la silhouette est maximale à 2 ? »**
Parce que le score de silhouette mesure une qualité purement géométrique, pas une utilité métier. À deux clusters, on sépare simplement les pays riches des pays pauvres, ce qui ne nous aide pas à construire une stratégie commerciale différenciée. Quatre clusters nous donnent la granularité nécessaire pour distinguer le Golfe de l'Europe, et les émergents des pays à faible revenu.

**« Votre score est-il vraiment objectif ? »**
Les sous-scores qui le composent sont parfaitement objectifs : ce sont des variables normalisées entre 0 et 1 par min-max. Les pondérations, elles, sont un choix métier — nous les assumons, nous les affichons, et elles peuvent être ajustées en fonction de la stratégie de l'entreprise. C'est d'ailleurs ce qui rend l'outil réutilisable.

**« Pourquoi avoir exclu la France ? »**
Tout simplement parce que la France est le pays d'origine de l'entreprise : la mission consiste à identifier des cibles à l'export, pas à analyser notre marché domestique.

**« Pourquoi seulement 96 pays et pas 100 comme suggéré ? »**
Parce que nos filtres métier — un million d'habitants minimum et 5 000 tonnes d'imports minimum — éliminent des micro-marchés qui seraient de toute façon inaccessibles commercialement : frais logistiques prohibitifs, absence de canal d'importation. Nous avons privilégié un échantillon de pays réellement actionnables à une liste plus longue mais théorique.

**« Hong Kong est-il vraiment une cible réaliste ? »**
Statistiquement, c'est même notre meilleure cible. Mais Hong Kong est une région administrative spéciale de Chine, avec un contexte politique et commercial spécifique. Notre recommandation est de la traiter comme un cas à part, à étudier séparément avant toute décision d'investissement.
