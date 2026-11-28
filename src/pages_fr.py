# French pages (/fr). Standard French for France, Belgium, Switzerland and Canada.
from content_v2 import S_MDN

NOTE_HASARD = ("Wheelova utilise la fonction `crypto.getRandomValues()` de votre navigateur. Selon MDN, les navigateurs l'implémentent comme un "
               "générateur pseudo-aléatoire cryptographiquement sûr, alimenté par l'entropie du système : le même type de source que celui utilisé "
               "pour les fonctions de sécurité. En pratique, il est imprévisible, même s'il ne s'agit pas d'un appareil physique de « vrai hasard ».")

PALETTE = ["#6E56F0", "#E11D48", "#F59E0B", "#16A34A", "#2563EB", "#DB2777", "#0D9488", "#EA580C"]
PRENOMS = ["Emma", "Lucas", "Chloé", "Hugo", "Léa", "Louis", "Manon", "Gabriel", "Inès", "Jules"]

JS = {  # strings used by app.js
 "add2": "Ajoutez au moins deux options", "spinning": "La roue tourne…", "winner": "GAGNANT", "pop": "NOUS AVONS UN GAGNANT !",
 "empty": "Ajoutez des options", "add2share": "Ajoutez au moins deux options pour partager", "copied": "Copié",
 "copy": "Copier", "copy_embed": "Copier le code", "share_title": "PARTAGER CETTE ROUE", "embed_title": "INTÉGRER CETTE ROUE",
 "long": "La liste est longue, donc le lien aussi ({n} caractères). Il fonctionne, mais certaines messageries peuvent le couper.",
 "iframe_title": "Faites tourner la roue – Wheelova", "credit_pre": "Roue par",
 "fs": "Plein écran", "exitfs": "Quitter le plein écran", "openmenu": "Ouvrir le menu", "closemenu": "Fermer le menu",
 "todark": "Passer en mode sombre", "tolight": "Passer en mode clair",
 "cleared": "Liste effacée.", "m_wheel": "Roue", "m_option": "Choix", "m_max": "6 roues maximum", "m_add": "+ Ajouter une roue", "m_spin": "Faire tourner", "m_spinbtn": "TOURNER", "removedw": "« {w} » a été retiré de la roue.", "imported": "{n} entrées importées.", "impcut": "Seules les 2 000 premières ont été conservées.", "impempty": "Aucune entrée trouvée dans ce fichier.", "impbig": "Ce fichier est trop volumineux (5 Mo maximum).", "impxls": "Enregistrez d'abord la feuille au format CSV, ou copiez la colonne et collez-la.", "col": "Colonne",
 "nrange": "Indiquez une plage où « À » est plus grand que « De ».", "nmax": "500 nombres maximum par roue.",
 "replaced": "Liste remplacée.", "kept": "Roue partagée enregistrée comme votre liste.",
 "csv_spin": "Tour", "csv_winner": "Gagnant", "csv_time": "Heure", "load": "Ouvrir", "loaded": "Ouverte", "del": "Supprimer", "deleted": "Supprimée",
 "needname": "Donnez d'abord un nom à cette roue.", "updated": "Mise à jour", "saved": "Enregistrée", "full": "Vous pouvez enregistrer jusqu'à 50 roues. Supprimez-en une d'abord.",
}

NAV_FR = [("fr", "Roue aléatoire"), ("", "English"), ("es", "Español")]

FR = [
{
 "slug": "fr", "updated": "2026-11-28", "en": "", "key": "fr_home", "nav": "Roue aléatoire", "palette": PALETTE,
 "title": "Roue de la chance – Roue aléatoire gratuite en ligne | Wheelova",
 "description": "Roue de la chance gratuite : écrivez des prénoms ou des choix, faites tourner la roue aléatoire et obtenez un résultat équitable. Sans inscription.",
 "h1": "Roue de la chance", "subhead": "Une roue de la chance gratuite : écrivez vos choix, faites tourner la roue et laissez le hasard décider.",
 "entries": PRENOMS,
 "variants": [{"label": "10 prénoms", "entries": PRENOMS}, {"label": "Oui / Non", "entries": ["Oui", "Non"]}, {"label": "Nombres 1–10", "entries": [str(i) for i in range(1, 11)]},
   {"label": "On mange quoi ?", "entries": ["Pizza", "Crêpes", "Burger", "Sushi", "Pâtes", "Raclette", "Salade", "Couscous"]}],
 "howTo": ["Écrivez ou collez vos choix, un par ligne.", "Appuyez sur TOURNER (ou sur la barre d'espace).", "Lisez le résultat dans la fenêtre. Activez « Retirer le gagnant » pour éviter les répétitions."],
 "sections": [
  {"h2": "Roue aléatoire gratuite en ligne", "body":
   "Cette roue de la chance en ligne fonctionne tout de suite, sans compte ni téléchargement : écrivez vos prénoms ou vos choix, un par ligne, puis appuyez sur **TOURNER**. "
   "C'est à la fois une roue aléatoire et une roue de la chance : chaque part a la même taille, donc chaque choix a exactement la même probabilité de sortir. "
   "Elle convient aussi bien à la classe qu'aux tirages au sort, aux soirées ou aux petites décisions du quotidien, sur ordinateur comme sur téléphone."},
  {"h2": "Qu'est-ce qu'une roue aléatoire ?", "body":
   "Une roue aléatoire, aussi appelée roue du hasard ou roue de la chance, est une roue divisée en parts égales, une pour chaque choix que vous écrivez. Quand elle tourne, elle s'arrête au hasard sur l'une d'elles. Comme tout le monde voit la roue tourner, le résultat paraît juste : personne ne peut dire que le choix était arrangé.\n\n" + NOTE_HASARD},
  {"h2": "À quoi sert-elle ?", "body":
   "**En classe :** choisir qui répond, l'ordre des exposés ou les groupes. Activez « Retirer le gagnant » pour que chaque élève passe une fois.\n\n"
   "**Tirages au sort et concours :** collez la liste des participants (ou importez un fichier CSV) et faites tourner la roue en direct. Exportez ensuite l'ordre des gagnants en CSV pour garder une trace.\n\n"
   "**Décisions du quotidien :** que manger ce soir, quel film regarder, qui fait la vaisselle.\n\n"
   "**Jeux et soirées :** défis, gages, tours de parole ou petits lots."},
  {"h2": "Probabilités : la roue est-elle équitable ?", "body":
   "Toutes les parts ont la même taille, donc chaque choix a une probabilité de **1 ÷ nombre de choix** :\n\n"
   "| Choix | Probabilité de chacun |\n|---|---|\n| 2 | 50 % |\n| 4 | 25 % |\n| 6 | 16,7 % |\n| 10 | 10 % |\n| 20 | 5 % |\n\n"
   "Pour qu'un choix sorte plus souvent, écrivez-le deux fois : avec « Oui, Oui, Non », le Oui a 2 chances sur 3 (environ 67 %). Qu'un même choix sorte deux fois de suite est normal, car chaque tour est indépendant du précédent. Nous avons testé le code de la roue sur 1 000 000 de tours par roue : les résultats et les données brutes sont publiés dans notre [étude d'équité](/is-the-wheel-random) (en anglais)."},
  {"h2": "Personnaliser votre roue", "body":
   "- **Couleurs :** dans **Réglages**, choisissez une palette (pastel, océan, coucher de soleil, forêt, niveaux de gris, adaptée aux daltoniens) ou vos propres couleurs.\n"
   "- **Vitesse et message :** réglez la vitesse de rotation et le titre de la fenêtre du gagnant.\n"
   "- **Listes enregistrées :** gardez une liste par classe ou par groupe sous **Mes roues enregistrées**.\n"
   "- **Partager et intégrer :** envoyez votre roue par lien, ou intégrez-la à votre site ou à OBS pour un direct."},
  {"h2": "Pas le jeu télévisé", "body":
   "Beaucoup de gens cherchent « roue de la chance » ou « roue de la fortune ». Wheelova est un outil indépendant, sans lien avec ces jeux télévisés : c'est une roue que vous remplissez vous-même, pour tirer au sort, décider ou jouer."},
  {"h2": "Vos choix restent privés", "body":
   "Ce que vous écrivez est enregistré dans votre navigateur, sur votre appareil, et n'est pas envoyé à nos serveurs. Si vous créez un lien de partage, les choix voyagent à l'intérieur du lien : toute personne qui l'a peut les lire, alors évitez de partager des listes privées."}
 ],
 "faq": [
  {"q": "Comment faire une roue de la chance ?", "a": "1. Écrivez vos choix dans la liste, un par ligne (ou importez un fichier CSV). 2. Choisissez éventuellement des couleurs dans Réglages. 3. Appuyez sur TOURNER : la roue de la chance s'arrête au hasard sur un choix. Pour la garder, enregistrez-la sous Mes roues enregistrées ou créez un lien de partage."},
  {"q": "La roue aléatoire est-elle vraiment due au hasard ?", "a": "Oui. Elle utilise le générateur cryptographiquement sûr de votre navigateur, et chaque tour est indépendant du précédent."},
  {"q": "Est-ce gratuit ? Faut-il s'inscrire ?", "a": "C'est gratuit et sans compte. Vos choix sont enregistrés dans votre navigateur."},
  {"q": "Comment éviter qu'un même choix sorte deux fois ?", "a": "Activez « Retirer le gagnant après chaque tour », ou appuyez sur « Retirer de la roue » dans la fenêtre du résultat."},
  {"q": "Combien de choix puis-je ajouter ?", "a": "Autant que vous voulez. Le texte rétrécit quand la liste s'allonge ; jusqu'à environ 50 choix restent lisibles sur un projecteur."},
  {"q": "Puis-je l'utiliser pour un tirage au sort ?", "a": "Oui. Faites tourner la roue en direct pour que tout le monde voie le résultat. Les règles des jeux-concours varient selon les pays : vérifiez celles qui s'appliquent à vous."},
  {"q": "Est-ce que ça marche sur mobile ?", "a": "Oui, dans tout navigateur récent, sans rien installer. Vous pouvez aussi l'ajouter à l'écran d'accueil de votre téléphone."}
 ],
 "related": [],
 "sources": [S_MDN],
},
]

# ================= French tool pages (Weak-pages Phase 3b, Nov 28 2026) =================
NAV_FR[:] = [("fr/roue-des-noms", "Roue des noms"), ("fr/roue-oui-non", "Oui ou non"), ("fr/roue-des-decisions", "Décisions"), ("fr", "Roue de la chance"), ("", "English"), ("es", "Español")]
_UP = "2026-11-28"
FR_TOOLS = [
# ------------------------------------------------------------------ NOMS
{
 "slug": "fr/roue-des-noms", "updated": _UP, "en": "name-picker-wheel", "key": "fr_noms", "nav": "Roue des noms", "removeWinner": False, "palette": PALETTE,
 "title": "Roue des noms – Tirer un prénom au sort en ligne | Wheelova",
 "description": "Roue des noms gratuite : collez votre liste de prénoms, faites tourner la roue et tirez quelqu'un au sort. Retirez chaque gagnant pour que tout le monde passe.",
 "h1": "Roue des noms", "subhead": "Collez vos prénoms, faites tourner la roue des noms et tirez quelqu'un au sort, en toute équité.",
 "entries": PRENOMS,
 "variants": [{"label": "10 prénoms", "entries": PRENOMS}, {"label": "Équipe A / Équipe B", "entries": ["Équipe A", "Équipe B"]},
   {"label": "Groupes 1 à 6", "entries": [f"Groupe {i}" for i in range(1, 7)]}, {"label": "Jours de la semaine", "entries": ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]}],
 "howTo": ["Collez ou écrivez les prénoms, un par ligne (vous pouvez copier une colonne d'Excel ou de Google Sheets).", "Activez « Retirer le gagnant » si personne ne doit sortir deux fois.", "Faites tourner la roue : le prénom tiré s'affiche en grand et s'ajoute à la liste des résultats."],
 "sections": [
  {"h2": "Une roue des noms pour la classe, les équipes et les événements", "body":
   "La roue des noms, ou roue de la chance des prénoms, sert à tirer quelqu'un au sort sans discussion possible : tout le monde voit la roue tourner et s'arrêter. "
   "Collez votre liste, appuyez sur **TOURNER**, et le prénom désigné s'affiche. Avec **Retirer le gagnant**, chaque personne n'est tirée qu'une seule fois jusqu'à ce que la liste soit vide.\n\n" + NOTE_HASARD},
  {"h2": "En classe : interroger au hasard sans stresser les élèves", "body":
   "Interroger au hasard répartit la parole au-delà des quelques élèves qui lèvent toujours la main. Pour que cela reste bienveillant :\n\n"
   "1. **Laissez un temps de réflexion** avant de faire tourner la roue.\n"
   "2. **Autorisez une réponse à deux** : l'élève tiré peut s'appuyer sur son voisin.\n"
   "3. **Acceptez un « joker »** : on peut passer une fois, sans justification.\n\n"
   "La roue des noms sert aussi pour l'ordre des exposés, les responsables de la semaine ou les binômes de lecture. Enregistrez une liste par classe sous **Mes roues enregistrées** pour la retrouver à chaque cours."},
  {"h2": "Comment garantir un tirage équitable", "body":
   "- **Une ligne par personne.** Un prénom écrit deux fois a deux fois plus de chances.\n"
   "- **Vérifiez l'orthographe.** « Lea » et « Léa » comptent comme deux personnes différentes.\n"
   "- **Utilisez « Retirer le gagnant »** quand chacun doit passer une seule fois.\n\n"
   "Dans une classe de 28 élèves, chacun a 1 chance sur 28 (environ 3,6 %) au premier tour. Avec « Retirer le gagnant », le tour suivant se joue à 1 sur 27, puis 1 sur 26, et ainsi de suite jusqu'au dernier."},
  {"h2": "Ordre de passage en une minute", "body":
   "Besoin d'un ordre pour des exposés ou des oraux ? Activez **Retirer le gagnant** et faites tourner la roue jusqu'à ce qu'elle soit vide. La liste **Résultats** conserve l'ordre de sortie : copiez-la avec **Copier** ou téléchargez-la en **CSV** pour l'afficher ou l'envoyer."},
  {"h2": "Plusieurs roues à la fois", "body":
   "Appuyez sur **+ Ajouter une roue** pour afficher jusqu'à six roues côte à côte, chacune avec sa propre liste : par exemple une roue des noms, une roue des questions et une roue des groupes. "
   "Un seul appui fait tourner toutes les roues ensemble. Pour d'autres usages, essayez la [roue oui ou non](/fr/roue-oui-non) ou la [roue des décisions](/fr/roue-des-decisions)."},
  {"h2": "Vos prénoms restent privés", "body":
   "Les prénoms sont enregistrés uniquement dans votre navigateur, sur cet appareil. Ils ne sont jamais envoyés à nos serveurs. Un lien de partage contient la liste elle-même : ne le partagez pas si elle est privée."}
 ],
 "faq": [
  {"q": "Combien de prénoms puis-je ajouter ?", "a": "Autant que vous voulez. Le texte rétrécit quand la liste s'allonge ; jusqu'à environ 50 prénoms restent lisibles sur un vidéoprojecteur."},
  {"q": "Comment éviter qu'un prénom sorte deux fois ?", "a": "Activez « Retirer le gagnant après chaque tour ». Si vous retirez quelqu'un par erreur, appuyez sur « Annuler » dans le message qui s'affiche."},
  {"q": "Puis-je coller des prénoms depuis Excel ou Google Sheets ?", "a": "Oui. Copiez une colonne et collez-la : chaque cellule devient une ligne. Vous pouvez aussi importer un fichier CSV avec le bouton Importer."},
  {"q": "La roue des noms est-elle vraiment due au hasard ?", "a": "Oui. Chaque tour utilise le générateur cryptographiquement sûr de votre navigateur, et chaque prénom a une part de la même taille, donc la même chance."},
  {"q": "Puis-je garder une liste par classe ?", "a": "Oui. Donnez un nom à la liste et enregistrez-la sous Mes roues enregistrées. Jusqu'à 50 listes sont conservées dans ce navigateur."},
  {"q": "Les prénoms sont-ils privés ?", "a": "Oui. Ils restent dans votre navigateur et ne sont pas envoyés à nos serveurs."},
 ],
 "related": ["fr", "fr/roue-oui-non", "fr/roue-des-decisions", "fr/roue-des-nombres"],
 "sources": [S_MDN],
},
# ------------------------------------------------------------------ OUI / NON
{
 "slug": "fr/roue-oui-non", "updated": _UP, "en": "yes-or-no-wheel", "key": "fr_ouinon", "nav": "Oui ou non",
 "title": "Roue oui ou non – Roue de la chance oui non en ligne | Wheelova",
 "description": "Roue oui ou non gratuite : posez une question, faites tourner la roue de la chance oui non et obtenez une réponse au hasard. Avec « peut-être » en option.",
 "h1": "Roue oui ou non", "subhead": "Une question, un tour de roue : la roue oui ou non répond au hasard.",
 "entries": ["Oui", "Non"], "resultLabel": "LA RÉPONSE EST", "popLabel": "LA ROUE DIT",
 "variants": [{"label": "Oui / Non", "entries": ["Oui", "Non"]}, {"label": "Oui / Non / Peut-être", "entries": ["Oui", "Non", "Peut-être"]},
   {"label": "Oui / Non / Redemande", "entries": ["Oui", "Non", "Redemande"]}, {"label": "Plutôt oui (2 contre 1)", "entries": ["Oui", "Oui", "Non"]}],
 "howTo": ["Pensez à une question qui se répond par oui ou par non.", "Appuyez sur TOURNER (ou sur la barre d'espace).", "Lisez la réponse. Vous pouvez jouer en deux manches gagnantes."],
 "sections": [
  {"h2": "Comment fonctionne la roue oui ou non", "body":
   "La roue oui ou non a deux parts égales : **Oui** et **Non**. Chaque réponse a donc exactement 50 % de chances, à chaque tour, sans aucune mémoire du tour précédent. "
   "C'est l'équivalent d'un pile ou face, avec une roue que tout le monde voit tourner.\n\n" + NOTE_HASARD},
  {"h2": "Ajouter « peut-être » ou changer les chances", "body":
   "Les modèles au-dessus de la liste changent les réponses possibles :\n\n"
   "| Modèle | Réponses | Chance de « Oui » |\n|---|---|---|\n"
   "| Oui / Non | 2 | 50 % |\n| Oui / Non / Peut-être | 3 | 33,3 % |\n| Oui / Non / Redemande | 3 | 33,3 % |\n| Plutôt oui | Oui, Oui, Non | 66,7 % |\n\n"
   "Pour pencher d'un côté, écrivez une réponse plusieurs fois : chaque ligne ajoute une part à la roue."},
  {"h2": "À quoi sert une roue de la chance oui non ?", "body":
   "- **Petites décisions :** on sort ce soir ? on commande ? on regarde un film ?\n"
   "- **Jeux et soirées :** action ou vérité version express, gages, défis.\n"
   "- **En classe :** vrai ou faux rapide, vote à main levée remplacé par la roue.\n"
   "- **Départager un groupe** quand le vote est à égalité.\n\n"
   "Une astuce connue : si la réponse vous déçoit, c'est souvent que vous espériez l'autre. La roue vous aide alors à savoir ce que vous vouliez vraiment."},
  {"h2": "Le meilleur de trois", "body":
   "Pour une décision un peu plus sérieuse, jouez en deux manches gagnantes : la première réponse qui sort deux fois l'emporte. "
   "Les chances restent de 50 % pour chaque camp, mais le résultat paraît plus solide à tout le monde. La liste **Résultats** garde la trace de chaque tour."},
  {"h2": "Pas une boule magique, un vrai tirage", "body":
   "La roue ne connaît pas votre question et ne « devine » rien : elle tire une réponse au hasard. C'est justement ce qui la rend utile pour trancher sans parti pris. "
   "Pour choisir entre plus de deux options, passez à la [roue des décisions](/fr/roue-des-decisions) ; pour tirer quelqu'un au sort, utilisez la [roue des noms](/fr/roue-des-noms)."}
 ],
 "faq": [
  {"q": "La roue oui ou non est-elle équitable ?", "a": "Oui. Les deux parts ont la même taille et chaque tour est tiré avec le générateur sûr de votre navigateur : 50 % pour oui, 50 % pour non."},
  {"q": "Puis-je ajouter « peut-être » ?", "a": "Oui. Choisissez le modèle Oui / Non / Peut-être, ou écrivez vos propres réponses, une par ligne."},
  {"q": "Pourquoi « non » est-il sorti trois fois de suite ?", "a": "C'est normal : chaque tour est indépendant. Trois « non » d'affilée arrivent environ une fois sur huit."},
  {"q": "Comment augmenter les chances de « oui » ?", "a": "Écrivez « Oui » deux fois et « Non » une fois : « Oui » obtient deux parts sur trois, soit environ 67 % de chances."},
  {"q": "Est-ce gratuit et sans inscription ?", "a": "Oui. La roue fonctionne dans votre navigateur, sans compte et sans publicité sur la roue."},
 ],
 "related": ["fr", "fr/roue-des-decisions", "fr/roue-des-noms", "fr/roue-des-nombres"],
 "sources": [S_MDN],
},
# ------------------------------------------------------------------ DÉCISIONS
{
 "slug": "fr/roue-des-decisions", "updated": _UP, "en": "decision-wheel", "key": "fr_decisions", "nav": "Décisions", "palette": PALETTE,
 "title": "Roue des décisions – Laissez la roue choisir pour vous | Wheelova",
 "description": "Roue des décisions gratuite : écrivez vos options, faites tourner la roue et laissez le hasard trancher. Repas, film, sortie, tâches : modèles prêts à l'emploi.",
 "h1": "Roue des décisions", "subhead": "Vous hésitez ? Écrivez vos options et laissez la roue des décisions trancher.",
 "entries": ["Option 1", "Option 2", "Option 3", "Option 4"],
 "variants": [{"label": "On mange quoi ?", "entries": ["Pizza", "Crêpes", "Burger", "Sushi", "Pâtes", "Raclette", "Salade", "Couscous"]},
   {"label": "Genre de film", "entries": ["Comédie", "Action", "Drame", "Horreur", "Science-fiction", "Animation", "Documentaire", "Thriller"]},
   {"label": "Sortie du week-end", "entries": ["Cinéma", "Balade", "Musée", "Restaurant", "Jeux de société", "Piscine"]},
   {"label": "Tâches ménagères", "entries": ["Vaisselle", "Aspirateur", "Linge", "Poubelles", "Courses", "Salle de bain"]}],
 "howTo": ["Remplacez les options d'exemple par les vôtres, une par ligne.", "Faites tourner la roue.", "Le résultat ne vous plaît pas ? C'est un bon indice de ce que vous préfériez vraiment."],
 "sections": [
  {"h2": "Une roue des décisions pour tous les petits dilemmes", "body":
   "Quand le choix n'a pas de grande importance mais que personne n'arrive à se décider, la roue des décisions tranche en quelques secondes. "
   "Écrivez vos options, appuyez sur **TOURNER**, et acceptez le résultat. Comme tout le monde voit la roue tourner, personne ne peut reprocher son choix à l'autre.\n\n" + NOTE_HASARD},
  {"h2": "Idées de roues prêtes à l'emploi", "body":
   "Les modèles au-dessus de la liste couvrent les décisions les plus courantes :\n\n"
   "- **On mange quoi ?** 8 plats, de la raclette au couscous.\n"
   "- **Genre de film :** 8 genres pour la soirée.\n"
   "- **Sortie du week-end :** 6 idées d'activités.\n"
   "- **Tâches ménagères :** 6 corvées à répartir.\n\n"
   "Modifiez-les librement : ajoutez votre restaurant préféré, retirez le genre que personne n'aime. Pour une simple question fermée, la [roue oui ou non](/fr/roue-oui-non) va plus vite."},
  {"h2": "L'astuce de la pièce : savoir ce que vous voulez", "body":
   "Une vieille astuce dit qu'on ne lance pas une pièce pour obéir au résultat, mais pour découvrir ce qu'on espère pendant qu'elle est en l'air. La roue des décisions marche de la même façon. "
   "Si votre première réaction au résultat est un soulagement, gardez-le. Si c'est une déception, vous savez maintenant quelle option vous attiriez vraiment."},
  {"h2": "Donner plus de poids à une option", "body":
   "Toutes les parts ont la même taille, donc chaque option a la même chance. Pour favoriser une option, écrivez-la deux fois : avec 4 options dont une en double, elle obtient 2 parts sur 5, soit 40 %. "
   "Pour répartir des tâches sans que la même personne tombe deux fois, activez **Retirer le gagnant**."},
  {"h2": "Décider à plusieurs", "body":
   "En famille, entre amis ou en réunion, chacun peut ajouter une option à la liste avant le tour, puis tout le monde accepte le résultat. "
   "Pour désigner une personne plutôt qu'une option, utilisez la [roue des noms](/fr/roue-des-noms) ; pour tirer un numéro, la [roue des nombres](/fr/roue-des-nombres)."}
 ],
 "faq": [
  {"q": "Combien d'options puis-je mettre ?", "a": "Autant que vous voulez. Au-delà d'environ 50 options, le texte devient petit, mais la roue reste équitable."},
  {"q": "Chaque option a-t-elle la même chance ?", "a": "Oui, si chaque option est écrite une seule fois : avec 5 options, chacune a 20 % de chances."},
  {"q": "Comment donner plus de chances à une option ?", "a": "Écrivez-la plusieurs fois. Chaque ligne ajoute une part à la roue."},
  {"q": "Puis-je enregistrer ma roue des décisions ?", "a": "Oui. Donnez-lui un nom sous Mes roues enregistrées, ou créez un lien de partage qui reconstruit la roue sur n'importe quel appareil."},
  {"q": "La roue est-elle truquée ?", "a": "Non. Le tirage utilise le générateur cryptographiquement sûr de votre navigateur, et chaque tour est indépendant du précédent."},
 ],
 "related": ["fr", "fr/roue-oui-non", "fr/roue-des-noms", "fr/roue-des-couleurs"],
 "sources": [S_MDN],
},
# ------------------------------------------------------------------ NOMBRES
{
 "slug": "fr/roue-des-nombres", "updated": _UP, "en": "number-wheel", "key": "fr_nombres", "nav": "Roue des nombres", "numberRange": True, "palette": PALETTE,
 "title": "Roue des nombres – Nombre au hasard de 1 à 100 | Wheelova",
 "description": "Roue des nombres gratuite : tirez un nombre au hasard de 1 à 10, de 1 à 100 ou dans la plage de votre choix. Pour la classe, les lotos et les tirages au sort.",
 "h1": "Roue des nombres", "subhead": "Tirez un nombre au hasard : de 1 à 10, de 1 à 100 ou dans la plage que vous voulez.",
 "entries": [str(i) for i in range(1, 11)],
 "variants": [{"label": "1–10", "entries": [str(i) for i in range(1, 11)]}, {"label": "1–20", "entries": [str(i) for i in range(1, 21)]},
   {"label": "1–50", "entries": [str(i) for i in range(1, 51)]}, {"label": "1–100", "entries": [str(i) for i in range(1, 101)]}],
 "resultLabel": "VOTRE NOMBRE", "popLabel": "LE NOMBRE EST",
 "howTo": ["Choisissez une plage toute prête (1–10, 1–20, 1–50, 1–100) ou tapez vos propres bornes dans « De » et « À ».", "Appuyez sur TOURNER.", "Le nombre tiré s'affiche. Activez « Retirer le gagnant » pour ne jamais tirer deux fois le même."],
 "sections": [
  {"h2": "Comment fonctionne la roue des nombres", "body":
   "Chaque nombre de la plage occupe une part de même taille. Avec la plage 1 à 10, chaque nombre a donc 1 chance sur 10 (10 %) ; avec 1 à 100, 1 chance sur 100 (1 %). "
   "Tapez n'importe quelles bornes dans **De** et **À** puis appuyez sur le bouton pour fabriquer la roue : jusqu'à 500 nombres par roue.\n\n" + NOTE_HASARD},
  {"h2": "Roue des nombres de 1 à 10 et de 1 à 100", "body":
   "| Plage | Nombres sur la roue | Chance de chaque nombre | Usage courant |\n|---|---|---|---|\n"
   "| 1 à 10 | 10 | 10 % | Jeux, numéros de groupe, petits tirages |\n| 1 à 20 | 20 | 5 % | Questions numérotées, élèves d'une demi-classe |\n"
   "| 1 à 50 | 50 | 2 % | Tombola de quartier, numéros de ticket |\n| 1 à 100 | 100 | 1 % | Grands tirages, pourcentages, jeux de calcul |\n\n"
   "Pour un tirage sans remise, comme un loto ou une tombola, activez **Retirer le gagnant** : chaque numéro tiré quitte la roue."},
  {"h2": "En classe : idées avec la roue des nombres", "body":
   "- **Calcul mental :** tirez deux nombres et additionnez-les, soustrayez-les ou multipliez-les.\n"
   "- **Tables de multiplication :** plage 1 à 10, et l'élève récite la table du nombre tiré.\n"
   "- **Numéros d'élèves :** donnez un numéro à chacun et tirez qui passe au tableau.\n"
   "- **Exercice du jour :** numérotez les exercices du manuel et laissez la roue choisir.\n\n"
   "Le mode plein écran (touche **F**) affiche la roue en grand sur le vidéoprojecteur."},
  {"h2": "Tombola, loto et tirages au sort", "body":
   "Vendez des tickets numérotés, puis faites tourner la roue des nombres devant tout le monde avec **Retirer le gagnant** activé pour tirer le premier, le deuxième et le troisième lot. "
   "La liste **Résultats** garde l'ordre des tirages et peut être téléchargée en **CSV**. Pour tirer au sort des participants par leur nom, la [roue des noms](/fr/roue-des-noms) convient mieux."},
  {"h2": "Une roue ou un simple nombre ?", "body":
   "La roue montre le tirage à tout le monde, ce qui le rend transparent et amusant. Si vous avez seulement besoin d'un nombre, sans animation, la roue reste la façon la plus visible de prouver que personne n'a choisi à l'avance. "
   "Pour d'autres tirages, essayez la [roue des couleurs](/fr/roue-des-couleurs) ou la [roue des décisions](/fr/roue-des-decisions)."}
 ],
 "faq": [
  {"q": "Comment tirer un nombre entre 1 et 100 ?", "a": "Choisissez le modèle 1–100, ou tapez 1 dans « De » et 100 dans « À », puis faites tourner la roue. Chaque nombre a 1 % de chances."},
  {"q": "Puis-je choisir ma propre plage ?", "a": "Oui. Tapez les bornes de votre choix dans « De » et « À », jusqu'à 500 nombres par roue."},
  {"q": "Comment éviter de tirer deux fois le même nombre ?", "a": "Activez « Retirer le gagnant après chaque tour » : chaque nombre tiré quitte la roue."},
  {"q": "La roue des nombres est-elle vraiment aléatoire ?", "a": "Oui. Elle utilise le générateur cryptographiquement sûr de votre navigateur, et toutes les parts ont la même taille."},
  {"q": "Puis-je l'utiliser pour une tombola ?", "a": "Oui. Numérotez les tickets, activez « Retirer le gagnant » et faites tourner la roue en direct. Les règles des loteries varient selon les pays : vérifiez celles qui s'appliquent à vous."},
 ],
 "related": ["fr", "fr/roue-des-noms", "fr/roue-des-couleurs", "fr/roue-des-decisions"],
 "sources": [S_MDN],
},
# ------------------------------------------------------------------ COULEURS
{
 "slug": "fr/roue-des-couleurs", "updated": _UP, "en": "color-wheel", "key": "fr_couleurs", "nav": "Roue des couleurs",
 "title": "Roue des couleurs – Couleur au hasard en ligne | Wheelova",
 "description": "Roue des couleurs gratuite : tirez une couleur au hasard avec son nom et son code hexadécimal. Arc-en-ciel, primaires, pastels ou vos propres couleurs.",
 "h1": "Roue des couleurs", "subhead": "Faites tourner la roue des couleurs : chaque part a sa vraie couleur, et le résultat affiche son code hex.",
 "mode": "color",
 "colorMap": {"rouge": "#E53935", "orange": "#FB8C00", "jaune": "#FDD835", "vert": "#43A047", "bleu": "#1E88E5", "indigo": "#3949AB", "violet": "#8E24AA",
   "rose": "#EC407A", "marron": "#6D4C41", "noir": "#212121", "blanc": "#FAFAFA", "gris": "#9E9E9E", "turquoise": "#00ACC1", "beige": "#D7CCC8",
   "pêche": "#FFAB91", "lavande": "#B39DDB", "menthe": "#A5D6A7", "bleu ciel": "#81D4FA", "corail": "#FF7043", "doré": "#D4A017", "argenté": "#BDBDBD"},
 "entries": ["Rouge", "Orange", "Jaune", "Vert", "Bleu", "Indigo", "Violet"],
 "variants": [{"label": "Arc-en-ciel (7)", "entries": ["Rouge", "Orange", "Jaune", "Vert", "Bleu", "Indigo", "Violet"]},
   {"label": "Couleurs de base (12)", "entries": ["Rouge", "Orange", "Jaune", "Vert", "Bleu", "Violet", "Rose", "Marron", "Noir", "Blanc", "Gris", "Turquoise"]},
   {"label": "Primaires (3)", "entries": ["Rouge", "Jaune", "Bleu"]},
   {"label": "Pastels (6)", "entries": ["Pêche", "Lavande", "Menthe", "Bleu ciel", "Corail", "Beige"]}],
 "resultLabel": "VOTRE COULEUR", "popLabel": "LA COULEUR EST",
 "howTo": ["Choisissez un modèle (arc-en-ciel, couleurs de base, primaires ou pastels) ou écrivez vos propres couleurs, une par ligne.", "Appuyez sur TOURNER.", "La couleur tirée s'affiche avec un aperçu et son code hexadécimal."],
 "sections": [
  {"h2": "Comment fonctionne la roue des couleurs", "body":
   "Chaque part de la roue est peinte de la couleur qu'elle représente, et toutes les parts ont la même taille. Avec les 7 couleurs de l'arc-en-ciel, chaque couleur a donc 1 chance sur 7 (environ 14,3 %). "
   "Le résultat affiche le nom de la couleur, un grand aperçu et son **code hexadécimal** (par exemple `#1E88E5`), prêt à coller dans Canva, Figma ou une feuille de style CSS.\n\n" + NOTE_HASARD},
  {"h2": "Les couleurs et leurs codes", "body":
   "| Couleur | Code hex |\n|---|---|\n| Rouge | #E53935 |\n| Orange | #FB8C00 |\n| Jaune | #FDD835 |\n| Vert | #43A047 |\n| Bleu | #1E88E5 |\n| Indigo | #3949AB |\n| Violet | #8E24AA |\n| Rose | #EC407A |\n| Turquoise | #00ACC1 |\n\n"
   "Écrivez une couleur que la roue ne connaît pas et elle apparaîtra quand même, avec une teinte de remplacement."},
  {"h2": "Jeux de couleurs pour les enfants et la classe", "body":
   "- **Chasse aux couleurs :** tirez une couleur, et chacun doit trouver un objet de cette couleur. Idéal de 3 à 7 ans.\n"
   "- **Dessin en une couleur :** tirez une couleur et dessinez uniquement avec ses nuances.\n"
   "- **Mélanges :** tirez deux couleurs primaires et demandez quelle couleur elles donnent (rouge + bleu = violet).\n"
   "- **Vocabulaire :** en cours de langue, l'élève dit ou écrit le nom de la couleur tirée.\n"
   "- **Thème du jour :** la couleur tirée devient le thème des vêtements ou du goûter.\n\n"
   "Affichez la roue en plein écran (touche **F**) pour jouer à toute la classe."},
  {"h2": "Couleurs primaires, secondaires et complémentaires", "body":
   "Ce n'est pas un cercle chromatique de théorie des couleurs, mais le cercle traditionnel des peintres explique bien les liens entre les couleurs de la roue :\n\n"
   "- **Primaires** (peinture) : rouge, jaune et bleu.\n"
   "- **Secondaires :** orange (rouge + jaune), vert (jaune + bleu) et violet (bleu + rouge).\n"
   "- **Complémentaires**, face à face sur le cercle : rouge et vert, jaune et violet, bleu et orange.\n\n"
   "Les écrans, eux, mélangent de la lumière : leurs primaires sont le rouge, le vert et le bleu (RVB), et c'est ce que décrit un code hexadécimal."},
  {"h2": "Pour les daltoniens", "body":
   "Le nom de la couleur s'affiche toujours en toutes lettres avec le résultat : il n'est jamais nécessaire de distinguer les teintes pour connaître la couleur tirée. "
   "Pour d'autres tirages, essayez la [roue des nombres](/fr/roue-des-nombres) ou la [roue des décisions](/fr/roue-des-decisions)."}
 ],
 "faq": [
  {"q": "Comment tirer une couleur au hasard ?", "a": "Choisissez un modèle ou écrivez vos couleurs, puis appuyez sur TOURNER. La couleur tirée s'affiche avec son nom, un aperçu et son code hex."},
  {"q": "Qu'est-ce qu'un code hexadécimal ?", "a": "C'est un code à six caractères, comme #1E88E5, qui décrit une couleur d'écran par ses quantités de rouge, de vert et de bleu. On le colle dans les outils de design et le CSS."},
  {"q": "Quelles sont les trois couleurs primaires ?", "a": "En peinture : rouge, jaune et bleu. Sur un écran : rouge, vert et bleu (RVB)."},
  {"q": "Puis-je ajouter mes propres couleurs ?", "a": "Oui. Écrivez-les une par ligne. Les couleurs connues de la roue sont peintes de leur vraie teinte ; les autres reçoivent une teinte de remplacement."},
  {"q": "Chaque couleur a-t-elle la même chance ?", "a": "Oui, si chaque couleur est écrite une seule fois. Avec l'arc-en-ciel, c'est 1 chance sur 7 pour chacune."},
 ],
 "related": ["fr", "fr/roue-des-nombres", "fr/roue-des-noms", "fr/roue-des-decisions"],
 "sources": [S_MDN],
},
]
FR[0]["sections"].append({"h2": "Toutes nos roues en français", "body":
 "- [Roue des noms](/fr/roue-des-noms) : tirer un prénom au sort, en classe ou entre amis.\n"
 "- [Roue oui ou non](/fr/roue-oui-non) : une réponse au hasard à une question fermée.\n"
 "- [Roue des décisions](/fr/roue-des-decisions) : laisser le hasard choisir entre vos options.\n"
 "- [Roue des nombres](/fr/roue-des-nombres) : un nombre au hasard de 1 à 10, de 1 à 100 ou plus.\n"
 "- [Roue des couleurs](/fr/roue-des-couleurs) : une couleur au hasard avec son code hex."})
FR[0]["updated"] = _UP
FR.extend(FR_TOOLS)
