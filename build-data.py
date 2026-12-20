import json
C=[("melenchon","Jean-Luc Mélenchon","La France insoumise"),("lepen","Marine Le Pen","Rassemblement national"),
("glucksmann","Raphaël Glucksmann","Place publique"),("philippe","Édouard Philippe","Horizons"),
("attal","Gabriel Attal","Renaissance"),("retailleau","Bruno Retailleau","Les Républicains"),
("zemmour","Éric Zemmour","Reconquête"),("roussel","Fabien Roussel","Parti communiste français"),
("lisnard","David Lisnard","Nouvelle Énergie"),
("monsieur-x","Monsieur X","Le candidat providentiel")]
IDS=[c[0] for c in C]
def S(**kw): return kw
def Q(id,theme,question,options,positions):
    return {"id":id,"theme":theme,"question":question,
      "options":[{"label":l,"scores":s} for l,s in options],"positions":positions}
NP="Position publique précise non retrouvée au 20/12/2026 : ni point gagné ni point perdu."
def P(**kw):
    d={i:NP for i in IDS}; d.update(kw); return d
questions=[
Q("smic","Salaires","Le SMIC net doit-il être porté à environ 1 700 € par mois, ou vaut-il mieux baisser les cotisations sans hausse du SMIC ?",
 [("SMIC à environ 1 700 € net",S(melenchon=1,glucksmann=1,roussel=1,zemmour=.5,lepen=0,philippe=0,attal=0,retailleau=0)),
  ("Baisser cotisations / CSG sur le travail, sans hausse du SMIC",S(zemmour=1,attal=1,lepen=.5,retailleau=.5,philippe=.5,glucksmann=.5,melenchon=0,roussel=0)),
  ("Pas de hausse du SMIC, priorité aux heures supplémentaires exonérées",S(philippe=1,retailleau=1,lepen=.5,attal=.5,zemmour=.5,melenchon=0,glucksmann=0,roussel=0))],
 P(melenchon="SMIC 1 700 € net immédiatement (programme LFI, nov. 2026).",glucksmann="SMIC 1 700 € net, associé à une baisse de CSG (2026).",roussel="SMIC 1 700 € net / 2 200 € brut (2026).",lepen="Pas de hausse du SMIC ; hausses de salaire exonérées jusqu'à 3 SMIC.",philippe="Pas de hausse du SMIC ; heures sup. exonérées.",attal="« Droit au brut » : baisse cotisations/CSG, +250 € net au salaire médian.",retailleau="Refuse la revalorisation du SMIC ; baisse de cotisations.",zemmour="Supprimer la CSG d'activité, SMIC net porté vers 1 700 € selon lui.")),
Q("retraite","Retraite","À quel âge doit-on pouvoir partir à la retraite à taux plein ?",
 [("60 ans",S(melenchon=1,roussel=1,glucksmann=.5,lepen=.5,philippe=0,attal=0,retailleau=0,zemmour=0)),
  ("62 ans",S(lepen=1,glucksmann=1,melenchon=.5,roussel=.5,philippe=0,attal=0,retailleau=0,zemmour=0)),
  ("64 à 65 ans",S(philippe=1,retailleau=1,zemmour=1,attal=.5,melenchon=0,lepen=0,glucksmann=0,roussel=0)),
  ("Pas d'âge légal, seulement la durée de cotisation",S(attal=1,philippe=.5,melenchon=0,lepen=0,glucksmann=0,retailleau=0,zemmour=0,roussel=0))],
 P(melenchon="Retour à 62 ans puis 60 ans / 40 annuités.",roussel="60 ans à taux plein.",glucksmann="Retour à 62 ans, pas 60 ; anticipations dès 60 ans si pénibilité.",lepen="62 ans / 42 annuités ; 60 ans / 40 si début avant 20 ans.",philippe="65 ans et 45 annuités en moins de 10 ans.",attal="Sans âge légal : durée de cotisation, décote/surcote, points.",retailleau="63 ans avec décote, taux plein à 65 ans indexé.",zemmour="64 ans en 2032, 65 ans en 2036, puis indexation.")),
Q("capitalisation","Retraite","Faut-il ajouter un pilier de retraite par capitalisation ?",
 [("Oui, capitalisation en complément ou à terme",S(philippe=1,attal=1,retailleau=1,zemmour=1,lepen=.5,melenchon=0,roussel=0)),
  ("Non, priorité à la répartition",S(melenchon=1,roussel=1,glucksmann=.5,lepen=0,philippe=0,attal=0,retailleau=0,zemmour=0))],
 P(philippe="Capitalisation collective obligatoire.",attal="Pilier de capitalisation, 1 000 € par enfant.",retailleau="Capitalisation 25-30 % pour les jeunes.",zemmour="Transition vers 100 % capitalisation sur 20-30 ans.",lepen="Pilier de capitalisation évoqué.",melenchon="Répartition, retour à 60 ans.",roussel="Répartition, 60 ans, pension au moins au SMIC.")),
Q("nucleaire","Énergie","Faut-il sortir du nucléaire ou relancer la construction de réacteurs ?",
 [("Sortie progressive du nucléaire, 100 % renouvelables",S(melenchon=1,lepen=0,glucksmann=0,philippe=0,attal=0,retailleau=0,zemmour=0,roussel=0)),
  ("Poursuivre et construire de nouveaux réacteurs",S(lepen=1,glucksmann=1,philippe=1,attal=1,retailleau=1,zemmour=1,roussel=1,melenchon=0))],
 P(melenchon="Sortie progressive, arrêt EPR2/SMR, 100 % renouvelables au plus tard 2060.",glucksmann="Prolonger les réacteurs et construire de nouvelles unités.",roussel="Accroître la capacité nucléaire, EPR nouvelle génération.",lepen="Grand parc nucléaire, 4e génération.",philippe="8 EPR supplémentaires en plus des 6 prévus.",attal="EPR et petits réacteurs modulaires.",retailleau="Prolonger jusqu'à 80 ans, 8 EPR2 de plus, Astrid.",zemmour="Au moins 14 EPR2 d'ici 2050 (position 2022).")),
Q("eoliennes","Énergie","Faut-il développer les éoliennes ou arrêter leur soutien public ?",
 [("Développer éolien et renouvelables",S(melenchon=1,glucksmann=1,roussel=.5,attal=.5,philippe=.5,lepen=0,retailleau=0,zemmour=0)),
  ("Arrêter projets / soutien public à l'éolien",S(lepen=1,retailleau=1,zemmour=1,melenchon=0,glucksmann=0,attal=0,roussel=0))],
 P(melenchon="Éolien en mer au moins 45 GW en 2050, déploiement à terre.",glucksmann="Doubler les renouvelables installées d'ici 2035.",roussel="Poursuivre l'éolien dans un mix nucléaire + renouvelables.",attal="Poursuivre l'éolien en mer.",philippe="Développer les renouvelables, cible éolienne non précisée.",lepen="Arrêter les projets éoliens, démonter des éoliennes.",retailleau="Fin du soutien public aux nouvelles éoliennes et solaires.",zemmour="Supprimer les financements de l'éolien (2024).")),
Q("immigration","Immigration","Quelle orientation pour l'immigration ?",
 [("Régulariser des travailleurs sans papiers et ouvrir des voies légales",S(melenchon=1,glucksmann=.5,roussel=.5,lepen=0,philippe=0,attal=0,retailleau=0,zemmour=0)),
  ("Réduire fortement, quotas / système à points",S(attal=1,philippe=1,retailleau=.5,lepen=.5,zemmour=.5,melenchon=0,glucksmann=0,roussel=0)),
  ("Fin du droit du sol et du regroupement familial, référendum",S(lepen=1,zemmour=1,retailleau=.5,philippe=.5,melenchon=0,glucksmann=0,attal=0,roussel=0))],
 P(melenchon="Régularisations, droit du sol intégral, AME garantie.",glucksmann="Convention citoyenne, régulariser des travailleurs, appliquer les OQTF.",roussel="Régulariser les travailleurs sans papiers, voies légales.",lepen="Référendum : fin droit du sol et regroupement familial, priorité nationale.",philippe="Diviser par deux l'immigration légale, moratoire regroupement familial.",attal="Système à points, quotas parlementaires, réduire le regroupement familial.",retailleau="Supprimer le droit du sol par référendum, supprimer l'AME.",zemmour="−2 millions d'immigrés en 5 ans, fin droit du sol et regroupement familial.")),
Q("ame","Santé / immigration","L'aide médicale d'État (AME) pour les étrangers sans papiers doit-elle être maintenue ou limitée à l'urgence vitale ?",
 [("Maintenir / intégrer l'AME",S(melenchon=1,lepen=0,retailleau=0,zemmour=0)),
  ("Limiter à l'aide d'urgence vitale",S(lepen=1,retailleau=1,zemmour=1,melenchon=0))],
 P(melenchon="Garantir/intégrer l'AME au régime général.",lepen="AME transformée en aide d'urgence vitale.",retailleau="Supprimer l'AME, aide d'urgence (livret immigration, nov. 2026).",zemmour="Suppression de l'AME.")),
Q("isf","Fiscalité","Faut-il rétablir un impôt sur la fortune ?",
 [("Rétablir l'ISF",S(melenchon=1,roussel=1,glucksmann=.5,lepen=0,philippe=0,attal=0,retailleau=0,zemmour=0)),
  ("Taxer seulement les très grandes fortunes / méga-héritages",S(glucksmann=1,melenchon=.5,roussel=.5,lepen=0,philippe=0,attal=0,zemmour=0)),
  ("Pas d'ISF, baisser la fiscalité du patrimoine et des successions",S(philippe=1,attal=1,retailleau=1,zemmour=1,lepen=.5,melenchon=0,glucksmann=0,roussel=0))],
 P(melenchon="ISF renforcé, taxe Zucman 2 % au-delà de 100 M€, héritage plafonné à 12 M€.",roussel="Rétablir l'ISF, taxer les gros héritages, exonérer sous 200 000 €.",glucksmann="Taxer les méga-héritages, contribution 5 % au-delà de 100 M€.",lepen="Pas d'ISF/Zucman ; impôt sur la fortune financière à la place de l'IFI.",philippe="Contre Zucman et hausse des successions.",attal="Pas de retour ISF, contre Zucman.",retailleau="Zucman « confiscatoire », baisser les successions.",zemmour="Supprimer IFI et droits de succession en ligne directe.")),
Q("heritage","Fiscalité","Les droits de succession doivent-ils augmenter pour les très gros héritages ou baisser ?",
 [("Taxer davantage les méga-héritages",S(glucksmann=1,melenchon=1,roussel=1,lepen=0,philippe=0,attal=0,retailleau=0,zemmour=0)),
  ("Baisser / supprimer les droits de succession",S(zemmour=1,retailleau=1,philippe=1,attal=1,lepen=.5,melenchon=0,glucksmann=0,roussel=0))],
 P(glucksmann="Méga-héritages taxés pour baisser la CSG.",melenchon="Héritage plafonné à 12 M€.",roussel="Gros héritages taxés, exonération sous 200 000 €.",zemmour="Suppression en ligne directe.",retailleau="Baisse des droits, don 150 000 € par enfant de moins de 30 ans.",philippe="Aucune hausse, plafonds de donation relevés.",attal="Aucune hausse des droits de succession.",lepen="Exonérer la résidence principale jusqu'à un plafond élevé.")),
Q("tva-energie","Pouvoir d'achat","Faut-il baisser la TVA sur l'énergie à 5,5 % ?",
 [("Oui, TVA énergie à 5,5 %",S(lepen=1,roussel=1,melenchon=.5,glucksmann=0,philippe=0,attal=0)),
  ("Non, aides ciblées plutôt que baisse générale",S(glucksmann=1,attal=1,philippe=.5,lepen=0,roussel=0)),
  ("Baisser les taxes sur le carburant sans passer par la TVA",S(retailleau=1,zemmour=1,lepen=.5,glucksmann=0,philippe=0,attal=0))],
 P(lepen="TVA 20 % → 5,5 % sur électricité, gaz, fioul, carburants.",roussel="TVA gaz/électricité à 5,5 %.",melenchon="TVA réduite sur produits de première nécessité, taux précis non prononcé.",glucksmann="Opposé aux baisses indiscriminées de TVA, aides ciblées.",attal="Écarte la TVA 5,5 % carburant.",philippe="Refuse la baisse des taxes carburant.",retailleau="−15 à −17 centimes/litre via suppression des CEE.",zemmour="−40 centimes/litre de taxes carburant.")),
Q("prix","Pouvoir d'achat","Faut-il bloquer les prix des produits de première nécessité ?",
 [("Oui, bloquer / encadrer les prix essentiels",S(melenchon=1,roussel=.5,glucksmann=0)),
  ("TVA à 0 % sur 100 produits essentiels",S(lepen=1,melenchon=.5,glucksmann=0)),
  ("Non, aides ciblées, pas de blocage général",S(glucksmann=1,melenchon=0,lepen=0))],
 P(melenchon="Bloquer les prix alimentation, énergie, carburant ; carburant 1,70 €/L max.",roussel="Carburant bloqué à 1,60 €/L, encadrer les marges.",lepen="TVA 0 % sur 100 produits de première nécessité.",glucksmann="Opposé au blocage général, aides ciblées.")),
Q("carburant","Pouvoir d'achat","Pour le prix du carburant, quelle méthode ?",
 [("Plafonner le litre (1,60 à 1,70 €)",S(melenchon=1,roussel=1,glucksmann=0,philippe=0,attal=0)),
  ("Baisser les taxes de 15 à 40 centimes",S(retailleau=1,zemmour=1,lepen=1,philippe=0,attal=0,glucksmann=0)),
  ("Aides ciblées aux gros rouleurs, pas de baisse générale",S(philippe=1,attal=1,glucksmann=1,melenchon=0,lepen=0,retailleau=0,zemmour=0,roussel=0))],
 P(melenchon="Carburant plafonné à 1,70 €/L.",roussel="Carburant bloqué à 1,60 €/L.",retailleau="−15 à −17 centimes/litre.",zemmour="−40 centimes/litre.",lepen="TVA carburants à 5,5 %.",philippe="Refuse de baisser les taxes, aides ciblées doublées.",attal="Refuse la baisse de TVA carburant, aides ciblées.",glucksmann="Aides ciblées, encadrer les marges.")),
Q("ecole-examen","École","Faut-il un examen / certificat avant l'entrée en 6e et un brevet obligatoire ?",
 [("Oui, certificat ou examen d'entrée en 6e, brevet obligatoire",S(attal=1,retailleau=.5,zemmour=.5,melenchon=0,glucksmann=0,roussel=0)),
  ("Non, investir dans les enseignants et les effectifs",S(glucksmann=1,roussel=.5,melenchon=.5,philippe=.5,attal=0)),
  ("Revenir aux séries / filières au lycée et au bac",S(lepen=1,zemmour=.5,roussel=0,melenchon=0))],
 P(attal="Certificat d'études avant la 6e, brevet obligatoire pour la seconde.",retailleau="Examen d'entrée en 6e, groupes de niveau.",zemmour="Certificat d'études condition d'entrée en 6e (2022).",glucksmann="Plan école, enseignants revalorisés, effectifs réduits en primaire.",lepen="Retour des séries au bac (programmes 2024-2025).",melenchon="Gratuité réelle, scolarité obligatoire jusqu'à 18 ans.",roussel="Bac pro en 4 ans, 90 000 enseignants recrutés.",philippe="Autonomie des établissements, enseignants +20 %.")),
Q("enseignants","École","Priorité pour l'école ?",
 [("Mieux payer et recruter des enseignants",S(glucksmann=1,philippe=1,attal=1,roussel=1,melenchon=.5)),
  ("Autonomie des établissements",S(philippe=1,retailleau=1,glucksmann=0)),
  ("Priorité aux fondamentaux : français, maths, histoire",S(lepen=1,attal=.5,retailleau=.5))],
 P(glucksmann="Revalorisation des enseignants, baisse des effectifs en primaire.",philippe="Enseignants +20 % sur le quinquennat, autonomie.",attal="Enseignants +200 à +500 € net/mois.",roussel="90 000 enseignants recrutés.",retailleau="1 000 établissements publics « libres ».",lepen="Priorité français/maths/histoire en primaire.")),
Q("sante","Santé","La Sécurité sociale doit-elle rembourser 100 % des soins prescrits ?",
 [("Oui, 100 % Sécu",S(melenchon=1,roussel=1,glucksmann=0)),
  ("Non, réorganiser l'hôpital et les soins de proximité",S(glucksmann=1,philippe=.5,attal=.5,melenchon=0,roussel=0)),
  ("Économies sur les arrêts maladie, jours de carence",S(philippe=1,retailleau=1,attal=.5,melenchon=0,roussel=0))],
 P(melenchon="100 % Sécu, suppression des franchises.",roussel="100 % des soins prescrits, suppression franchises et dépassements.",glucksmann="Fin de la tarification à l'acte, maisons de santé.",philippe="3 jours de carence pour tous, 14 000 médecins formés/an.",attal="Réponse médicale en 48 h, économies sur arrêts maladie.",retailleau="4 Md€ d'économies sur les arrêts maladie d'ici 2032.")),
Q("ric","Institutions","Faut-il un référendum d'initiative citoyenne (RIC), y compris pour révoquer des élus ?",
 [("Oui, RIC y compris révocatoire",S(melenchon=1,glucksmann=.5,roussel=.5,lepen=0,philippe=0,attal=0,retailleau=0,zemmour=0)),
  ("Initiative citoyenne pour déclencher des référendums, sans révocation",S(glucksmann=1,roussel=.5,melenchon=.5)),
  ("Référendums à l'initiative du président / du Parlement",S(lepen=1,philippe=.5,attal=.5,retailleau=.5,zemmour=.5,melenchon=0,glucksmann=0,roussel=0))],
 P(melenchon="RIC proposer/abroger, constitution, révocation d'élus.",glucksmann="Initiative citoyenne déclenchant des référendums locaux et nationaux.",roussel="Référendum à l'initiative d'un million de citoyens.",lepen="Référendums présidentiels article 11 ; RIC 2022 non réaffirmé en 2026.",retailleau="Pas de RIC ; article 11 élargi, seuil RIP abaissé.",attal="Journée annuelle de référendums, pas de RIC prononcé.",philippe="Référendums règle d'or / retraites, RIC non prononcé.",zemmour="Référendum présidentiel, RIC non prononcé.")),
Q("institutions","Institutions","Faut-il changer de République / supprimer le 49.3 ?",
 [("Assemblée constituante, 6e République",S(melenchon=1,glucksmann=.5,roussel=.5)),
  ("Supprimer le 49.3 et passer à la proportionnelle",S(glucksmann=1,roussel=1,melenchon=1,lepen=.5)),
  ("Garder la Ve, réduire le nombre de parlementaires",S(attal=1,melenchon=0,glucksmann=0,roussel=0))],
 P(melenchon="Constituante 6e République, abolition 49.3, proportionnelle.",glucksmann="Convention citoyenne, fin du 49.3 par censure constructive, proportionnelle.",roussel="Régime parlementaire, proportionnelle intégrale, abrogation 49.3.",lepen="Proportionnelle départementale avec prime majoritaire.",attal="Députés 577→350, sénateurs 348→200.")),
Q("ue","Europe","Quelle Europe ?",
 [("Plus d'intégration, décisions à la majorité sans veto",S(glucksmann=1,attal=1,philippe=.5,melenchon=0,lepen=0,retailleau=0,zemmour=0,roussel=0)),
  ("Europe des nations, primauté du droit national",S(lepen=1,retailleau=1,zemmour=1,roussel=.5,melenchon=.5,glucksmann=0,attal=0)),
  ("Souveraineté européenne : défense, technologies, énergie, finance",S(philippe=1,attal=.5,glucksmann=.5,lepen=0,zemmour=0))],
 P(glucksmann="Suppression du veto, majorité qualifiée, fonds défense 500 Md€.",attal="« États-Unis d'Europe » autour d'un noyau dur.",philippe="Souveraineté européenne complète.",lepen="Europe des nations, contribution nette plafonnée à 5 Md€/an.",retailleau="Rester UE/euro, primauté du droit national.",zemmour="Europe des nations, supprimer la Commission (2024).",melenchon="Renégocier les traités, désobéir aux règles bloquantes, pas de sortie.",roussel="Refus d'une Europe fédérale.")),
Q("ukraine","Europe / défense","Faut-il augmenter l'aide à l'Ukraine ?",
 [("Oui, soutien militaire et financier renforcé",S(glucksmann=1,philippe=1,attal=1,retailleau=1,melenchon=0,lepen=0,roussel=0,zemmour=0)),
  ("Priorité au cessez-le-feu et à la diplomatie",S(melenchon=1,roussel=1,zemmour=.5,glucksmann=0,philippe=0,attal=0,retailleau=0)),
  ("Arrêter l'aide financière à l'Ukraine",S(lepen=1,zemmour=.5,glucksmann=0,philippe=0,attal=0,retailleau=0))],
 P(glucksmann="Aide fortement accrue, avoirs russes gelés utilisés.",philippe="Aux côtés de l'Ukraine, sans compromissions.",attal="Soutien sans relâche, dissuasion avancée.",retailleau="Soutien à l'Ukraine, déplacement à Kiev en 2026.",melenchon="Cessez-le-feu et retrait russe ; accord coalition sur armes défensives.",roussel="Diplomatie, cessez-le-feu, refus de l'économie de guerre.",lepen="Arrêter l'aide financière, lever les sanctions contre la Russie.",zemmour="Cessez-le-feu négocié, opposé aux troupes occidentales.")),
Q("securite","Sécurité","Priorité sécurité ?",
 [("Peines planchers et peines courtes dès la première infraction",S(lepen=1,philippe=1,retailleau=1,zemmour=1,attal=.5,melenchon=0,glucksmann=0,roussel=0)),
  ("Police de proximité, prévention, médiation",S(melenchon=1,glucksmann=1,roussel=1,lepen=0,zemmour=0)),
  ("Recruter massivement policiers / gendarmes de proximité",S(roussel=1,attal=.5,lepen=.5))],
 P(lepen="Peines planchers récidivistes, majorité pénale à 16 ans.",philippe="Peines planchers graves infractions, 30 000 places de prison.",retailleau="Peines planchers et courtes peines rétablies.",zemmour="Peines planchers chaque crime/délit, 100 000 places de prison.",attal="Police municipale systématique, fin remises automatiques.",melenchon="Police de proximité, démanteler BAC/BRAV-M.",glucksmann="Police de proximité prévention/médiation.",roussel="60 000 policiers, gendarmes, douaniers de proximité ; contre peines planchers automatiques.")),
Q("travail","Travail","Quelle durée du travail ?",
 [("Aller vers les 32 heures",S(roussel=1,melenchon=.5,glucksmann=0,philippe=0,retailleau=0)),
  ("Maintenir les 35 heures",S(glucksmann=1,melenchon=.5,roussel=0,philippe=0,retailleau=0)),
  ("Sortir des 35 h obligatoires, négocier en entreprise",S(philippe=1,retailleau=1,attal=.5,zemmour=.5,melenchon=0,glucksmann=0,roussel=0))],
 P(roussel="32 heures comme horizon à terme.",melenchon="35 h effectives, 32 h métiers pénibles/nuit, généralisation négociée.",glucksmann="Maintien de la durée actuelle.",philippe="35 h non obligatoires, accord d'entreprise.",retailleau="Sortir des 35 h, négociation en entreprise.",attal="Supprimer le plafond de 220 h sup./an, semaine de 4 jours expérimentée.",zemmour="Heures sup. exonérées, travailler plus (2022).")),
Q("logement-sru","Logement","La loi SRU qui impose des quotas de logements sociaux doit-elle être renforcée ou abrogée ?",
 [("Renforcer : quota jusqu'à 30 %, sanctions",S(melenchon=1,roussel=1,glucksmann=.5,lepen=0,retailleau=0,zemmour=0)),
  ("Maintenir en l'aménageant (logement intermédiaire inclus)",S(attal=1,glucksmann=1,melenchon=0,roussel=0,lepen=0)),
  ("Abroger / remplacer les quotas",S(lepen=1,retailleau=1,zemmour=.5,melenchon=0,glucksmann=0,attal=0,roussel=0))],
 P(melenchon="200 000 logements publics/an, SRU à 30 %.",roussel="200 000 logements sociaux/an, SRU 30 % en zone urbaine.",glucksmann="Défendre SRU 20-25 %, relancer la construction sociale.",attal="Logement intermédiaire dans les quotas SRU.",lepen="Abroger la loi SRU, priorité nationale HLM.",retailleau="Remplacer les quotas par des objectifs territoriaux négociés.",zemmour="Réserver le logement social aux Français ; abroger SRU (2022).")),
Q("priorite-nationale","Logement / aides","Faut-il une priorité nationale pour le logement social et les aides ?",
 [("Oui, priorité / réservé aux Français",S(lepen=1,zemmour=1,retailleau=.5,glucksmann=0,roussel=0,melenchon=0)),
  ("Non, pas de tri selon la nationalité",S(glucksmann=1,roussel=1,melenchon=.5,lepen=0,zemmour=0)),
  ("Conditions de résidence et de travail avant les prestations",S(retailleau=1,lepen=.5,philippe=.5,glucksmann=0,roussel=0))],
 P(lepen="Priorité nationale logement social, APL, emploi.",zemmour="Aides et logement social réservés aux Français.",retailleau="Prestations familiales après 5 ans de résidence et d'activité.",glucksmann="Opposition à la priorité nationale dans le logement social.",roussel="Rejet de la préférence nationale HLM.",philippe="Immigration légale divisée par deux, prestations non précisées ici.")),
Q("dette","Dette / dépenses","Face à la dette, quelle stratégie ?",
 [("Grandes économies : 140 à 280 Md€, réduire fonctionnaires",S(lepen=1,philippe=1,attal=1,retailleau=1,zemmour=1,melenchon=0,glucksmann=0,roussel=0)),
  ("Recettes nouvelles et investissement public massif",S(melenchon=1,glucksmann=1,roussel=1,lepen=0,philippe=0,attal=0,retailleau=0,zemmour=0))],
 P(lepen="140 Md€ d'économies d'ici 2032, dette 121 % → 112 % du PIB.",philippe="~150 Md€ d'économies, 250 000 postes de fonctionnaires en moins.",attal="150 Md€ d'économies, déficit <3 % avant 2032.",retailleau="197 Md€ d'économies d'ici 2032, 400 000 postes non remplacés.",zemmour="280 Md€ d'économies/an dès 2032, 800 000 emplois publics non renouvelés.",melenchon="106,4 Md€ de recettes nouvelles, 81,7 Md€ de dépenses d'urgence en 2027.",glucksmann="200 Md€ d'investissements publics sur le quinquennat.",roussel="80 Md€ de recettes supplémentaires par an.")),
Q("fonctionnaires","Services publics","Faut-il réduire le nombre de fonctionnaires ou recruter dans santé, école, police ?",
 [("Réduire : non-remplacements, départs volontaires",S(philippe=1,attal=1,retailleau=1,zemmour=1,melenchon=0,roussel=0)),
  ("Recruter dans les services publics de proximité",S(melenchon=1,roussel=1,glucksmann=.5,philippe=0,retailleau=0,zemmour=0))],
 P(philippe="250 000 postes en moins.",attal="100 000 départs volontaires.",retailleau="400 000 postes non remplacés.",zemmour="800 000 emplois publics non renouvelés.",roussel="100 000 personnels de santé, 90 000 enseignants, 60 000 policiers/gendarmes/douaniers.",melenchon="Reconstruction hôpital public, police de proximité.",glucksmann="Effectifs judiciaires et pénitentiaires renforcés.")),
Q("famille","Famille","Allocation familiale dès le premier enfant ?",
 [("Oui, dès le premier enfant (240 à 350 €/mois selon les programmes)",S(philippe=1,retailleau=1,roussel=1)),
  ("Revaloriser les allocations existantes",S(melenchon=1,roussel=.5)),
  ("Réserver les prestations familiales aux Français",S(zemmour=1,retailleau=.5))],
 P(philippe="Allocation unique 350 €/mois dès le 1er enfant, dégressive.",retailleau="Revenu familial 240 €/mois dès le 1er enfant, près de 1 000 € au 3e.",roussel="Allocations dès le premier enfant, barème non précisé.",melenchon="Revalorisation de 10 % des allocations.",zemmour="Prestations familiales réservées aux Français.")),
Q("service-national","Jeunesse","Un service national obligatoire pour les jeunes ?",
 [("Oui, militaire / conscription obligatoire",S(lepen=1,philippe=1,retailleau=.5,melenchon=.5,glucksmann=0,attal=0)),
  ("Oui, civique obligatoire, militaire volontaire",S(glucksmann=1,attal=1,philippe=.5,melenchon=0,lepen=0)),
  ("Non, pas d'obligation",S(melenchon=0,lepen=0,glucksmann=0,philippe=0,attal=0,retailleau=0))],
 P(lepen="Service militaire obligatoire de 3 mois.",philippe="Service national obligatoire universel, option militaire ou civile.",retailleau="Retour d'un service national obligatoire, forme non précisée.",melenchon="Conscription citoyenne obligatoire de 9 mois, formation militaire initiale.",glucksmann="Service civique obligatoire de 10 mois, militaire volontaire.",attal="Service civique obligatoire d'un mois avant 25 ans.")),
Q("aides-plafond","Aides sociales","Faut-il plafonner le total des aides sociales non contributives ?",
 [("Oui, plafond à 70 % du SMIC net par adulte",S(retailleau=1,lepen=.5,zemmour=.5)),
  ("Réserver les aides non contributives aux Français",S(zemmour=1,lepen=1,retailleau=.5)),
  ("Non, revaloriser les minima et allocations",S(melenchon=.5,roussel=.5,retailleau=0,zemmour=0,lepen=0))],
 P(retailleau="Plafond 70 % du SMIC net, hors handicap/dépendance/vieillesse.",zemmour="Aides non contributives réservées aux Français.",lepen="Prestations aux étrangers après 5 ans de travail, priorité nationale.",melenchon="Revalorisation des allocations familiales de 10 %.",roussel="Pension au moins au SMIC, allocations dès le 1er enfant.")),
Q("salaires-indexation","Salaires","Les salaires doivent-ils être indexés sur l'inflation ?",
 [("Oui, indexation des salaires sur l'inflation",S(melenchon=1,roussel=1,lepen=0)),
  ("Hausses de salaire exonérées de cotisations",S(lepen=1,zemmour=.5,attal=.5)),
  ("Heures supplémentaires exonérées",S(philippe=1,retailleau=1,zemmour=.5))],
 P(melenchon="Indexation des salaires sur l'inflation.",roussel="Hausse salariale de 5 % et indexation.",lepen="Hausse de 10 % exonérée de cotisations patronales jusqu'à 3 SMIC.",philippe="Heures sup. exonérées d'impôt et cotisations.",retailleau="Heures sup. exonérées, baisse de cotisations.",attal="Baisse cotisations/CSG, plafond heures sup. supprimé.",zemmour="CSG d'activité supprimée, heures sup. exonérées.")),
Q("ia","Évolutions technologiques","Que faire face aux évolutions technologiques et à l'automatisation ?",
 [("Taxer l'automatisation pour financer la protection sociale",S(glucksmann=1,melenchon=0,roussel=0,zemmour=0)),
  ("Investir massivement dans les technologies européennes",S(philippe=1,attal=1,retailleau=1,glucksmann=.5,zemmour=0)),
  ("Déréguler, compter d'abord sur le privé",S(zemmour=1,lepen=.5,philippe=0,attal=0,retailleau=0))],
 P(glucksmann="Étendre le financement social à l'IA et aux robots.",philippe="Doubler la capacité de calcul en 5 ans, Buy European Tech Act.",attal="Plan France 2040 : 200 Md€ sur 10 ans, formation IA.",retailleau="Plan IA, doubler les ingénieurs IA, hébergement SecNumCloud.",zemmour="Déréguler massivement, robotique contre main-d'œuvre immigrée.",lepen="Miser sur l'IA, robots pour travaux pénibles.",melenchon="Mission de maîtrise de l'IA, taxe GAFAM renforcée, taxe IA spécifique non prononcée.",roussel="Numérique sous contrôle public, taxe IA spécifique non prononcée.")),
Q("vehicules-electriques","Automobile","Quelle politique pour les voitures électriques ?",
 [("Un million de petites voitures électriques aidées / leasing social",S(roussel=1,glucksmann=1,attal=.5,melenchon=.5)),
  ("TVA à 5,5 % sur les véhicules électriques",S(attal=1,roussel=.5,glucksmann=.5)),
  ("Revenir sur l'interdiction des thermiques neuves en 2035",S(lepen=1,zemmour=.5,melenchon=0,glucksmann=0,roussel=0,attal=0))],
 P(roussel="1 million de petits VE à moins de 10 000 € avec aides.",glucksmann="1 million de petites voitures électriques en leasing social à 100 €/mois.",attal="TVA VE à 5,5 % pendant 5 ans, leasing social étendu.",melenchon="Production française convertie à l'électrique d'ici 2032.",lepen="Revenir sur l'interdiction des thermiques neuves en 2035.",zemmour="Droits sur VE chinoises, 2035 non prononcé en 2026.")),
Q("zfe","Automobile / écologie","Faut-il supprimer les zones à faibles émissions (ZFE) ?",
 [("Oui, supprimer les ZFE",S(lepen=1,retailleau=1,zemmour=1)),
  ("Non, transition écologique avec aides",S(melenchon=.5,glucksmann=.5,attal=.5,lepen=0,retailleau=0,zemmour=0))],
 P(lepen="Supprimer les ZFE.",retailleau="Abroger les ZFE.",zemmour="Supprimer ZFE et restrictions de circulation.",melenchon="Conversion électrique de l'automobile française.",glucksmann="Leasing social voiture électrique.",attal="TVA VE réduite, leasing social.")),
Q("loyers","Logement","Faut-il encadrer les loyers ?",
 [("Oui, encadrement des loyers",S(melenchon=1,philippe=0)),
  ("Non, renforcer les droits des propriétaires",S(philippe=1,melenchon=0)),
  ("Garantie universelle des loyers pour jeunes / étudiants",S(attal=1,philippe=.5))],
 P(melenchon="Encadrement des loyers, 200 000 logements publics/an.",philippe="Contre l'encadrement des loyers, droits des propriétaires renforcés.",attal="Garantie universelle des loyers jeunes/étudiants, programmation logement.")),
Q("defense","Défense","Quel effort de défense ?",
 [("Fonds / effort européen commun massif",S(glucksmann=1,attal=1,philippe=1)),
  ("Diplomatie, refus de l'économie de guerre",S(roussel=1,melenchon=.5,glucksmann=0,attal=0,philippe=0)),
  ("Souveraineté nationale d'abord",S(lepen=.5,zemmour=.5,retailleau=.5,glucksmann=0,attal=0))],
 P(glucksmann="Fonds européen de défense de 500 Md€.",attal="Dissuasion nucléaire avancée comme parapluie européen.",philippe="Souveraineté européenne défense.",roussel="Refus de l'économie de guerre et de l'alignement OTAN.",melenchon="Cessez-le-feu Ukraine, sortie de l'OTAN dans l'accord coalition.",lepen="Europe des nations, arrêter l'aide financière à l'Ukraine.",retailleau="Soutien Ukraine, primauté du droit national.",zemmour="Europe des nations, cessez-le-feu négocié.")),
Q("immigration-legale","Immigration","L'immigration légale doit-elle être divisée par deux ?",
 [("Oui, diviser par deux l'immigration légale",S(philippe=1,attal=.5,lepen=.5,zemmour=.5,melenchon=0,glucksmann=0,roussel=0)),
  ("Quotas votés et système à points",S(attal=1,philippe=.5,melenchon=0,glucksmann=0,roussel=0)),
  ("Voies légales et régularisations",S(melenchon=1,glucksmann=1,roussel=1,philippe=0,attal=0,lepen=0,zemmour=0))],
 P(philippe="Moins de 200 000 titres/an, immigration légale divisée par deux.",attal="Système à points type Canada, quotas parlementaires.",melenchon="Régularisations, carte de séjour 10 ans.",glucksmann="Voies légales de travail, régulariser des travailleurs.",roussel="Voies légales et sécurisées, régulariser les travailleurs.",lepen="Fin droit du sol et regroupement familial par référendum.",zemmour="Immigration négative, −2 millions en 5 ans.")),
Q("semaine-4-jours","Travail","Expérimenter la semaine de 4 jours ?",
 [("Oui, expérimenter la semaine de 4 jours",S(attal=1,roussel=.5,melenchon=.5)),
  ("Aller vers 32 heures sans baisse de salaire",S(roussel=1,melenchon=.5,glucksmann=0,attal=0)),
  ("Travailler plus : heures sup. libres et exonérées",S(philippe=1,retailleau=1,zemmour=.5,attal=.5,roussel=0,melenchon=0))],
 P(attal="Expérimenter la semaine de 4 jours sans réduction du temps de travail.",roussel="32 heures comme horizon, semaine de 32 h sans baisse de salaire (programme repris).",melenchon="32 h métiers pénibles/nuit, généralisation négociée.",philippe="35 h non obligatoires, heures sup. exonérées.",retailleau="Sortir des 35 h en entreprise.",zemmour="Heures sup. exonérées, travailler plus.",glucksmann="Maintien de la durée actuelle du travail.")),
]
# David Lisnard (Nouvelle Énergie), ajouté le 20/12/2026.
# Scores par question, dans l'ordre des options ; None = non prononcé sur cette
# option (ni point gagné ni point perdu, exclu du dénominateur).
# Positions publiques 2026 relevées dans les sources datées du champ "sources"
# (L'Hémicycle fiche Lisnard, Le Rempart fiche maj 12/12/2026, programmes-2027
# 98 mesures sourcées Nouvelle Énergie, Repère 2027). Aucune position déduite :
# "prix" et "institutions" (49.3/proportionnelle) restent non prononcés.
LISNARD={
"smic":([0,1,.5],"Pas de hausse du SMIC imposée : augmenter le net en baissant cotisations et CSG des actifs (9,2 % → 6,2/6,6 % selon les annonces), 120 Md€ rendus en salaire net (oct.-déc. 2026)."),
"retraite":([0,0,1,0],"Âge légal à 65 ans, « impératif national urgent », 43,5 annuités citées (programme maj 27/11/2026, entretiens 22 et 26/11/2026)."),
"capitalisation":([1,0],"Étage de capitalisation collective obligatoire en complément d'un socle par répartition dès 65 ans (2026)."),
"nucleaire":([0,1],"Prolonger les réacteurs jusqu'à 60 ans, construire des EPR de nouvelle génération et des mini-réacteurs (2026)."),
"eoliennes":([0,1],"Fin des régimes de soutien spécifiques : renouvelables ramenés au droit commun, éolien/solaire choisis localement en autoconsommation, pas de financement du dernier appel d'offres éolien en mer (26/10/2026)."),
"immigration":([0,1,.5],"Titres de séjour divisés par huit, quotas de main-d'œuvre qualifiée, fin du droit du sol automatique, regroupement familial conditionné (ressources, intégration), référendum sur l'immigration (2026)."),
"ame":([0,1],"Supprimer l'AME, remplacée par une aide d'urgence limitée aux soins vitaux (2026)."),
"isf":([0,0,1],"Opposé à la taxe Zucman et à toute hausse d'impôt sur les très grandes fortunes ; supprimer l'IFI et les droits de succession en ligne directe (10/11/2026)."),
"heritage":([0,1],"Supprimer les droits de succession en ligne directe, donations libéralisées (10/11/2026)."),
"tva-energie":([0,0,1],"Pas de TVA énergie à 5,5 % (position relevée 18/09/2026) : suspendre les CEE carburant (−17 centimes/litre selon lui) et supprimer la part État de l'accise électricité (13/12/2026)."),
"prix":([None,None,None],"Pas de position connue sur le blocage des prix de première nécessité au 20/12/2026 : ni point gagné ni point perdu."),
"carburant":([0,1,0],"Suspendre six mois les certificats d'économies d'énergie sur les carburants, −17 centimes/litre selon lui ; refus des chèques carburant (sept.-oct. 2026)."),
"ecole-examen":([1,0,None],"Certificat de fin de primaire conditionnant l'entrée au collège (programme École, 2026)."),
"enseignants":([1,1,.5],"Enseignants +20 % en cinq ans sous conditions, autonomie des chefs d'établissement (recrutement, budget), fondamentaux le matin (2026)."),
"sante":([0,.5,None],"Pas de 100 % Sécu : assurance maladie mise en concurrence (panier de soins garanti, libre choix de l'assureur, couverture dès le premier euro possible), suppression des ARS, maisons de santé par canton, accès direct remboursé aux paramédicaux (2026)."),
"ric":([.5,1,.5],"Vrai référendum d'initiative populaire praticable et article 11 ouvert à tout sujet (discours de Bayeux, 17/06/2026) ; révocation des élus non prononcée."),
"institutions":([None,None,None],"Septennat, référendum élargi et provinces proposés (17/06/2026), mais pas de position précise retrouvée sur 49.3, proportionnelle ou nombre de parlementaires : ni point gagné ni point perdu."),
"ue":([0,1,0],"Réformer l'UE sans la quitter : compétences recentrées, primauté du droit national en matière migratoire, dérogation asile à la danoise, référendum d'arbitrage ; « souveraineté européenne » qualifiée d'oxymore (2026)."),
"ukraine":([1,0,0],"Soutien militaire à l'Ukraine, produire et livrer des armes/munitions pour que la Russie ne gagne pas (programme 2026, positions 2024-2025 réaffirmées)."),
"securite":([1,0,.5],"Peines planchers pour récidivistes, sanction dès la première infraction, fin des réductions automatiques, 20 000 places de prison, présence policière sur le terrain portée à 50 % (2026)."),
"travail":([0,0,1],"Sortir du « carcan rigide des 35 heures » : accord d'entreprise pouvant déroger à la durée légale à la hausse comme à la baisse (13/12/2026)."),
"logement-sru":([0,0,1],"Supprimer l'article 55 de la loi SRU (quotas de logements sociaux), remplacé le cas échéant par un objectif négocié avec les collectivités (2026)."),
"priorite-nationale":([.5,0,.5],"Prestations non contributives des étrangers conditionnées à cinq ans de résidence régulière (2026) ; pas de priorité nationale annoncée pour le logement social."),
"dette":([1,0],"200 Md€ d'économies, dont 80 Md€ la première année, dépense publique sous 50 % du PIB en dix ans (2026)."),
"fonctionnaires":([1,.5],"400 000 à 450 000 postes publics en moins en net, non-remplacements surtout administratifs, agents réaffectés au terrain (10/12/2026)."),
"famille":([.5,None,.5],"Allocation universelle de 150 €/mois dès le premier enfant, sans condition de ressources, prime de naissance 2 500 € (tribune 2025 reprise en 2026) ; allocations des étrangers conditionnées à cinq ans de résidence."),
"service-national":([1,0,0],"Service militaire obligatoire court, universel, en caserne et en uniforme, environ trois mois (position 2025 reprise dans les fiches 2026)."),
"aides-plafond":([.5,.5,0],"Allocation sociale unique plafonnée à un pourcentage du SMIC, pourcentage non chiffré, écart d'au moins 500 € avec un temps plein au plus bas salaire ; prestations non contributives des étrangers après cinq ans de résidence (2026)."),
"salaires-indexation":([None,.5,.5],"Indexation des salaires non prononcée ; hausse du net par baisse des cotisations/CSG, heures supplémentaires majorées de 10 % par défaut sans supplément de charges patronales (2026)."),
"ia":([0,1,.5],"Capacité française et européenne de production d'IA et de robots, amortissement accéléré de la robotique, simplification de la réglementation IA (nov.-déc. 2026) ; pas de taxe IA/robots."),
"vehicules-electriques":([None,None,.5],"Plutôt contre l'interdiction des thermiques neuves en 2035, critique du principe sans projet opérationnel détaillé (relevé déc. 2026) ; neutralité technologique des transports."),
"zfe":([1,0],"Supprimer les zones à faibles émissions par une loi dès l'arrivée au pouvoir (2026)."),
"loyers":([0,1,None],"Pas d'encadrement des loyers proposé : libérer le marché du logement, fiscalité locative allégée (flat tax 25 % évoquée), expulsion des squatteurs facilitée (2026)."),
"defense":([0,0,1],"Défense portée au-delà de 3 % du PIB, rester dans l'OTAN, refuser une armée européenne commune, moderniser la dissuasion nucléaire nationale (2025-2026)."),
"immigration-legale":([1,.5,0],"Titres de séjour divisés par huit, objectif inférieur à 100 000 entrées par an étudiants compris, quotas de main-d'œuvre qualifiée (2026)."),
"semaine-4-jours":([None,0,.5],"Semaine de 4 jours non prononcée ; durée du travail négociée en entreprise, heures supplémentaires sans supplément de charges patronales (2026)."),
}
for q in questions:
    scores,position=LISNARD[q["id"]]
    assert len(scores)==len(q["options"]),q["id"]
    for opt,s in zip(q["options"],scores):
        if s is not None: opt["scores"]["lisnard"]=s
    q["positions"]["lisnard"]=position
# Extension facultative : 36 questions supplémentaires (bloc 2), positions
# publiques vérifiées le 20/12/2026, sources datées dans extension.json.
# Parcours : résultat au bout des 36 premières, puis extension pour affiner
# (72 au total), un seul rédhibitoire par bloc de 36.
import os
for q in questions: q["block"]=1
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"extension.json")) as f:
    _ext=json.load(f)
assert len(questions)==36 and len(_ext["questions"])==36
assert len({q["id"] for q in questions+_ext["questions"]})==72
questions=questions+_ext["questions"]
# Monsieur X, le candidat providentiel : positions issues de son interview
# du 20/12/2026 (programme chiffré, solde estimé ~-2,9 Md€). Identité révélée
# seulement au résultat final dans l'interface. None = sujet non abordé dans
# l'interview : ni point gagné ni point perdu, exclu du dénominateur.
NPX="Sujet non abordé dans l'interview du candidat providentiel (20/12/2026) : ni point gagné ni point perdu."
NICOLAS={
"smic":([.5,0,0],"SMIC augmenté de 100 € net, autour de 1 530 € net (coût estimé ~4 Md€/an)."),
"retraite":([0,.5,.5,1],"Pas d'âge couperet : 43,5 annuités pour le taux plein, régimes spéciaux et carrières longues conservés, métiers pénibles pouvant partir plus tôt, départ anticipé possible avec pension dégressive."),
"nucleaire":([0,.5],"Maintien du nucléaire : prolonger le parc actuel, sans sortie ni grand programme de relance."),
"immigration":([.5,0,0],"Immigration de travail maintenue, avec possibilité de naturalisation pour ceux qui travaillent et cotisent en France."),
"isf":([1,.5,0],"Taxe sur les riches : rétablissement de l'ISF (rendement estimé ~+6 Md€/an)."),
"heritage":([1,0],"Augmentation des droits sur les très gros héritages (~+3 Md€/an)."),
"ecole-examen":([0,.5,0],"Refonte de l'école avec l'IA : apprendre à comprendre les questions et découvrir par soi-même, noter la démarche intellectuelle plutôt que le seul résultat (~1 Md€/an)."),
"enseignants":([.5,None,None],"Investir dans la refonte IA de l'école et la formation des enseignants à l'IA pédagogique."),
"sante":([0,1,0],"Médecine modernisée grâce aux évolutions technologiques et à des outils d'aide aux médecins, plus de médecins en milieu rural, protection maximale des malades reconnus et des personnes handicapées, participation modique des revenus décents aux rendez-vous, médicaments et hospitalisations pour renflouer la Sécu."),
"ric":([0,.5,1],"Référendums proposés par l'État, avec le coût de chaque mesure affiché et ce qu'elle empêcherait de financer ; vote par Internet sécurisé. Pas de référendum sur les grands principes du programme élu."),
"institutions":([0,None,.5],"Un État qui gouverne sur les grands principes, des Français rendus participants par des référendums chiffrés et le vote en ligne."),
"ue":([.5,0,1],"Europe active, notamment pour défendre l'Ukraine ; souveraineté européenne sur la défense et les technologies."),
"ukraine":([1,0,0],"Défendre l'Ukraine au niveau de l'Europe, aide importante maintenue au niveau actuel."),
"securite":([1,1,.5],"Lutter contre la petite délinquance : peines réellement exécutées, prison ou travaux d'intérêt collectif, construire des prisons pour que même les petites peines soient appliquées, police de proximité renforcée."),
"travail":([0,.5,.5],"Surtout pas baisser le temps de travail : passer à 36 heures, RTT conservés mais réduits d'autant."),
"priorite-nationale":([0,.5,.5],"Pas de priorité nationale absolue pour le logement social : l'ancienneté d'abord (un étranger qui attend depuis 3 ans avant un Français depuis 6 mois), petite priorité nationale possible à situation égale."),
"dette":([.5,.5],"Programme chiffré mesure par mesure, solde estimé ~-2,9 Md€ : grosses économies grâce aux évolutions technologiques et à la simplification, recettes ISF et très gros héritages."),
"fonctionnaires":([1,.5],"Grosse réduction des postes rendus inutiles grâce aux évolutions technologiques, simplification de toutes les procédures administratives, économies progressives (~+8 Md€/an à terme)."),
"famille":([1,.5,0],"Allocation familiale dès le premier enfant, supprimée au-dessus de 6 000 € nets par mois pour un couple (net ~-1 Md€)."),
"ia":([0,1,0],"Moderniser grâce aux évolutions technologiques, investir dans les filières d'avenir sans taxer l'automatisation ; à l'école, apprendre à utiliser l'IA intelligemment."),
"zfe":([1,0],"Pas de ZFE ; très gros effort de l'État sur la voiture électrique, aides et bornes de recharge."),
"defense":([.5,0,.5],"Budget de l'armée augmenté, priorité aux systèmes défensifs modernes et aux technologies de défense, forteresse défensive sans forcément plus de militaires (~-15 Md€/an)."),
"immigration-legale":([0,0,.5],"Immigration de travail maintenue et voies légales pour travailler, naturalisation des cotisants."),
"semaine-4-jours":([0,0,.5],"Travailler plus : semaine de 36 heures, RTT réduits."),
"ext-a-deserts-medicaux":([0,1,.5],"Promouvoir plus de médecins dans les milieux ruraux, incitations et modernisation de la médecine grâce aux outils technologiques d'aide aux médecins."),
"ext-a-prison-narcotrafic":([1,.5,.5],"Construire des prisons pour que même les petites peines soient exécutées, ou travaux d'intérêt collectif."),
"ext-a-laicite-voile-sport":([0,.5,1],"Laïcité stricte : aucun voile à l'école."),
"chomage-rsa-activite":([.5,0,.5],"Inciter très fortement à la reprise d'emploi : cumuler presque chômage et salaire pendant quelques mois (ex. 1 500 € de chômage + emploi à 500-600 €) plutôt que punir le retour au travail."),
"industrie-relocalisation":([.5,.5,0],"État volontariste sur les filières d'avenir : voiture électrique, technologies et industrie française."),
"alimentation-cantines-ultra-transformes":([.5,1,.5],"Augmenter le budget pour de bons produits dans toutes les cantines de France, en privilégiant l'agriculture locale (~1 Md€/an)."),
"grand-age-dependance-ehpad":([.5,None,None],"Défendre au mieux les personnes malades, handicapées ou en difficulté."),
"handicap-aah-accessibilite":([1,.5,.5],"Protection maximale des personnes handicapées et en difficulté, simplification administrative grâce aux évolutions technologiques."),
"justice-mineurs":([.5,.5,None],"Petite délinquance : peines réellement exécutées, prison ou travaux d'intérêt collectif."),
"reconnaissance-faciale-cameras":([0,.5,.5],"Outils technologiques et sécurité au service de l'État, y compris vote par Internet sécurisé."),
"dissuasion-nucleaire-otan":([0,.5,.5],"Défense renforcée, systèmes défensifs modernes, Ukraine défendue au niveau européen."),
"schengen-frontieres":([.5,.5,0],"Immigration de travail maintenue dans un cadre européen actif."),
}
for q in questions:
    if q["id"] in NICOLAS:
        scores,position=NICOLAS[q["id"]]
        assert len(scores)==len(q["options"]),q["id"]
        for opt,s in zip(q["options"],scores):
            if s is not None: opt["scores"]["monsieur-x"]=s
        q["positions"]["monsieur-x"]=position
    else:
        q["positions"]["monsieur-x"]=NPX
# Options intermédiaires / nuances ajoutées le 20/12/2026 à la demande de
# Nicolas : les réponses existantes ne couvraient pas certains cas (ex. SMIC
# +100 € sans baisse de CSG). Ajoutées en fin de liste pour ne pas décaler
# les index des réponses déjà enregistrées. Scores 1 / 0,5 / 0, absent = non
# prononcé. Chaque option porte sa note budget.
EXTRA={
"smic":[("SMIC +100 € net environ (vers 1 530 €), sans baisse de CSG",S(**{"monsieur-x":1,"melenchon":.5,"glucksmann":.5,"roussel":.5,"lepen":0,"philippe":0,"attal":0,"retailleau":0,"zemmour":0,"lisnard":0}),"Coût estimé ~3 à 5 Md€/an pour l'État (compensation des allègements de charges), soit ~0,5 à 0,8 % du budget de l'État."),
("Baisser les cotisations patronales sans toucher à la CSG ni au SMIC",S(attal=.5,retailleau=.5,philippe=.5,lepen=.5,lisnard=.5,melenchon=0,roussel=0,glucksmann=0,zemmour=0,**{"monsieur-x":0}),"Chaque point de cotisations patronales en moins coûte environ 4 à 6 Md€/an de recettes sociales à compenser, selon le périmètre.")],
"retraite":[("43,5 annuités, régimes spéciaux et carrières longues conservés, départ anticipé dégressif",S(**{"monsieur-x":1,"attal":.5,"philippe":.5,"lisnard":.5,"retailleau":.5,"zemmour":.5,"lepen":0,"melenchon":0,"glucksmann":0,"roussel":0}),"Quasi neutre à terme si la décote du départ anticipé est bien calibrée ; coût des régimes spéciaux et de la pénibilité estimé ~2 Md€/an.")],
"capitalisation":[("Socle par répartition + capitalisation facultative aidée, sans obligation",S(philippe=.5,attal=.5,retailleau=.5,lepen=.5,glucksmann=.5,melenchon=0,roussel=0,zemmour=0,lisnard=.5),"Coût public faible : avantages fiscaux de l'épargne retraite, de l'ordre de 1 à 2 Md€/an selon l'ampleur.")],
"nucleaire":[("Maintenir le parc actuel sans sortie ni grand programme de nouveaux réacteurs",S(**{"monsieur-x":1,"glucksmann":.5,"roussel":.5,"philippe":.5,"attal":.5,"retailleau":.5,"lepen":.5,"zemmour":.5,"lisnard":.5,"melenchon":0}),"Prolongation des réacteurs : ~2 à 3 Md€/an d'investissement, surtout EDF/facture, ~1 Md€/an pour l'État par prudence.")],
"eoliennes":[("Ni développement massif ni arrêt brutal : renouvelables au droit commun, choix local",S(lisnard=1,retailleau=.5,philippe=.5,attal=.5,glucksmann=.5,roussel=.5,melenchon=0,lepen=0,zemmour=0),"Soutien public ramené vers 0 à 1 Md€/an, contre 1 à 2 Md€/an de soutien actuel selon les prix de l'électricité.")],
"immigration":[("Immigration de travail maintenue, naturalisation des cotisants, contrôle des autres flux",S(**{"monsieur-x":1,"glucksmann":.5,"roussel":.5,"attal":.5,"philippe":.5,"melenchon":.5,"lepen":0,"zemmour":0,"retailleau":0,"lisnard":0}),"À peu près neutre budgétairement : les travailleurs cotisent ; la politique d'immigration elle-même coûte ~6,6 Md€/an (Cour des comptes).")],
"ame":[("AME recentrée sur les soins essentiels et la prévention, sans tout supprimer",S(melenchon=.5,lepen=.5,retailleau=.5,zemmour=.5,lisnard=.5),"AME actuelle ~1,2 Md€/an ; un recentrage économiserait quelques centaines de millions, avec un risque de soins urgents plus coûteux ensuite.")],
"heritage":[("Augmenter seulement les très gros héritages, protéger petits héritages et résidence principale",S(**{"monsieur-x":1,"glucksmann":1,"melenchon":.5,"roussel":.5,"lepen":.5,"philippe":0,"attal":0,"retailleau":0,"zemmour":0,"lisnard":0}),"Recette estimée ~2 à 4 Md€/an selon le seuil, à comparer aux ~17 Md€/an actuels de droits de succession.")],
"prix":[("Encadrer les marges et négocier les prix, sans blocage général",S(glucksmann=1,melenchon=.5,roussel=.5,lepen=0),"Quasi neutre pour l'État : coût de contrôle de quelques dizaines de millions, effet surtout sur les marges des distributeurs.")],
"ecole-examen":[("Refonte avec l'IA : comprendre les questions, découvrir, noter la démarche intellectuelle",S(**{"monsieur-x":1,"glucksmann":.5,"attal":.5,"philippe":.5}),"~0,8 à 1 Md€/an (formation des enseignants, outils IA sécurisés, refonte des évaluations), ~1,5 % du budget de l'Éducation nationale.")],
"enseignants":[("Former les enseignants à l'IA pédagogique et noter la démarche, pas seulement le résultat",S(**{"monsieur-x":1,"glucksmann":.5,"attal":.5,"philippe":.5,"roussel":.5}),"~0,8 à 1 Md€/an, dont ~200 M€/an de formation et 300 à 500 M€/an d'outils pour 12 millions d'élèves.")],
"sante":[("Protéger malades et handicapés, participation modique des revenus décents, outils technologiques et médecins ruraux",S(**{"monsieur-x":1,"philippe":.5,"attal":.5,"retailleau":.5,"lisnard":.5,"glucksmann":.5,"melenchon":0,"roussel":0}),"Net estimé +2,5 Md€/an : participation modique +3 à 6 Md€, moins ~1,5 Md€ d'outils technologiques d'aide aux médecins et de lutte contre les déserts médicaux.")],
"ric":[("Référendums proposés par l'État, coût de la mesure affiché, vote par Internet sécurisé",S(**{"monsieur-x":1,"attal":.5,"philippe":.5,"retailleau":.5,"lepen":.5,"zemmour":.5,"lisnard":.5,"glucksmann":.5,"melenchon":0,"roussel":0}),"Plateforme sécurisée et scrutins réguliers : ~100 à 200 M€/an, comparable à un scrutin papier national (~150 M€).")],
"institutions":[("Garder la Ve, rendre les Français participants : référendums chiffrés et vote en ligne",S(**{"monsieur-x":1,"attal":.5,"philippe":.5,"lisnard":.5,"melenchon":0,"glucksmann":0,"roussel":0}),"~100 à 200 M€/an de plateforme et de scrutins, quasi neutre à l'échelle du budget de l'État.")],
"securite":[("Police de proximité ET peines réellement exécutées, prisons construites, travaux d'intérêt collectif",S(**{"monsieur-x":1,"lepen":.5,"philippe":.5,"retailleau":.5,"zemmour":.5,"attal":.5,"glucksmann":.5,"roussel":.5,"melenchon":0,"lisnard":.5}),"~1,2 Md€/an : 15 000 places de prison, 10 000 policiers de proximité, encadrement des travaux d'intérêt collectif.")],
"travail":[("Passer à 36 heures, RTT conservés mais réduits d'autant",S(**{"monsieur-x":1,"philippe":.5,"retailleau":.5,"attal":.5,"zemmour":.5,"lisnard":.5,"glucksmann":0,"melenchon":0,"roussel":0}),"Économie estimée ~4 Md€/an : moins de recrutements publics, plus d'activité et de cotisations.")],
"logement-sru":[("Objectifs de logements sociaux négociés localement, sans quota uniforme ni abrogation",S(retailleau=1,lisnard=.5,attal=.5,glucksmann=.5,melenchon=0,roussel=0,lepen=0,zemmour=0),"Quasi neutre : c'est une règle d'urbanisme ; le coût vient des aides à la construction, pas du quota lui-même.")],
"priorite-nationale":[("Ancienneté d'abord, petite priorité nationale seulement à situation égale",S(**{"monsieur-x":1,"glucksmann":.5,"roussel":.5,"retailleau":.5,"melenchon":.5,"philippe":.5,"attal":.5,"lisnard":.5,"lepen":0,"zemmour":0}),"Zéro coût direct : règle d'attribution des logements et aides existants.")],
"dette":[("Mix : économies grâce aux évolutions technologiques et à la simplification + recettes ciblées sur les plus riches",S(**{"monsieur-x":1,"attal":.5,"philippe":.5,"lisnard":.5,"glucksmann":.5,"melenchon":.5,"roussel":.5,"lepen":.5,"retailleau":.5,"zemmour":.5}),"Objectif d'équilibre progressif : les intérêts de la dette coûtent déjà ~60 Md€/an, plus que l'Éducation nationale.")],
"fonctionnaires":[("Réduire les postes rendus inutiles grâce aux évolutions technologiques, simplifier les procédures, réaffecter au terrain",S(**{"monsieur-x":1,"lisnard":1,"philippe":.5,"attal":.5,"retailleau":.5,"zemmour":.5,"glucksmann":.5,"lepen":.5,"melenchon":0,"roussel":0}),"Économie nette estimée ~8 Md€/an à terme (300 000 postes non remplacés sur un quinquennat, moins l'investissement dans la modernisation).")],
"famille":[("Dès le premier enfant, mais supprimée au-dessus de 6 000 € nets par mois pour un couple",S(**{"monsieur-x":1,"philippe":.5,"retailleau":.5,"roussel":.5,"melenchon":.5,"lisnard":.5,"zemmour":0}),"Net ~-1 Md€/an : allocation dès le 1er enfant (~3 à 5 Md€) largement financée par la suppression au-dessus de 6 000 € (~2 à 3 Md€).")],
"aides-plafond":[("Plafond d'aides avec exceptions handicap, dépendance, et incitation forte au travail",S(retailleau=.5,lepen=.5,zemmour=.5,lisnard=.5,melenchon=0,roussel=0),"Économie de 1 à 3 Md€/an selon le niveau du plafond et les exceptions, sur ~15 Md€ de RSA.")],
"salaires-indexation":[("Hausse ciblée des bas salaires (+100 € au SMIC) sans indexation générale",S(**{"monsieur-x":1,"melenchon":.5,"glucksmann":.5,"roussel":.5,"lepen":.5,"attal":.5,"zemmour":0,"lisnard":0}),"~3 à 5 Md€/an pour l'État, contre des dizaines de milliards pour une indexation générale des salaires.")],
"ia":[("Moderniser les services publics grâce aux évolutions technologiques, investir sans taxer l'automatisation",S(**{"monsieur-x":1,"philippe":1,"attal":1,"retailleau":.5,"lisnard":.5,"glucksmann":.5,"zemmour":.5,"lepen":.5,"melenchon":.5,"roussel":.5}),"Investissement public de quelques Md€/an dans la modernisation, avec économies attendues sur l'administration (~8 Md€/an à terme) ; à l'école, usage pédagogique de l'IA.")],
"vehicules-electriques":[("Très gros effort sur la voiture électrique : aides, bornes, production française, État volontariste",S(**{"monsieur-x":1,"lisnard":.5,"lepen":.5,"zemmour":.5,"attal":.5,"philippe":.5,"melenchon":0,"glucksmann":0,"roussel":0}),"~1 Md€/an d'aides, bornes et soutien à la filière électrique. À terme, l'évolution des aides à la conduite et de l'autonomie des véhicules peut aussi réduire les accidents, donc des coûts de santé et d'assurance, économies possibles non comptées ici.")],
"zfe":[("Supprimer les ZFE, mais aider la transition : leasing social et voiture électrique",S(**{"monsieur-x":1,"lepen":.5,"retailleau":.5,"zemmour":.5,"glucksmann":.5,"attal":.5,"melenchon":0,"lisnard":.5}),"Suppression des ZFE quasi neutre ; aides à la transition 1 à 2 Md€/an selon l'ampleur.")],
"loyers":[("Encadrer les loyers seulement en zone très tendue, garantie pour les jeunes",S(melenchon=.5,attal=.5,philippe=.5),"Quasi neutre pour l'État : régulation, plus garantie des loyers de quelques centaines de millions selon le périmètre.")],
"defense":[("Systèmes défensifs modernes, forteresse défensive, budget augmenté sans forcément plus de militaires",S(**{"monsieur-x":1,"retailleau":.5,"lisnard":.5,"philippe":.5,"attal":.5,"lepen":.5,"zemmour":.5,"glucksmann":.5,"melenchon":0,"roussel":0}),"Passer de ~50 à ~65 Md€/an : -15 Md€/an, le plus gros poste du programme du candidat providentiel.")],
"immigration-legale":[("Immigration de travail maintenue et encadrée, naturalisation des cotisants",S(**{"monsieur-x":1,"glucksmann":.5,"roussel":.5,"attal":.5,"philippe":.5,"melenchon":.5,"lepen":0,"zemmour":0,"lisnard":0}),"À peu près neutre : cotisations des travailleurs contre coût de la politique d'immigration (~6,6 Md€/an).")],
"semaine-4-jours":[("Semaine de 36 heures, RTT réduits, plutôt que 4 jours ou 32 heures",S(**{"monsieur-x":1,"philippe":.5,"retailleau":.5,"zemmour":.5,"lisnard":.5,"attal":0,"roussel":0,"melenchon":0,"glucksmann":0}),"Économie estimée ~4 Md€/an pour les finances publiques.")],
"ext-a-cannabis":[("Dépénaliser l'usage sans légaliser la vente, sanctionner le trafic",S(glucksmann=.5,melenchon=.5,roussel=.5,lepen=0,zemmour=0,retailleau=0),"Quasi neutre à légèrement positif : moins de procédures pour usage, pas de recette de vente légale.")],
"ext-a-audiovisuel-public":[("Réformer et recentrer l'audiovisuel public sans le privatiser",S(philippe=.5,attal=.5,retailleau=.5,lisnard=.5,melenchon=0,glucksmann=0),"Budget audiovisuel public ~4 Md€/an ; un recentrage pourrait économiser quelques centaines de millions.")],
"chomage-rsa-activite":[("Cumuler presque chômage et salaire quelques mois pour inciter à reprendre un emploi",S(**{"monsieur-x":1,"attal":.5,"philippe":.5,"lisnard":.5,"glucksmann":.5,"melenchon":.5,"roussel":.5,"retailleau":0,"lepen":0,"zemmour":0}),"Coût ~2 Md€/an à court terme, récupéré ensuite en cotisations si les reprises sont durables : net estimé +1 Md€/an.")],
"alimentation-cantines-ultra-transformes":[("Bons produits locaux dans toutes les cantines, +1 € par repas, sans gratuité générale",S(**{"monsieur-x":1,"glucksmann":.5,"melenchon":.5,"roussel":.5,"lepen":.5,"retailleau":.5,"lisnard":.5}),"~1 Md€/an : 1 milliard de repas de cantine par an, +1 € par repas pour la qualité et le local.")],
}
# Explications budget par question (budget.json, rédigé le 20/12/2026) :
# panneau dépliable 💶 avant le choix, note par option. Ordres de grandeur
# estimés, hypothèses et limites indiquées, budget de l'État ~600 Md€.
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"budget.json")) as f:
    _budget=json.load(f)
for q in questions:
    b=_budget.get(q["id"]); assert b,q["id"]
    assert len(b["options"])==len(q["options"]),q["id"]
    q["budget"]=b["budget"]
    for opt,note in zip(q["options"],b["options"]): opt["budgetNote"]=note
for q in questions:
    for label,scores,note in EXTRA.get(q["id"],[]):
        q["options"].append({"label":label,"scores":scores,"budgetNote":note})
data={"updated":"20 décembre 2026","disclaimer":"Aide ludique à la réflexion, pas une consigne de vote. Programmes évolutifs, vérifier les sources.",
"candidates":[dict({"id":i,"name":n,"party":p,"photo":"photos/"+i+".jpg"},
  **({"mystery":True,"budget":"Programme chiffré mesure par mesure : solde estimé ~-2,9 Md€ par an, quasiment équilibré."} if i=="monsieur-x" else {})) for i,n,p in C],"questions":questions,
"sources":[
 {"name":"L'Hémicycle, fiches candidats, maj 19/12/2026","url":"https://lhemicycle.com/candidat/marine-le-pen/"},
 {"name":"Programme L'Avenir en commun, 5e édition 06/11/2026 (relevé)","url":"https://programmepresidentielle.fr/presidentielle-2027/candidats/jean-luc-melenchon/"},
 {"name":"Tracker 2027, pages Glucksmann / Mélenchon, crawl 19/12/2026","url":"https://tracker-2027.vercel.app/candidats/glucksmann.html"},
 {"name":"Le Rempart, programmes Roussel / Glucksmann / Zemmour, relevés déc. 2026","url":"https://www.le-rempart.org/presidentielle-2027/fabien-roussel"},
 {"name":"Le Figaro, temps de travail dans la campagne, 16/12/2026","url":"https://www.lefigaro.fr/social/du-travailler-plus-aux-32-heures-comment-le-temps-de-travail-s-invite-dans-la-campagne-presidentielle-20261216"},
 {"name":"Le Monde, IA des candidats, débat 04/12/2026","url":"https://www.lemonde.fr/politique/article/2026/12/04/presidentielle-2027-les-candidats-s-accordent-sur-le-besoin-d-une-ia-souveraine-malgre-quelques-divergences_6818293_823448.html"},
 {"name":"L'Hémicycle, fiche David Lisnard, crawl 20/12/2026","url":"https://lhemicycle.com/candidat/david-lisnard/"},
 {"name":"Le Rempart, programme David Lisnard, fiche maj 12/12/2026","url":"https://www.le-rempart.org/presidentielle-2027/david-lisnard"},
 {"name":"Programmes 2027, David Lisnard, 98 mesures sourcées Nouvelle Énergie, consulté 20/12/2026","url":"https://programmes-2027.fr/candidats/lisnard/?nouveautes=1"},
 {"name":"Repère 2027, programme David Lisnard thème par thème, consulté 20/12/2026","url":"https://repere2027.fr/programmes/david-lisnard/"},
 {"name":"Monsieur X, le candidat providentiel : interview programme du 20/12/2026, mesures chiffrées, solde estimé ~-2,9 Md€","url":""}
]}

# Fiches budget par candidat (candidat-budgets.json, chiffrages programmes/
# presse relevés le 20/12/2026) : dépenses, recettes/économies annoncées
# (reprendre l'argent sur quoi), solde estimé, trou non financé, sources.
# Recette non annoncée = "non précisé", jamais inventée.
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"candidat-budgets.json")) as f:
    _cb=json.load(f)
_cb["monsieur-x"]={"depenses":"Mesures chiffrées une à une dans son interview : SMIC +100 € (~4 Md€), systèmes défensifs modernes (~15 Md€), prisons et police de proximité (~1,2 Md€), école IA (~1 Md€), cantines locales (~1 Md€), allocation 1er enfant nette (~1 Md€), voiture électrique (~1 Md€).","recettes":"ISF rétabli (~+6 Md€), très gros héritages (~+3 Md€), postes réduits grâce aux évolutions technologiques et simplification (~+8 Md€ à terme), semaine de 36 heures (~+4 Md€), participation santé modique nette (~+2,5 Md€), cumul chômage-salaire (~+1 Md€ à terme).","solde":"Solde estimé ~-2,9 Md€/an, soit ~0,5 % du budget de l'État (~600 Md€) : quasiment équilibré.","trou":"Trou résiduel ~2,9 Md€/an assumé dans le chiffrage ; hypothèses prudentes, économies de modernisation progressives et non immédiates.","sources":"Interview programme du candidat providentiel, 20/12/2026, chiffrages mesure par mesure en ordres de grandeur."}
for cand in data["candidates"]:
    assert cand["id"] in _cb,cand["id"]
    cand["budgetSheet"]=_cb[cand["id"]]
_seen={(x["name"],x["url"]) for x in data["sources"]}
for x in _ext["sources"]:
    if (x["name"],x["url"]) not in _seen:
        data["sources"].append(x); _seen.add((x["name"],x["url"]))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"data.json"),'w') as f: json.dump(data,f,ensure_ascii=False,indent=1)
print(len(questions),'questions')
