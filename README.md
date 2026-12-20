# Pour qui tu vas voter ? 🗳️

Boussole politique ludique, jeu séparé du quiz de Noël. Node.js sans dépendance.

## Principe

- **10 candidats, dont un mystère** : **Monsieur X, le candidat providentiel**, affiché ainsi pendant tout le jeu et dans les classements intermédiaires (silhouette « ? », aucune photo), identité révélée **seulement au résultat final** (72 questions, ou fin choisie au bout des 36) : « Le candidat providentiel, c'est Nicolas Comte ! », avec grande photo en overlay par-dessus le résultat (fermable, classement derrière) et carte de révélation. Positions issues de son interview programme du 20/12/2026, chiffrée mesure par mesure (SMIC +100 € net, retraite 43,5 annuités sans âge couperet, nucléaire maintenu, immigration de travail et naturalisation des cotisants, ISF, école refondue avec l'IA, santé et administration modernisées grâce aux évolutions technologiques, 36 heures, systèmes défensifs modernes, très gros effort sur la voiture électrique…), **solde estimé ~-2,9 Md€/an**, quasiment équilibré. Documenté sur **38/72 questions** (26/36 du bloc de base, 12/36 de l'extension, options nuancées incluses) ; sujets non abordés dans l'interview = neutre, exclu du dénominateur. Photo de Nicolas : `public/photos/monsieur-x.jpg`, 527×800, portrait en costume et lunettes généré à partir d'une photo fournie par lui.
- **9 candidats principaux** : Jean-Luc Mélenchon, Marine Le Pen, Raphaël Glucksmann, Édouard Philippe, Gabriel Attal, Bruno Retailleau, Éric Zemmour, Fabien Roussel, David Lisnard (Nouvelle Énergie, ajouté le 20 décembre 2026, positions documentées sur 35 des 36 questions grâce aux options nuancées ; blocage des prix non prononcé, donc neutres). Tous déclarés pour 2027 au 20 décembre 2026 (Le Pen déclarée le 7 juillet 2026, éligibilité contestée en cassation, examen annoncé le 4 mars 2027 ; Attal déclaré en mai 2026 ; Zemmour officialisé le 10 novembre 2026 ; Lisnard a quitté Les Républicains fin mars 2026).
- **36 questions de base** : salaires/SMIC, retraite, nucléaire, éoliennes, immigration, AME, ISF, héritage, TVA énergie, prix, carburant, école, santé, RIC, institutions, UE, Ukraine, sécurité, travail, logement, dette, famille, service national, aides, évolutions technologiques, véhicules électriques, ZFE, loyers, défense.
- **Extension facultative de 36 questions supplémentaires** (72 au total) pour affiner le résultat : agriculture/pesticides, Mercosur, rénovation thermique, train/avion, autoroutes/péages, déserts médicaux, fin de vie, cannabis, prison/narcotrafic, laïcité, audiovisuel public, réseaux sociaux des mineurs, chômage/RSA, apprentissage, université, recherche, industrie, partage de la valeur, grève/service minimum, vote à 16 ans, Corse, décentralisation, vote des étrangers, squat, eau/sécheresse, ZAN, alimentation/cantines, chasse/corrida, grand âge, petite enfance, handicap, justice des mineurs, reconnaissance faciale, dissuasion nucléaire/OTAN, Palestine/Israël, Schengen. Couverture extension par candidat : Mélenchon 35/36, Glucksmann 34, Le Pen 32, Retailleau 30, Roussel 29, Philippe et Attal 28, Zemmour 26, Lisnard 25 ; non prononcé = neutre, exclu du dénominateur.
- **💶 Explications budget à chaque question** : panneau dépliable avant le choix, coût ou recette estimé en Md€/an pour les options principales, part du budget de l'État (~600 Md€/an), hypothèses et limites, note budget par réponse (244 options). Ordres de grandeur en fourchettes : les chiffrages divergent selon les sources et les hypothèses, c'est signalé, jamais présenté comme exact. Source des notes : `budget.json`.
- **Options intermédiaires / nuances** : ajoutées là où les réponses ne couvraient pas les cas réels, ex. SMIC +100 € net sans baisse de CSG, baisse des cotisations patronales sans toucher à la CSG, maintien du nucléaire sans grand programme, immigration de travail et naturalisation des cotisants, semaine de 36 heures, allocation dès le premier enfant supprimée au-dessus de 6 000 €, cumul chômage-salaire. Scoring 1 / 0,5 / 0 cohérent pour les 10 candidats, Monsieur X inclus.
- **💶 Fiche budget par candidat** (détail du résultat) : dépenses des mesures chiffrées, recettes et économies annoncées (reprendre l'argent sur quoi), solde estimé, trou non financé, sources des chiffrages programme/presse. Recette non annoncée = « non précisé », jamais inventée. À comparer à Monsieur X : solde estimé ~-2,9 Md€/an, quasiment équilibré. Source : `candidat-budgets.json`.
- **Scoring transparent** : chaque réponse donne **1 point** aux candidats dont la position publique correspond, **0,5 point** si elle est proche, **0** si elle est contraire. Exemple SMIC : répondre « 1 700 € net » donne 1 point à Mélenchon, Glucksmann et Roussel, 0,5 à Zemmour (suppression CSG portant le net vers 1 700 € selon lui). **Position publique non retrouvée = ni point gagné ni point perdu**, la question est exclue du dénominateur de ce candidat, et c'est indiqué dans le détail.
- **⭐ Question importante** : case à cocher, points doublés pour cette question.
- **🚫 Rédhibitoire / hors de question** : **un seul sujet par bloc de 36 questions** (un sur les 36 premières, le bouton réapparaît pour un second sur les 36 de l'extension). Cocher 🚫 sur une autre question du même bloc transfère l'unique rédhibitoire ; décocher le libère. Case à cocher par question. Un candidat dont la position est **contraire** à la réponse choisie (score 0 net) est **éliminé** du classement, dans une section « Éliminés par vos lignes rouges » affichant pour chacun : « X a été éliminé parce que vous avez mis cette question en rédhibitoire : [question], votre réponse : [...], sa position : [...] » (toutes les lignes rouges listées si plusieurs). Position **proche** (0,5) : pas d'élimination. **Non prononcé** : pas d'élimination, mais signalé. Résumé des lignes rouges en tête du résultat, solo et famille. Si tous les candidats sont éliminés, le classement complet s'affiche quand même avec un avertissement. ⭐ et 🚫 peuvent se cumuler.
- **Parcours en sessions de 18 questions** (thèmes répartis) : session 1, **orientation provisoire** à mi-parcours (plutôt à gauche / au centre / à droite / partagée), session 2, puis **résultat affiché au bout des 36 premières questions**. Là, choix : terminer, ou **continuer pour affiner avec les 36 questions supplémentaires** (sessions 3 et 4, orientation provisoire à mi-extension, résultat final sur 72). En solo, pause et reprise plus tard sur le même appareil (réponses gardées dans le navigateur) ; en famille, l'hôte lance chaque session, l'extension, ou termine au résultat des 36.
- **Résultat** : classement de proximité en %, points, vignettes photo des candidats (Monsieur X en silhouette « ? » jusqu'à la révélation), et détail par candidat (accord / proche / désaccord / non prononcé, avec la position relevée). Au **résultat final**, overlay fermable avec la **grande photo du candidat en tête** (quel qu'il soit) par-dessus le classement, puis révélation de Monsieur X avec sa photo et son budget.

## Modes

- **Solo** : 36 questions (2 sessions de 18, orientation provisoire à mi-parcours), résultat, extension facultative de 36 questions, pause/reprise sur le même appareil, classement, éliminés et détail.
- **Famille multijoueur** : l'hôte crée une partie, partage le lien d'invitation (rejoindre seulement) ou le code à 4 lettres, lance les questions et avance (mi-parcours avec orientation de chacun, résultat des 36, extension facultative lancée par l'hôte). Chacun répond sur son téléphone, un rédhibitoire par bloc et par joueur. À chaque résultat : top 3 de chaque joueur, lignes rouges et éliminés avec raisons, comparaison famille, détail personnel, rejouer avec le même lien.

## Avertissement

Aide ludique à la réflexion, **pas une consigne de vote**. Les programmes évoluent : vérifiez les sources. Positions relevées le 20 décembre 2026 à partir de sources publiques datées (programmes, déclarations, comparateurs) ; certaines positions anciennes (2022/2024) non réactualisées en 2026 sont signalées comme telles dans le détail. Sources principales dans `data.json` (champ `sources`, 96 sources datées dont 86 pour l'extension, relevées le 20/12/2026) : L'Hémicycle fiches candidats maj 19/12/2026 et fiche Lisnard, programme L'Avenir en commun 06/11/2026, Tracker 2027, Le Rempart (fiche Lisnard maj 12/12/2026), Programmes 2027 et Repère 2027 pour Lisnard, Le Figaro 16/12/2026, Le Monde 04/12/2026. Limite : agrégateurs secondaires pour une partie des positions ; vérifier les mesures clés sur les sites de campagne officiels avant un usage public large.

## Lancer en local

```bash
npm start        # http://localhost:3000
npm test         # simulations scoring + multijoueur
```

## Déployer (nouveau dépôt GitHub + nouveau service Render, séparés du quiz)

1. Créer un **nouveau dépôt GitHub**, par exemple `Pour-qui-tu-vas-voter`.
2. Y déposer : `server.js`, `data.json`, `package.json`, `README.md`, le dossier `public/` **entier, y compris `public/photos/`** (portraits des candidats + Monsieur X + `CREDITS.md`) et `test/` (optionnel). `build-data.py` + `extension.json` + `budget.json` + `candidat-budgets.json` servent à régénérer `data.json`, les déposer aussi pour garder la source.
3. Sur Render : **New + → Web Service**, connecter le nouveau dépôt.
   - Build Command : `npm install` (aucune dépendance, ou laisser vide)
   - Start Command : `npm start`
   - Instance Type : Free
4. Render donne une nouvelle URL, par exemple `https://pour-qui-tu-vas-voter.onrender.com`. L'offre gratuite s'endort après ~15 minutes : ouvrir le lien quelques minutes avant de jouer.

## Modifier les positions

Tout est dans `data.json` (généré par `build-data.py` à partir des 36 questions de base, de `extension.json` pour les 36 supplémentaires, de `budget.json` pour les explications budget et de `candidat-budgets.json` pour les fiches budget des candidats, champ `block` 1 ou 2) : candidats, questions, options, scores par candidat (`1`, `0.5`, `0`, absent = non prononcé) et position relevée par candidat. Après modification, relancer `python3 build-data.py` puis `npm test`, puis redéposer sur GitHub, Render redéploie tout seul.

## Photos des candidats et licences

Portraits téléchargés depuis **Wikimedia Commons** (pas de hotlink, pas de photo de presse protégée), redimensionnés à 600 px max, JPEG. Crédits complets, auteurs, pages Commons, licences et mentions de modification dans [`public/photos/CREDITS.md`](public/photos/CREDITS.md) :

- Mélenchon : Thomas Bresson, CC BY 4.0 · Le Pen : Vox España, CC0 1.0 · Glucksmann : Harald Krichel, CC BY-SA 4.0 · Philippe : Ksiamon, CC BY-SA 4.0 · Attal : Ismail Aissoub, CC BY 4.0 · Retailleau : Anthony Montardy, CC BY 4.0 · Zemmour : Anh De France, CC0 1.0 · Roussel : Zouhaïr NAKARA, CC BY-SA 4.0 · Lisnard : Grégor Sauvagère, CC BY-SA 4.0.
- Monsieur X / Nicolas Comte : portrait 527×800 en costume et lunettes, généré à partir d'une photo fournie par lui-même, utilisée avec son accord.


## Ordre des réponses

L’ordre d’affichage des réponses est mélangé aléatoirement à chaque partie solo et à chaque partie famille. En famille, tous les joueurs voient le même ordre, stable pendant la question. Le scoring, le rédhibitoire et les notes budget restent attachés à la réponse choisie.
