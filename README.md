# Pour qui tu vas voter ? 🗳️

Boussole politique ludique, jeu séparé du quiz de Noël. Node.js sans dépendance.

## Principe

- **8 candidats principaux** : Jean-Luc Mélenchon, Marine Le Pen, Raphaël Glucksmann, Édouard Philippe, Gabriel Attal, Bruno Retailleau, Éric Zemmour, Fabien Roussel. Tous déclarés pour 2027 au 20 décembre 2026 (Le Pen déclarée le 7 juillet 2026, éligibilité contestée en cassation, examen annoncé le 4 mars 2027 ; Attal déclaré en mai 2026 ; Zemmour officialisé le 10 novembre 2026).
- **36 questions** : salaires/SMIC, retraite, nucléaire, éoliennes, immigration, AME, ISF, héritage, TVA énergie, prix, carburant, école, santé, RIC, institutions, UE, Ukraine, sécurité, travail, logement, dette, famille, service national, aides, IA, véhicules électriques, ZFE, loyers, défense.
- **Scoring transparent** : chaque réponse donne **1 point** aux candidats dont la position publique correspond, **0,5 point** si elle est proche, **0** si elle est contraire. Exemple SMIC : répondre « 1 700 € net » donne 1 point à Mélenchon, Glucksmann et Roussel, 0,5 à Zemmour (suppression CSG portant le net vers 1 700 € selon lui). **Position publique non retrouvée = ni point gagné ni point perdu**, la question est exclue du dénominateur de ce candidat, et c'est indiqué dans le détail.
- **Question importante** : case à cocher, points doublés pour cette question.
- **Résultat** : classement de proximité en %, points, et détail par candidat (accord / proche / désaccord / non prononcé, avec la position relevée).

## Modes

- **Solo** : répondre aux 36 questions, classement et détail.
- **Famille multijoueur** : l'hôte crée une partie, partage le lien d'invitation (rejoindre seulement) ou le code à 4 lettres, lance les questions et avance. Chacun répond sur son téléphone. À la fin : top 3 de chaque joueur, comparaison famille, détail personnel, rejouer avec le même lien.

## Avertissement

Aide ludique à la réflexion, **pas une consigne de vote**. Les programmes évoluent : vérifiez les sources. Positions relevées le 20 décembre 2026 à partir de sources publiques datées (programmes, déclarations, comparateurs) ; certaines positions anciennes (2022/2024) non réactualisées en 2026 sont signalées comme telles dans le détail. Sources principales dans `data.json` (champ `sources`) : L'Hémicycle fiches candidats maj 19/12/2026, programme L'Avenir en commun 06/11/2026, Tracker 2027, Le Rempart, Le Figaro 16/12/2026, Le Monde 04/12/2026. Limite : agrégateurs secondaires pour une partie des positions ; vérifier les mesures clés sur les sites de campagne officiels avant un usage public large.

## Lancer en local

```bash
npm start        # http://localhost:3000
npm test         # simulations scoring + multijoueur
```

## Déployer (nouveau dépôt GitHub + nouveau service Render, séparés du quiz)

1. Créer un **nouveau dépôt GitHub**, par exemple `Pour-qui-tu-vas-voter`.
2. Y déposer : `server.js`, `data.json`, `package.json`, `README.md`, le dossier `public/` et `test/` (optionnel).
3. Sur Render : **New + → Web Service**, connecter le nouveau dépôt.
   - Build Command : `npm install` (aucune dépendance, ou laisser vide)
   - Start Command : `npm start`
   - Instance Type : Free
4. Render donne une nouvelle URL, par exemple `https://pour-qui-tu-vas-voter.onrender.com`. L'offre gratuite s'endort après ~15 minutes : ouvrir le lien quelques minutes avant de jouer.

## Modifier les positions

Tout est dans `data.json` (généré par `build-data.py`) : candidats, questions, options, scores par candidat (`1`, `0.5`, `0`, absent = non prononcé) et position relevée par candidat. Après modification, relancer `npm test`, puis redéposer sur GitHub, Render redéploie tout seul.
