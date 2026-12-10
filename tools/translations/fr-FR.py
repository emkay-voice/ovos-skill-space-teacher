"""French – machine translated from English, not reviewed (review.json)."""
SKILL = {"name": "Professeur de l'espace",
         "description": "Le ciel là où tu es, à la voix : ce que tu peux voir ce soir, le lever et le coucher du soleil, la phase de la Lune et la prochaine pleine lune, les planètes, les étoiles filantes et les éclipses – calculés sur l'appareil pour ton lieu et ton heure, sans internet. Les textes n'ont pas encore été relus par un astronome ou un professeur de sciences.",
         "examples": ["Qu'est-ce que je peux voir dans le ciel ce soir ?", "À quelle heure le soleil se couche ?",
                      "Quand est la prochaine pleine lune ?", "Est-ce que je peux voir Jupiter ce soir ?",
                      "Quand y a-t-il des étoiles filantes ?", "Quand est la prochaine éclipse de Soleil ?"]}
PANEL = {"space.title": "Professeur de l'espace",
         "space.intro": "Le ciel là où tu es. Demande « qu'est-ce que je peux voir dans le ciel ce soir ? », « à quelle heure le soleil se couche ? », « quand est la pleine lune ? », « est-ce que je peux voir Jupiter ce soir ? », « quand y a-t-il des étoiles filantes ? » ou « quand est la prochaine éclipse ? ». Tout est calculé sur cet appareil pour son lieu et l'heure actuelle – rien n'est pris sur internet. Des leçons sur les planètes, les étoiles et l'univers, et une carte du ciel, viendront plus tard.",
         "space.not_reviewed": "Les textes n'ont pas encore été relus par un astronome ou un professeur de sciences, et 12 des 14 langues sont traduites automatiquement. C'est une version alpha : lis le guide, et dis-nous si quelque chose est faux. La boutique Emkay l'indique comme non relue.",
         "space.place": "Le lieu est la localisation de cet appareil (Localisation dans les réglages). Sans localisation – ou avec celle par défaut d'OpenVoiceOS, Lawrence au Kansas, que personne n'a choisie – le professeur dit qu'il ne sait pas où tu es, au lieu de répondre pour le mauvais ciel. Rien n'est gardé sur l'endroit où tu habites ou regardes."}
TJ = {
 "subject": "Professeur de l'espace",
 "lessons_later": "Mes leçons sur l'espace ne sont pas encore prêtes. Mais tu peux déjà me demander ce qu'il y a dans le ciel ce soir, à quelle heure le soleil se couche, quand c'est la pleine lune ou quand il y a des étoiles filantes.",
 "title_no_place": "Où es-tu ?",
 "no_place": "Je ne sais pas où tu es, alors je ne peux pas calculer ton ciel – le ciel est différent depuis chaque endroit de la Terre. Indique ta ville dans le panneau de contrôle, sous Localisation, et je pourrai te le dire.",
 "clock_said": "{hour} h {mm}{ampm}", "clock_said_hour": "{hour} heures{ampm}", "clock_said_low": "{hour} h {m}{ampm}",
 "clock_written": "{hour} h {mm}{ampm}", "clock_am": "", "clock_pm": "",
 "date_today": "aujourd'hui", "date_tomorrow": "demain",
 "date": "le {weekday} {day} {month}", "date_said": "le {weekday} {day} {month}",
 "date_year": "le {weekday} {day} {month} {year}", "date_year_said": "le {weekday} {day} {month} {year}",
 "day_ordinals": "",
 "weekday_0": "lundi", "weekday_1": "mardi", "weekday_2": "mercredi", "weekday_3": "jeudi",
 "weekday_4": "vendredi", "weekday_5": "samedi", "weekday_6": "dimanche",
 "month_1": "janvier", "month_2": "février", "month_3": "mars", "month_4": "avril", "month_5": "mai", "month_6": "juin",
 "month_7": "juillet", "month_8": "août", "month_9": "septembre", "month_10": "octobre", "month_11": "novembre",
 "month_12": "décembre",
 "dur_hour": "{n} heure", "dur_hours": "{n} heures", "dur_minute": "{n} minute", "dur_minutes": "{n} minutes",
 "dir_n": "au nord", "dir_ne": "au nord-est", "dir_e": "à l'est", "dir_se": "au sud-est", "dir_s": "au sud",
 "dir_sw": "au sud-ouest", "dir_w": "à l'ouest", "dir_nw": "au nord-ouest",
 "height_low": "bas", "height_mid": "à mi-hauteur", "height_high": "haut",
 "at_dusk": "quand la nuit tombe", "at_now": "en ce moment",
 "name_mercury": "Mercure", "name_venus": "Vénus", "name_mars": "Mars", "name_jupiter": "Jupiter",
 "name_saturn": "Saturne", "name_uranus": "Uranus", "name_neptune": "Neptune", "name_earth": "la Terre",
 "title_sun": "Le Soleil",
 "sun_set": "Le soleil se couche à {time} {day}.",
 "sun_set_past": "Le soleil s'est couché à {time} aujourd'hui.",
 "sun_set_next": "Demain, il se couche à {time}.",
 "sun_rise": "Le soleil se lève à {time} {day}.",
 "sun_length_short": "La journée dure donc {length}.",
 "sun_length": "La journée dure {length} {day}.",
 "sun_times": "Le soleil se lève à {rise} et se couche à {set}.",
 "sun_up_all": "Le soleil ne se couche pas du tout {day} – ici, c'est le soleil de minuit.",
 "sun_down_all": "Le soleil ne se lève pas du tout {day} – ici, c'est la nuit polaire.",
 "solstice_winter": "Et bientôt les jours rallongent : le jour le plus court de l'année est {date}.",
 "solstice_summer": "Et bientôt les jours raccourcissent : le jour le plus long de l'année est {date}.",
 "title_moon": "La Lune",
 "moon_label": "{lit} % éclairée",
 "moon_is_new": "C'est la nouvelle lune : la Lune est entre nous et le Soleil, donc le côté tourné vers nous est sombre.",
 "moon_is_waxing_crescent": "La Lune est un fin croissant qui grandit – {lit} pour cent de sa surface est éclairée.",
 "moon_is_first_quarter": "La Lune est au premier quartier : la moitié est éclairée, et elle grandit.",
 "moon_is_waxing_gibbous": "La Lune grandit et elle est presque pleine – {lit} pour cent de sa surface est éclairée.",
 "moon_is_full": "C'est la pleine lune – toute la face de la Lune est éclairée.",
 "moon_is_waning_gibbous": "La Lune vient d'être pleine et elle diminue – {lit} pour cent de sa surface est éclairée.",
 "moon_is_last_quarter": "La Lune est au dernier quartier : la moitié est éclairée, et elle diminue.",
 "moon_is_waning_crescent": "La Lune est un fin croissant qui diminue – {lit} pour cent de sa surface est éclairée.",
 "moon_up_until": "Elle est dans le ciel {at_start}, {dir}, jusqu'à ce qu'elle se couche à {set}.",
 "moon_up_all": "Elle est dans le ciel {at_start}, {dir}, et reste levée toute la nuit.",
 "moon_rises": "Elle se lève {dir} à {rise}.",
 "moon_not_up": "Elle n'est pas levée pendant la nuit noire, ce soir.",
 "full_next": "La prochaine pleine lune est {day} à {time}.",
 "full_next_night": "La prochaine pleine lune est dans la nuit, {day}, à {time}.",
 "full_was": "C'est la pleine lune en ce moment – la Lune était la plus pleine {day} à {time}.",
 "full_after": "La suivante est {day} à {time}.",
 "full_after_night": "La suivante est dans la nuit, {day}, à {time}.",
 "new_next": "La prochaine nouvelle lune est {day} à {time}. Alors, on ne voit pas du tout la Lune.",
 "new_next_night": "La prochaine nouvelle lune est dans la nuit, {day}, à {time}. Alors, on ne voit pas du tout la Lune.",
 "title_planets": "Les planètes",
 "planets_intro": "Les planètes que tu peux voir cette nuit à l'œil nu :",
 "planets_intro_one": "Une planète que tu peux voir cette nuit à l'œil nu :",
 "planets_none": "Aucune des planètes brillantes n'est levée pendant la nuit noire, ce soir.",
 "planet_all": "{Planet} est visible toute la nuit : {dir} {at_start}, et au plus haut {best_dir} vers {best}.",
 "planet_evening_all": "{Planet} est {height} {dir} {at_start} et reste levée toute la nuit.",
 "planet_evening": "{Planet} est {height} {dir} {at_start}, jusque vers {last}.",
 "planet_rises": "{Planet} se lève {dir} vers {first} et est au plus haut {best_dir} vers {best}.",
 "planet_morning": "{Planet} n'est visible que tard dans la nuit : {dir} à partir de {first} environ, jusqu'au lever du jour.",
 "planet_middle": "{Planet} est visible d'environ {first} à {last}, au plus haut {best_dir}.",
 "note_venus": "C'est le point le plus brillant du ciel après la Lune.",
 "note_jupiter": "Elle est très brillante, et elle ne scintille pas comme les étoiles.",
 "note_mars": "Elle a l'air un peu rougeâtre.",
 "note_saturn": "Elle a l'air jaunâtre – avec un télescope, on voit ses anneaux.",
 "note_mercury": "Elle est basse dans le crépuscule et difficile à repérer.",
 "planet_not_sun": "Tu ne peux pas voir {planet} cette nuit – en ce moment, la planète est trop près du Soleil dans le ciel et se perd dans sa lumière.",
 "planet_not_day": "Tu ne peux pas voir {planet} cette nuit – la planète n'est levée que pendant le jour.",
 "planet_faint": "{Planet} est trop faible pour être vue à l'œil nu. Il te faut des jumelles ou un télescope – et savoir exactement où regarder.",
 "planet_earth": "Regarde par terre – tu es debout dessus !",
 "clouds": "Si le ciel est dégagé, bien sûr – les nuages, je ne peux pas les voir.",
 "title_tonight": "Le ciel ce soir",
 "tonight_sun_sets": "Le soleil se couche à {set}, et à partir de {dark} environ, il fait assez noir pour voir les planètes.",
 "tonight_sun_was": "Le soleil s'est couché à {set}, et à partir de {dark} environ, il fait assez noir pour voir les planètes.",
 "tonight_dark_now": "Il fait nuit maintenant, et il fera nuit jusque vers {end}.",
 "tonight_not_dark": "Il ne fait pas vraiment nuit ici cette nuit – la nuit d'été est trop claire pour voir les planètes.",
 "tonight_meteors_peak": "Et cette nuit est la meilleure nuit pour les {shower} : des étoiles filantes ! Il en passe le plus tard le soir et après minuit.",
 "tonight_meteors_soon": "Et guette les étoiles filantes : les {shower} sont à leur maximum dans la nuit qui commence {night}.",
 "title_meteors": "Étoiles filantes",
 "night_date": "eve",
 "shower_quadrantids": "Quadrantides", "shower_lyrids": "Lyrides", "shower_eta_aquariids": "Êta Aquarides",
 "shower_perseids": "Perséides", "shower_orionids": "Orionides", "shower_leonids": "Léonides",
 "shower_geminids": "Géminides", "shower_ursids": "Ursides",
 "meteors_tonight": "Cette nuit est la meilleure nuit pour les {shower} !",
 "meteors_active": "Les {shower} sont en cours, et elles sont à leur maximum dans la nuit qui commence {night}.",
 "meteors_next": "La prochaine grande pluie d'étoiles filantes, ce sont les {shower}, à leur maximum dans la nuit qui commence {night}.",
 "meteors_named": "Les {shower} sont à leur maximum dans la nuit qui commence {night}.",
 "meteors_rate": "Sous un ciel vraiment noir, loin des lumières de la ville, on peut en voir jusqu'à environ {n} par heure au mieux. Près d'une ville, on en voit moins.",
 "meteors_evening": "Regarde dès le soir – il en passe le plus après minuit.",
 "meteors_late": "Il en passe le plus tard dans la nuit, après minuit.",
 "meteors_south": "D'ici, elles sont basses dans le ciel, donc on en voit moins que plus au sud.",
 "meteors_moon_bright": "La Lune est brillante cette nuit-là, donc tu en verras moins.",
 "meteors_moon_dark": "La Lune est petite ou couchée cette nuit-là – c'est bien pour les étoiles filantes.",
 "meteors_what": "Les étoiles filantes sont de minuscules grains de poussière venus des comètes, qui brûlent très haut dans l'air.",
 "title_eclipse": "Éclipses",
 "eclipse_moon_partial": "La prochaine éclipse de Lune visible d'ici est {day} : vers {time}, l'ombre de la Terre couvre une partie de la Lune.",
 "eclipse_moon_total": "La prochaine éclipse de Lune visible d'ici est {day} : vers {time}, l'ombre de la Terre couvre toute la Lune, qui devient rouge cuivré foncé.",
 "eclipse_moon_safe": "Tu peux regarder une éclipse de Lune à l'œil nu – c'est sans aucun danger.",
 "eclipse_moon_none": "Il n'y a pas d'éclipse de Lune visible d'ici dans les {years} prochaines années.",
 "eclipse_sun_partial": "La prochaine éclipse de Soleil visible d'ici est {day} : vers {time}, la Lune cache environ {pct} pour cent du Soleil.",
 "eclipse_sun_annular": "La prochaine éclipse de Soleil visible d'ici est {day} : vers {time}, la Lune cache le Soleil, sauf un mince anneau de lumière.",
 "eclipse_sun_total": "La prochaine éclipse de Soleil visible d'ici est {day} : vers {time}, la Lune cache tout le Soleil, et pendant quelques minutes le jour devient nuit.",
 "eclipse_sun_safe": "Ne regarde jamais directement le Soleil – même pas avec des lunettes de soleil. Utilise de vraies lunettes d'éclipse, ou fabrique un sténopé avec une boîte.",
 "eclipse_sun_none": "Il n'y a pas d'éclipse de Soleil visible d'ici dans les {years} prochaines années.",
 "clock_hours": "24",
}
F = {
 "subject.voc": ["l'espace", "espace", "professeur de l'espace", "astronomie", "le ciel", "l'univers", "les planètes"],
 "q_tonight.voc": ["ciel ce soir", "qu'est ce que je peux voir dans le ciel ce soir", "que puis je voir dans le ciel ce soir",
                   "qu'y a t il dans le ciel ce soir", "le ciel ce soir", "le ciel de nuit", "que voir dans le ciel ce soir",
                   "qu'est ce que je peux voir dans le ciel"],
 "q_sunset.voc": ["coucher du soleil", "soleil se couche", "le soleil se couche", "fait il nuit"],
 "q_sunrise.voc": ["lever du soleil", "soleil se lève", "le soleil se lève", "fait il jour"],
 "q_daylength.voc": ["combien de temps dure la journée", "durée du jour", "combien d'heures de jour"],
 "q_moon_phase.voc": ["phase de la lune", "quelle phase est la lune", "à quoi ressemble la lune", "la lune croît",
                      "la lune décroît", "lune croissante", "lune décroissante"],
 "q_moon.voc": ["la lune est levée", "où est la lune", "quand la lune se lève", "lever de la lune", "puis je voir la lune",
                "la lune ce soir"],
 "q_full_moon.voc": ["pleine lune"],
 "q_new_moon.voc": ["nouvelle lune"],
 "q_planets.voc": ["quelles planètes je peux voir", "quelles planètes puis je voir", "planètes ce soir", "planètes cette nuit",
                   "quelles planètes sont dans le ciel", "planètes dans le ciel"],
 "q_see.voc": ["je peux voir", "puis je voir", "où est", "où voir", "quand voir"],
 "q_meteors.voc": ["étoile filante", "étoiles filantes", "pluie de météores", "météores", "géminides", "perséides",
                   "quadrantides", "lyrides", "orionides", "léonides", "ursides"],
 "q_eclipse.voc": ["éclipse", "éclipses"],
 "q_eclipse_sun.voc": ["éclipse de soleil", "éclipse solaire", "éclipses de soleil"],
 "q_eclipse_moon.voc": ["éclipse de lune", "éclipse lunaire", "lune de sang", "éclipses de lune"],
 "day_today.voc": ["aujourd'hui", "ce soir"],
 "day_tomorrow.voc": ["demain"],
 "name_mercury.voc": ["mercure"], "name_venus.voc": ["vénus", "venus"], "name_mars.voc": ["mars"], "name_jupiter.voc": ["jupiter"],
 "name_saturn.voc": ["saturne"], "name_uranus.voc": ["uranus"], "name_neptune.voc": ["neptune"], "name_earth.voc": ["la terre"],
 "shower_quadrantids.voc": ["quadrantides"], "shower_lyrids.voc": ["lyrides"], "shower_eta_aquariids.voc": ["êta aquarides"],
 "shower_perseids.voc": ["perséides", "perseides"], "shower_orionids.voc": ["orionides"], "shower_leonids.voc": ["léonides", "leonides"],
 "shower_geminids.voc": ["géminides", "geminides"], "shower_ursids.voc": ["ursides"],
 "tonight.intent": ["qu'est-ce que je peux voir dans le ciel ce soir", "qu'y a-t-il dans le ciel ce soir",
                    "parle-moi du ciel ce soir", "que puis-je voir dans le ciel de nuit", "qu'y a-t-il dans le ciel maintenant"],
 "sun.intent": ["à quelle heure le soleil se couche", "à quelle heure le soleil se lève", "quand est le coucher du soleil",
                "quand est le lever du soleil", "à quelle heure le soleil se couche demain", "combien de temps dure la journée aujourd'hui",
                "quand fait-il nuit"],
 "moon.intent": ["dans quelle phase est la lune", "quand est la pleine lune", "quand est la prochaine pleine lune",
                 "quand est la nouvelle lune", "où est la lune", "quand la lune se lève", "est-ce la pleine lune ce soir"],
 "planets.intent": ["quelles planètes je peux voir ce soir", "quelles planètes sont dans le ciel",
                    "est-ce que je peux voir (jupiter|vénus|mars|saturne|mercure) ce soir", "où est (jupiter|vénus|mars|saturne|mercure)"],
 "meteors.intent": ["quand y a-t-il des étoiles filantes", "quand est la prochaine pluie de météores",
                    "y a-t-il des étoiles filantes cette nuit", "quand sont les (géminides|perséides|quadrantides|lyrides|orionides|léonides)"],
 "eclipse.intent": ["quand est la prochaine éclipse", "quand est la prochaine éclipse de soleil", "quand est la prochaine éclipse de lune",
                    "quand puis-je voir une éclipse", "quand y a-t-il une lune de sang"],
}


# Milestone 2: the star map – machine translated from English, not reviewed
TJ.update({
 "title_map": "Carte du ciel",
 "map_n": "N",
 "map_e": "E",
 "map_s": "S",
 "map_w": "O",
 "name_star_polaris": "l'étoile Polaire",
 "map_intro_now": "Voici le ciel au-dessus de {place} en ce moment, à {time}. Le centre de la carte est juste au-dessus de toi, et le bord est l'horizon.",
 "map_intro_later": "Voici le ciel au-dessus de {place} ce soir à {time}, quand il fait nuit. Le centre de la carte est juste au-dessus de toi, et le bord est l'horizon.",
 "map_hold": "Tiens l'écran au-dessus de ta tête, le haut vers le nord – la carte correspond alors au ciel.",
 "map_planet": "{Planet} est le point brillant, {height} {dir}.",
 "map_figure": "Cherche {con}, {height} {dir}.",
 "qa_offer_map": "Veux-tu le voir sur la carte du ciel ?",
 "planet_in": "En ce moment, {planet} est dans la constellation : {con}.",
 "con_UMa": "la Grande Ourse",
 "con_UMi": "la Petite Ourse",
 "con_Cas": "Cassiopée",
 "con_Cep": "Céphée",
 "con_Ori": "Orion",
 "con_Cyg": "le Cygne",
 "con_Lyr": "la Lyre",
 "con_Aql": "l'Aigle",
 "con_Leo": "le Lion",
 "con_Tau": "le Taureau",
 "con_Gem": "les Gémeaux",
 "con_CMa": "le Grand Chien",
 "con_CMi": "le Petit Chien",
 "con_Sco": "le Scorpion",
 "con_Boo": "le Bouvier",
 "con_CrB": "la Couronne boréale",
 "con_Per": "Persée",
 "con_And": "Andromède",
 "con_Peg": "Pégase",
 "con_Aur": "le Cocher",
 "con_Sgr": "le Sagittaire",
 "con_Vir": "la Vierge",
 "con_Lib": "la Balance",
 "con_Cnc": "le Cancer",
 "con_Ari": "le Bélier",
 "con_Psc": "les Poissons",
 "con_Aqr": "le Verseau",
 "con_Cap": "le Capricorne",
 "con_Cru": "la Croix du Sud",
 "con_Cen": "le Centaure",
 "con_Oph": "Ophiuchus",
 "con_Cet": "la Baleine"
})
F.update({
 "q_map.voc": [
  "carte du ciel",
  "quelles constellations je peux voir",
  "constellations ce soir",
  "montre moi les étoiles",
  "montre moi le ciel"
 ],
 "map.intent": [
  "montre-moi la carte du ciel",
  "montre-moi les étoiles",
  "montre-moi le ciel",
  "quelles constellations je peux voir ce soir",
  "ouvre la carte du ciel"
 ]
})


# Milestone 3: the lessons – machine translated from English, not reviewed
TJ.pop("lessons_later", None)
TJ.update({
 "progress_none": "Nous n'avons encore rien vu sur l'espace, {name}.",
 "progress_talked": "{name} et moi avons vu {topics}.",
 "topic_unknown": "Je ne connais pas encore ce sujet. Je peux t'apprendre {topics}.",
 "questions_intro": "Maintenant, quelques petites questions.",
 "chose_right": "Oui, c'est juste !",
 "chose_other": "Pas tout à fait – voilà comment c'est.",
 "topic_day_night": "le jour et la nuit",
 "talk_day_night_1": "Chaque matin, on dirait que le soleil se lève, et chaque soir qu'il se couche.",
 "talk_day_night_2": "Mais le soleil ne tourne pas autour de nous. C'est la Terre qui tourne – comme une grosse toupie très lente.",
 "talk_day_night_3": "Quand ton côté de la Terre se tourne vers le soleil, il fait jour. Quand il se détourne, il fait nuit.",
 "q_who_moves": "Est-ce que le soleil fait le tour de la Terre chaque jour, ou est-ce que la Terre tourne ? C'est {first} ou {second} ?",
 "opt_earth_spins": "la Terre tourne",
 "opt_sun_moves": "le soleil fait le tour",
 "step_why_who_moves": "La Terre tourne. On ne le sent pas, parce qu'on tourne avec elle – comme dans un train qui roule doucement, on ne sent pas qu'il avance.",
 "q_one_turn": "Combien de temps met la Terre pour faire un tour sur elle-même : {first} ou {second} ?",
 "opt_one_day": "un jour",
 "opt_one_year": "un an",
 "step_why_one_turn": "Un tour dure un jour – 24 heures. Une année, c'est le temps que met la Terre pour faire tout le tour du soleil.",
 "hint_day_night": "Pense à ce qui se passe d'un matin au suivant.",
 "close_day_night_1": "Donc le soleil reste immobile, et c'est nous qui tournons – tout le temps, même pendant que tu dors.",
 "topic_moon_phases": "les phases de la Lune",
 "talk_moon_phases_1": "La Lune ne brille pas toute seule. C'est une grosse boule de roche grise éclairée par le soleil.",
 "talk_moon_phases_2": "La Lune tourne autour de la Terre. En chemin, on voit plus ou moins de son côté éclairé par le soleil.",
 "talk_moon_phases_3": "C'est pour ça que la Lune grandit, d'un fin croissant jusqu'à la pleine lune, puis rapetisse.",
 "q_moon_light": "D'où vient la lumière de la Lune : {first} ou {second} ?",
 "opt_from_sun": "du soleil",
 "opt_own_light": "sa propre lumière",
 "step_why_moon_light": "C'est la lumière du soleil. La Lune est comme un grand miroir gris et poussiéreux qui nous renvoie un peu de lumière du soleil.",
 "q_full_to_full": "Combien de temps y a-t-il d'une pleine lune à la suivante : {first} ou {second} ?",
 "opt_about_month": "environ un mois",
 "opt_one_week": "une semaine",
 "step_why_full_to_full": "Environ un mois – 29 jours et demi. Dans beaucoup de langues, le mot mois vient même du mot lune.",
 "hint_moon_phases": "Le mot mois a un lien avec la Lune.",
 "close_moon_phases_1": "Demande-moi ce soir à quoi ressemble la Lune, et je te dirai dans quelle phase elle est.",
 "topic_planets_order": "les planètes",
 "talk_planets_order_1": "Huit planètes tournent autour du soleil. Les voici, en commençant par la plus proche :",
 "talk_planets_order_2": "Mercure, Vénus, la Terre, Mars – puis les grosses : Jupiter, Saturne, Uranus et Neptune.",
 "talk_planets_order_3": "Les quatre premières sont petites et en roche. Les quatre dernières sont des géantes de gaz et de glace.",
 "q_closest_planet": "Quelle planète est la plus proche du soleil : {first} ou {second} ?",
 "step_why_closest_planet": "C'est Mercure. Elle fait le tour du soleil en seulement 88 jours. Neptune est la plus loin et met 165 ans.",
 "q_our_planet": "Sur quelle planète vivons-nous : {first} ou {second} ?",
 "step_why_our_planet": "Nous vivons sur la Terre, la troisième planète depuis le soleil – ni trop chaude ni trop froide, avec de l'eau et de l'air.",
 "hint_planets_order": "Mercure, Vénus, la Terre, Mars …",
 "close_planets_order_1": "Tu peux les dire toi-même ? Mercure, Vénus, la Terre, Mars, Jupiter, Saturne, Uranus, Neptune.",
 "topic_stars_suns": "les étoiles",
 "talk_stars_suns_1": "Les étoiles sont des soleils – comme notre soleil, mais si loin qu'elles ressemblent à de petits points.",
 "talk_stars_suns_2": "Certaines sont bien plus grandes que le soleil, d'autres plus petites. Leur lumière a voyagé pendant des années pour arriver jusqu'à tes yeux.",
 "talk_stars_suns_3": "Au nord, il y a une étoile qui reste au même endroit toute la nuit : l'étoile Polaire. La Grande Ourse la montre du doigt.",
 "q_what_star": "Qu'est-ce qu'une étoile : {first} ou {second} ?",
 "opt_far_sun": "un soleil très lointain",
 "opt_small_lamp": "une petite lampe dans le ciel",
 "step_why_what_star": "Une étoile est un soleil très lointain. L'étoile la plus proche après le soleil est si loin que sa lumière met quatre ans pour arriver ici.",
 "q_north_star": "Est-ce que l'étoile Polaire se déplace dans le ciel pendant la nuit : {first} ou {second} ?",
 "opt_stays": "elle reste immobile",
 "opt_moves": "elle se déplace",
 "step_why_north_star": "Elle reste immobile. Elle est juste au-dessus du pôle Nord, alors tout le ciel semble tourner autour d'elle.",
 "hint_stars_suns": "Notre soleil en est une.",
 "close_stars_suns_1": "Un soir sans nuages, cherche la Grande Casserole – et suis ses deux étoiles de devant jusqu'à l'étoile Polaire.",
 "topic_solar_system": "le système solaire",
 "talk_solar_system_1": "Le système solaire, c'est le soleil et tout ce qui tourne autour : huit planètes, leurs lunes et plein de choses plus petites.",
 "talk_solar_system_2": "Les quatre planètes les plus proches sont en roche. Jupiter, Saturne, Uranus et Neptune sont des géantes de gaz et de glace, et toutes les quatre ont des anneaux.",
 "talk_solar_system_3": "Entre Mars et Jupiter, il y a plein de cailloux qu'on appelle des astéroïdes. Et très loin, il y a des comètes : des boules de glace et de poussière.",
 "talk_solar_system_4": "Quand une comète s'approche du soleil, sa glace se réchauffe et elle reçoit une longue queue brillante.",
 "q_jupiter_made": "De quoi est surtout faite Jupiter : {first} ou {second} ?",
 "opt_gas": "de gaz",
 "opt_rock": "de roche",
 "step_why_jupiter_made": "Surtout de gaz – de l'hydrogène et de l'hélium, comme le soleil. On ne peut pas se poser sur Jupiter : il n'y a rien sur quoi marcher.",
 "q_comet_tail": "De quoi est faite la queue d'une comète : {first} ou {second} ?",
 "opt_ice_dust": "de glace et de poussière",
 "opt_fire": "de feu",
 "step_why_comet_tail": "De glace et de poussière que le soleil réchauffe jusqu'à ce qu'elles s'échappent. La queue pointe toujours à l'opposé du soleil.",
 "hint_solar_system": "Pense aux planètes géantes et au froid tout là-bas.",
 "close_solar_system_1": "Essaie « quelle planète ? » – je te donne un indice et tu devines la planète.",
 "topic_seasons": "les saisons",
 "talk_seasons_1": "La Terre est un peu penchée – comme une toupie qui penche d'un côté.",
 "talk_seasons_2": "En été, notre moitié de la Terre penche vers le soleil. Le soleil monte haut, les jours sont longs, et il fait chaud.",
 "talk_seasons_3": "En hiver, notre moitié penche de l'autre côté. Le soleil reste bas, et les jours sont courts et froids.",
 "q_why_summer": "Pourquoi fait-il été : {first} ou {second} ?",
 "opt_tilt": "la Terre penche vers le soleil",
 "opt_closer": "la Terre est plus près du soleil",
 "step_why_why_summer": "Parce que la Terre est penchée. En fait, la Terre est un peu plus près du soleil en janvier qu'en juillet.",
 "q_south_summer": "Est-ce que c'est l'été en Australie quand c'est l'hiver chez nous : {first} ou {second} ?",
 "opt_true": "oui",
 "opt_false": "non",
 "step_why_south_summer": "Oui ! Quand notre moitié penche loin du soleil, la moitié sud penche vers lui. En Australie, Noël tombe en été.",
 "hint_seasons": "Pense à la façon dont la Terre penche.",
 "close_seasons_1": "Le jour le plus court de l'année est vers le 21 décembre, et le plus long vers le 21 juin.",
 "topic_eclipses": "les éclipses",
 "talk_eclipses_1": "Parfois, le soleil, la Terre et la Lune sont parfaitement alignés. Alors il y a une éclipse.",
 "talk_eclipses_2": "Pendant une éclipse de Lune, l'ombre de la Terre tombe sur la Lune, qui peut devenir rouge foncé.",
 "talk_eclipses_3": "Pendant une éclipse de soleil, la Lune glisse devant le soleil et le cache – un peu ou complètement.",
 "q_lunar_when": "Quand peut-il y avoir une éclipse de Lune : à la {first} ou à la {second} ?",
 "opt_full_moon": "pleine lune",
 "opt_new_moon": "nouvelle lune",
 "step_why_lunar_when": "À la pleine lune – la Terre est alors entre le soleil et la Lune, et son ombre peut atteindre la Lune. Une éclipse de soleil arrive à la nouvelle lune.",
 "q_solar_look": "Comment peut-on regarder une éclipse de soleil : avec {first} ou avec {second} ?",
 "opt_eclipse_glasses": "de vraies lunettes d'éclipse",
 "opt_sunglasses": "des lunettes de soleil",
 "step_why_solar_look": "Seulement avec de vraies lunettes d'éclipse ou un sténopé. Les lunettes de soleil ne protègent pas les yeux – ne regarde jamais le soleil directement.",
 "hint_eclipses": "Où doit être la Terre pour que son ombre atteigne la Lune ?",
 "close_eclipses_1": "Demande-moi « quand est la prochaine éclipse ? », et je te parlerai de la prochaine visible d'ici.",
 "topic_shooting_stars": "les étoiles filantes",
 "talk_shooting_stars_1": "Une étoile filante n'est pas une étoile. C'est un minuscule grain de poussière venu de l'espace, souvent pas plus gros qu'un grain de sable.",
 "talk_shooting_stars_2": "Il entre dans l'air si vite qu'il se met à briller et brûle, très haut au-dessus de nous.",
 "talk_shooting_stars_3": "Quand la Terre traverse la traînée de poussière d'une comète, il y en a beaucoup à la fois : une pluie d'étoiles filantes.",
 "q_are_stars": "Est-ce qu'une étoile filante est une étoile : {first} ou {second} ?",
 "opt_dust": "non, un grain de poussière",
 "opt_real_stars": "oui, une vraie étoile",
 "step_why_are_stars": "C'est un grain de poussière. Une vraie étoile est un soleil, bien plus grand que la Terre – elle ne peut pas tomber.",
 "q_how_high": "À quelle hauteur une étoile filante brûle-t-elle : {first} ou {second} ?",
 "opt_about_100_km": "à environ 100 kilomètres",
 "opt_in_the_garden": "dans le jardin",
 "step_why_how_high": "À environ 100 kilomètres – bien plus haut que les avions. Elles n'atteignent presque jamais le sol.",
 "hint_shooting_stars": "Pense à sa toute petite taille.",
 "close_shooting_stars_1": "Demande-moi « quand y a-t-il des étoiles filantes ? », et je te parlerai de la prochaine grande pluie.",
 "topic_constellations": "les constellations",
 "talk_constellations_1": "Il y a très longtemps, les gens voyaient des images dans les étoiles : un ours, un chasseur, un cygne. On les appelle des constellations.",
 "talk_constellations_2": "Aujourd'hui, il y en a 88, et elles couvrent tout le ciel comme les pièces d'un puzzle.",
 "talk_constellations_3": "Les sept étoiles brillantes de la Grande Ourse, on les appelle la Grande Casserole.",
 "talk_constellations_4": "Les étoiles d'une constellation semblent seulement proches. La plupart sont très loin les unes des autres.",
 "q_close_together": "Est-ce que les étoiles d'une constellation sont proches les unes des autres : {first} ou {second} ?",
 "opt_far_apart": "non, très éloignées",
 "opt_close": "oui, proches",
 "step_why_close_together": "Elles sont très éloignées. Elles semblent proches seulement parce qu'on les voit dans la même direction.",
 "q_find_north": "Comment trouve-t-on l'étoile Polaire : avec {first} ou avec {second} ?",
 "opt_pointer_stars": "les deux étoiles de devant de la Grande Casserole",
 "opt_brightest_star": "l'étoile la plus brillante du ciel",
 "step_why_find_north": "Suis vers le haut les deux étoiles de devant de la Grande Casserole. L'étoile Polaire n'est pas la plus brillante – mais elle ne bouge pas.",
 "hint_constellations": "La Grande Casserole peut t'aider.",
 "close_constellations_1": "Dis « montre-moi la carte du ciel », et je te montrerai les constellations au-dessus de toi ce soir.",
 "topic_spaceflight": "les voyages dans l'espace",
 "talk_spaceflight_1": "Pour aller dans l'espace, une fusée doit aller très vite – environ 28 000 kilomètres à l'heure.",
 "talk_spaceflight_2": "La Station spatiale internationale tourne autour de la Terre à environ 400 kilomètres d'altitude, avec des astronautes à bord.",
 "talk_spaceflight_3": "Personne n'est encore allé sur Mars. Mais des robots à roues, des rovers, y roulent et nous envoient des photos.",
 "q_mars_drivers": "Qui roule sur Mars : {first} ou {second} ?",
 "opt_robots": "des robots",
 "opt_astronauts": "des astronautes",
 "step_why_mars_drivers": "Des robots. Des humains ont marché sur la Lune, mais jamais sur Mars – le voyage prendrait plus de six mois.",
 "q_iss_round": "Combien de temps met la station spatiale pour faire le tour de la Terre : {first} ou {second} ?",
 "opt_ninety_minutes": "environ une heure et demie",
 "step_why_iss_round": "Environ une heure et demie. Les astronautes voient le soleil se lever et se coucher 16 fois par jour.",
 "hint_spaceflight": "La station spatiale va très, très vite.",
 "close_spaceflight_1": "Peut-être que quelqu'un de ta classe ira un jour sur Mars.",
 "topic_how_big": "grand comment et loin comment",
 "talk_how_big_1": "L'espace est si grand qu'on a du mal à l'imaginer. Essayons avec quelques devinettes.",
 "talk_how_big_2": "Je pose une question, et tu choisis une réponse parmi trois.",
 "q_earths_in_sun": "Combien de Terres pourraient tenir dans le soleil : {first}, {second} ou {third} ?",
 "opt_a_thousand": "mille",
 "opt_a_million": "un million",
 "opt_a_billion": "un milliard",
 "step_why_earths_in_sun": "Environ un million – en fait 1,3 million. Le soleil est {sun_wide} fois plus large que la Terre.",
 "hint_earths_in_sun": "Le soleil est plus de cent fois plus large que la Terre.",
 "q_jupiter_earths": "Combien de Terres pourrait-on aligner d'un bord à l'autre de Jupiter : {first}, {second} ou {third} ?",
 "opt_two": "deux",
 "opt_eleven": "onze",
 "opt_a_hundred": "cent",
 "step_why_jupiter_earths": "Environ {jupiter_wide}. Jupiter est la plus grosse planète – toutes les autres planètes pourraient tenir dedans.",
 "hint_jupiter_earths": "Jupiter est grosse, mais bien plus petite que le soleil.",
 "q_walk_moon": "Si on pouvait marcher jusqu'à la Lune sans s'arrêter, combien de temps faudrait-il : {first}, {second} ou {third} ?",
 "opt_nine_days": "neuf jours",
 "opt_nine_years": "neuf ans",
 "opt_nine_hundred_years": "neuf cents ans",
 "step_why_walk_moon": "Environ {walk_years} ans, jour et nuit. La Lune est à 384 000 kilomètres.",
 "hint_walk_moon": "C'est très loin – mais pas aussi loin que le soleil.",
 "q_light_sun": "Combien de temps met la lumière du soleil pour arriver jusqu'à nous : {first}, {second} ou {third} ?",
 "opt_eight_seconds": "huit secondes",
 "opt_eight_minutes": "huit minutes",
 "opt_eight_hours": "huit heures",
 "step_why_light_sun": "{sun_minutes} minutes et {sun_seconds} secondes. Quand tu vois le soleil, tu le vois tel qu'il était il y a 8 minutes.",
 "hint_light_sun": "La lumière est ce qu'il y a de plus rapide, et le soleil est à 150 millions de kilomètres.",
 "q_light_moon": "Combien de temps met la lumière de la Lune pour arriver jusqu'à nous : {first}, {second} ou {third} ?",
 "opt_one_second": "environ une seconde",
 "opt_one_minute": "une minute",
 "opt_one_hour": "une heure",
 "step_why_light_moon": "Un peu plus d'une seconde. En une seconde, la lumière pourrait faire sept fois le tour de la Terre.",
 "hint_light_moon": "La Lune est bien plus proche que le soleil.",
 "q_moon_distance": "À quelle distance est la Lune : {first}, {second} ou {third} ?",
 "opt_km_384": "384 kilomètres",
 "opt_km_384_thousand": "384 mille kilomètres",
 "opt_km_384_million": "384 millions de kilomètres",
 "step_why_moon_distance": "Environ 384 mille kilomètres. Trente Terres pourraient tenir en rang entre nous et la Lune.",
 "hint_moon_distance": "Les astronautes ont mis trois jours pour y aller.",
 "q_sun_distance": "À quelle distance est le soleil : {first}, {second} ou {third} ?",
 "opt_km_150_thousand": "150 mille kilomètres",
 "opt_km_150_million": "150 millions de kilomètres",
 "opt_km_150_billion": "150 milliards de kilomètres",
 "step_why_sun_distance": "Environ 150 millions de kilomètres. Un avion mettrait environ 20 ans pour y aller.",
 "hint_sun_distance": "Il est environ 400 fois plus loin que la Lune.",
 "q_mars_age": "Une année sur Mars dure presque deux des nôtres. Si tu as {age} ans sur Terre, quel âge as-tu sur Mars : {first}, {second} ou {third} ?",
 "step_why_mars_age": "Environ {answer}. Mars met 687 jours pour faire le tour du soleil, alors on y a moins d'anniversaires.",
 "hint_mars_age": "Une année martienne est plus longue, donc on en a moins.",
 "close_how_big_1": "L'espace est immense – et nous n'en sommes qu'un tout petit morceau.",
 "topic_which_planet": "quelle planète",
 "talk_which_planet_1": "Je pense à une planète. Je te donne un indice, et tu devines laquelle c'est.",
 "q_planet_red": "Cette planète a l'air rouge, parce que son sol est plein de rouille. C'est {first}, {second} ou {third} ?",
 "step_why_planet_red": "C'est Mars – la planète rouge.",
 "hint_planet_red": "Des robots y roulent.",
 "q_planet_rings": "Cette planète a de grands anneaux brillants faits de glace. C'est {first}, {second} ou {third} ?",
 "step_why_planet_rings": "C'est Saturne. Les autres géantes ont aussi des anneaux, mais ceux de Saturne sont de loin les plus grands et les plus brillants.",
 "hint_planet_rings": "C'est la deuxième plus grosse planète.",
 "q_planet_biggest": "C'est la plus grosse planète de toutes. C'est {first}, {second} ou {third} ?",
 "step_why_planet_biggest": "C'est Jupiter – toutes les autres planètes pourraient tenir dedans.",
 "hint_planet_biggest": "C'est une géante gazeuse, la cinquième depuis le soleil.",
 "q_planet_home": "Cette planète a de l'eau, de l'air – et toi ! C'est {first}, {second} ou {third} ?",
 "step_why_planet_home": "C'est la Terre, bien sûr.",
 "hint_planet_home": "Regarde sous tes pieds.",
 "q_planet_closest": "Cette planète est la plus proche du soleil. C'est {first}, {second} ou {third} ?",
 "step_why_planet_closest": "C'est Mercure – la plus petite planète et la plus rapide autour du soleil.",
 "hint_planet_closest": "C'est la première de la liste.",
 "q_planet_hottest": "C'est la planète la plus chaude – assez chaude pour faire fondre du plomb. C'est {first}, {second} ou {third} ?",
 "step_why_planet_hottest": "C'est Vénus. Ses nuages épais gardent la chaleur, alors elle est même plus chaude que Mercure.",
 "hint_planet_hottest": "C'est la planète la plus brillante de notre ciel.",
 "q_planet_on_its_side": "Cette planète est couchée sur le côté quand elle tourne autour du soleil. C'est {first}, {second} ou {third} ?",
 "step_why_planet_on_its_side": "C'est Uranus – sans doute que quelque chose de gros l'a heurtée il y a très longtemps.",
 "hint_planet_on_its_side": "C'est une géante de glace, la septième depuis le soleil.",
 "q_planet_farthest": "Cette planète est la plus loin du soleil. C'est {first}, {second} ou {third} ?",
 "step_why_planet_farthest": "C'est Neptune. Elle met 165 ans pour faire un tour du soleil.",
 "hint_planet_farthest": "C'est la dernière de la liste.",
 "q_planet_backwards": "Cette planète tourne dans l'autre sens, alors le soleil s'y lève à l'ouest. C'est {first}, {second} ou {third} ?",
 "step_why_planet_backwards": "C'est Vénus – et elle tourne si lentement qu'un jour y dure plus longtemps qu'une année.",
 "hint_planet_backwards": "C'est notre voisine, plus près du soleil.",
 "q_planet_volcano": "Cette planète a le plus grand volcan du système solaire, presque trois fois plus haut que l'Everest. C'est {first}, {second} ou {third} ?",
 "step_why_planet_volcano": "C'est Mars. Le volcan s'appelle Olympus Mons.",
 "hint_planet_volcano": "C'est la planète rouge.",
 "q_planet_red_spot": "Cette planète a une tempête plus grande que toute la Terre – une énorme tache rouge. C'est {first}, {second} ou {third} ?",
 "step_why_planet_red_spot": "C'est Jupiter. La Grande Tache rouge souffle depuis des centaines d'années.",
 "hint_planet_red_spot": "C'est la plus grosse planète.",
 "q_planet_short_year": "Sur cette planète, une année ne dure que 88 jours. C'est {first}, {second} ou {third} ?",
 "step_why_planet_short_year": "C'est Mercure – elle est la plus proche du soleil, alors son tour est le plus court.",
 "hint_planet_short_year": "Pense à celle qui est la plus proche du soleil.",
 "q_planet_windy": "Cette planète a les vents les plus forts du système solaire. C'est {first}, {second} ou {third} ?",
 "step_why_planet_windy": "C'est Neptune – le vent y souffle à plus de 2 000 kilomètres à l'heure.",
 "hint_planet_windy": "C'est la planète la plus lointaine.",
 "q_planet_would_float": "Cette planète est si légère pour sa taille qu'elle flotterait dans une baignoire géante. C'est {first}, {second} ou {third} ?",
 "step_why_planet_would_float": "C'est Saturne – elle est plus légère que l'eau pour sa taille.",
 "hint_planet_would_float": "Elle a de grands anneaux.",
 "close_which_planet_1": "Bien deviné ! Demande-moi « est-ce que je peux voir Jupiter ce soir ? », et tu pourras peut-être en voir une pour de vrai."
})
F.update({
 "topic_day_night.voc": [
  "le jour et la nuit",
  "jour et nuit"
 ],
 "topic_moon_phases.voc": [
  "les phases de la lune",
  "phases de la lune"
 ],
 "topic_planets_order.voc": [
  "les planètes",
  "planètes"
 ],
 "topic_stars_suns.voc": [
  "les étoiles",
  "étoiles"
 ],
 "topic_solar_system.voc": [
  "le système solaire",
  "système solaire",
  "comètes"
 ],
 "topic_seasons.voc": [
  "les saisons",
  "saisons"
 ],
 "topic_eclipses.voc": [
  "les éclipses",
  "éclipses",
  "éclipse"
 ],
 "topic_shooting_stars.voc": [
  "les étoiles filantes",
  "étoiles filantes"
 ],
 "topic_constellations.voc": [
  "les constellations",
  "constellations"
 ],
 "topic_spaceflight.voc": [
  "les voyages dans l'espace",
  "fusées",
  "astronautes"
 ],
 "topic_how_big.voc": [
  "grand comment et loin comment",
  "grand comment",
  "loin comment"
 ],
 "topic_which_planet.voc": [
  "quelle planète",
  "devine la planète"
 ],
 "opt_earth_spins.voc": [
  "la terre tourne",
  "la terre"
 ],
 "opt_sun_moves.voc": [
  "le soleil fait le tour",
  "le soleil"
 ],
 "opt_one_day.voc": [
  "un jour",
  "jour"
 ],
 "opt_one_year.voc": [
  "un an",
  "une année",
  "an"
 ],
 "opt_from_sun.voc": [
  "du soleil",
  "soleil"
 ],
 "opt_own_light.voc": [
  "sa propre lumière",
  "propre lumière"
 ],
 "opt_about_month.voc": [
  "environ un mois",
  "un mois",
  "mois"
 ],
 "opt_one_week.voc": [
  "une semaine",
  "semaine"
 ],
 "opt_far_sun.voc": [
  "un soleil lointain",
  "un soleil"
 ],
 "opt_small_lamp.voc": [
  "une petite lampe",
  "lampe"
 ],
 "opt_stays.voc": [
  "elle reste immobile",
  "immobile"
 ],
 "opt_moves.voc": [
  "elle se déplace",
  "se déplace",
  "bouge"
 ],
 "opt_gas.voc": [
  "gaz",
  "de gaz"
 ],
 "opt_rock.voc": [
  "roche",
  "de roche"
 ],
 "opt_ice_dust.voc": [
  "glace et poussière",
  "glace",
  "poussière"
 ],
 "opt_fire.voc": [
  "feu",
  "de feu"
 ],
 "opt_tilt.voc": [
  "penche",
  "penchée"
 ],
 "opt_closer.voc": [
  "plus près du soleil",
  "plus près"
 ],
 "opt_true.voc": [
  "oui",
  "vrai"
 ],
 "opt_false.voc": [
  "non",
  "faux"
 ],
 "opt_full_moon.voc": [
  "pleine lune"
 ],
 "opt_new_moon.voc": [
  "nouvelle lune"
 ],
 "opt_eclipse_glasses.voc": [
  "lunettes d'éclipse",
  "vraies lunettes d'éclipse"
 ],
 "opt_sunglasses.voc": [
  "lunettes de soleil"
 ],
 "opt_dust.voc": [
  "un grain de poussière",
  "poussière"
 ],
 "opt_real_stars.voc": [
  "une vraie étoile",
  "vraie étoile"
 ],
 "opt_about_100_km.voc": [
  "100 kilomètres",
  "cent kilomètres"
 ],
 "opt_in_the_garden.voc": [
  "dans le jardin",
  "jardin"
 ],
 "opt_far_apart.voc": [
  "très éloignées",
  "éloignées",
  "loin"
 ],
 "opt_close.voc": [
  "proches",
  "près"
 ],
 "opt_pointer_stars.voc": [
  "la grande casserole",
  "étoiles de devant"
 ],
 "opt_brightest_star.voc": [
  "l'étoile la plus brillante",
  "la plus brillante"
 ],
 "opt_robots.voc": [
  "des robots",
  "robots",
  "rovers"
 ],
 "opt_astronauts.voc": [
  "des astronautes",
  "astronautes",
  "humains"
 ],
 "opt_ninety_minutes.voc": [
  "une heure et demie",
  "quatre-vingt-dix minutes",
  "90 minutes"
 ],
 "opt_a_thousand.voc": [
  "mille",
  "1000"
 ],
 "opt_a_million.voc": [
  "un million",
  "million"
 ],
 "opt_a_billion.voc": [
  "un milliard",
  "milliard"
 ],
 "opt_two.voc": [
  "deux",
  "2"
 ],
 "opt_eleven.voc": [
  "onze",
  "11"
 ],
 "opt_a_hundred.voc": [
  "cent",
  "100"
 ],
 "opt_nine_days.voc": [
  "neuf jours",
  "jours"
 ],
 "opt_nine_years.voc": [
  "neuf ans"
 ],
 "opt_nine_hundred_years.voc": [
  "neuf cents ans",
  "900 ans"
 ],
 "opt_eight_seconds.voc": [
  "huit secondes",
  "secondes"
 ],
 "opt_eight_minutes.voc": [
  "huit minutes",
  "minutes"
 ],
 "opt_eight_hours.voc": [
  "huit heures",
  "heures"
 ],
 "opt_one_second.voc": [
  "une seconde",
  "seconde"
 ],
 "opt_one_minute.voc": [
  "une minute",
  "minute"
 ],
 "opt_one_hour.voc": [
  "une heure",
  "heure"
 ],
 "opt_km_384.voc": [
  "384 kilomètres",
  "seulement 384"
 ],
 "opt_km_384_thousand.voc": [
  "384 mille",
  "mille"
 ],
 "opt_km_384_million.voc": [
  "384 millions",
  "millions"
 ],
 "opt_km_150_thousand.voc": [
  "150 mille",
  "mille"
 ],
 "opt_km_150_million.voc": [
  "150 millions",
  "millions"
 ],
 "opt_km_150_billion.voc": [
  "150 milliards",
  "milliards"
 ],
 "lesson.intent": [
  "apprends-moi l'espace",
  "apprends-moi l'astronomie",
  "lance le professeur de l'espace",
  "apprends-moi {topic}",
  "parlons de {topic}",
  "je veux apprendre {topic}",
  "jouons à {topic}"
 ],
 "progress.intent": [
  "qu'avons-nous vu avec le professeur de l'espace",
  "qu'est-ce que j'ai appris sur l'espace"
 ]
})

PANEL["space.intro"] = "Le ciel là où tu es. Demande « qu'est-ce que je peux voir dans le ciel ce soir ? », « à quelle heure le soleil se couche ? », « quand est la pleine lune ? », « est-ce que je peux voir Jupiter ce soir ? », « quand y a-t-il des étoiles filantes ? » ou « quand est la prochaine éclipse ? ». Tout est calculé sur cet appareil pour son lieu et l'heure actuelle – rien n'est pris sur internet. Dis « montre-moi la carte du ciel » pour voir le ciel au-dessus de toi, et « apprends-moi l'espace » pour des leçons et de petites devinettes sur le jour et la nuit, la Lune, les planètes, les étoiles et la taille de tout ça."


# Milestone 4: levels 3 and 4, star signs, myth or fact, find it tonight – machine translated from English, not reviewed
TJ.update({
 "title_sign": "Le Soleil et les signes du zodiaque",
 "sign_sun_in": "Aujourd'hui, la constellation derrière le Soleil est {con}.",
 "sign_same": "C'est aussi le signe du calendrier en ce moment : {con}.",
 "sign_calendar": "Le signe du calendrier en ce moment, c'est pourtant {con}.",
 "sign_why": "Ils ne correspondent pas, parce que l'axe de la Terre oscille lentement comme une toupie. Depuis que les signes ont reçu leur nom il y a plus de 2000 ans, le ciel s'est décalé de presque un signe entier.",
 "sign_oph": "Ophiuchus ne fait même pas partie des douze signes, alors que le Soleil la traverse chaque année fin novembre et en décembre.",
 "sign_astrology": "Les horoscopes reposent sur les signes du zodiaque. C'est une vieille tradition que beaucoup de gens connaissent et aiment bien, mais ce n'est pas de la science : les étoiles ne décident pas qui tu es ni ce qui va t'arriver.",
 "title_find": "Trouve-le dans le ciel",
 "find_intro_now": "Sortons trouver quelque chose dans le ciel tout de suite.",
 "find_intro_later": "Ce soir à {time}, quand il fera nuit, tu pourras sortir et trouver ceux-ci.",
 "find_eyes": "Mets-toi dans un endroit sombre, loin des lampes, et laisse quelques minutes à tes yeux pour s'habituer à l'obscurité.",
 "find_nothing": "Il n'y a pas grand-chose de facile à trouver ce soir. Réessaie un autre soir – et demande-moi ce qu'il y a dans le ciel.",
 "find_moon": "D'abord la Lune : regarde {height} {dir}.",
 "find_planet": "Ensuite {planet} : un point brillant qui ne scintille pas, {height} {dir}.",
 "find_figure": "Et puis {con} : regarde {height} {dir}.",
 "find_found_q": "Tu l'as trouvé ?",
 "find_yes": "Bravo !",
 "find_hint_moon": "Elle est peut-être derrière une maison ou un arbre. Déplace-toi un peu, ou regarde de nouveau plus tard ce soir.",
 "find_hint_planet": "{Planet} brille plus que les étoiles autour, et sa lumière est calme alors que les étoiles scintillent.",
 "find_hint_figure": "Cherche d'abord les étoiles les plus brillantes dans cette direction, puis le dessin entre elles. La carte du ciel peut t'aider – demande-moi simplement de la montrer.",
 "find_done": "Voilà le ciel de ce soir. Bonne observation !",
 "topic_star_lives": "la vie des étoiles",
 "talk_star_lives_1": "Les étoiles naissent dans d'immenses nuages de gaz et de poussière. Là où le nuage est le plus dense, la gravité le rassemble jusqu'à ce qu'il fasse si chaud au centre que l'étoile se met à briller.",
 "talk_star_lives_2": "Une étoile comme le Soleil brille pendant environ dix milliards d'années. Notre Soleil en est à peu près à la moitié.",
 "talk_star_lives_3": "À la fin, le Soleil gonflera pour devenir une géante rouge, rejettera ses couches extérieures et laissera un petit cœur très chaud : une naine blanche.",
 "talk_star_lives_4": "Seules les étoiles beaucoup plus lourdes que le Soleil finissent dans une énorme explosion, une supernova – et les toutes plus lourdes laissent derrière elles un trou noir.",
 "q_star_born": "Où naissent les étoiles : {first} ou {second} ?",
 "opt_in_clouds": "dans des nuages de gaz et de poussière",
 "opt_from_planets": "à partir de planètes",
 "step_why_star_born": "Dans des nuages de gaz et de poussière. La gravité rassemble le gaz jusqu'à ce qu'au centre, il fasse si chaud et si dense que l'hydrogène fusionne en hélium – et l'étoile brille.",
 "q_sun_end": "Que deviendra notre Soleil tout à la fin : {first} ou {second} ?",
 "opt_white_dwarf": "une naine blanche",
 "opt_black_hole": "un trou noir",
 "step_why_sun_end": "Une naine blanche. Le Soleil est bien trop léger pour devenir un trou noir – il faut une étoile bien plus lourde. Et ça n'arrivera pas avant environ cinq milliards d'années.",
 "hint_star_lives": "Pense au poids du Soleil comparé aux plus grosses étoiles.",
 "close_star_lives_1": "Le fer de ton sang et le calcium de tes os ont été fabriqués dans des étoiles mortes bien avant la naissance du Soleil. Tu es fait de poussière d'étoiles.",
 "topic_galaxies": "les galaxies et les années-lumière",
 "talk_galaxies_1": "Le Soleil est une étoile parmi des centaines de milliards dans notre galaxie, la Voie lactée – une immense spirale plate à l'intérieur de laquelle nous vivons.",
 "talk_galaxies_2": "Par une nuit noire, tu la vois comme une bande pâle à travers le ciel. Cette bande, c'est la lumière de milliards d'étoiles, bien trop loin pour les voir une par une.",
 "talk_galaxies_3": "Là-bas, on mesure les distances en années-lumière : la distance que parcourt la lumière en un an – presque dix mille milliards de kilomètres.",
 "talk_galaxies_4": "La grande galaxie la plus proche, Andromède, est à deux millions et demi d'années-lumière. Depuis un endroit bien sombre, tu peux la voir à l'œil nu comme une petite tache pâle.",
 "q_light_year": "Une année-lumière, c'est {first} ou {second} ?",
 "opt_a_distance": "une distance",
 "opt_a_time": "une durée",
 "step_why_light_year": "Une distance – celle que parcourt la lumière en un an. Le mot année est juste là pour dire combien de temps la lumière a voyagé.",
 "q_milky_way_stars": "Combien d'étoiles y a-t-il dans la Voie lactée : {first} ou {second} ?",
 "opt_hundreds_of_billions": "des centaines de milliards",
 "opt_a_few_thousand": "quelques milliers",
 "step_why_milky_way_stars": "Des centaines de milliards. À l'œil nu, tu en vois au plus quelques milliers par une nuit noire – une toute petite partie.",
 "hint_galaxies": "Pense à la distance que la lumière peut parcourir en une année entière.",
 "close_galaxies_1": "Et la Voie lactée n'est qu'une galaxie parmi peut-être deux mille milliards dans l'univers que nous pouvons voir.",
 "topic_black_holes": "les trous noirs",
 "talk_black_holes_1": "Un trou noir, c'est un endroit où tant de matière est tassée que la gravité ne laisse rien sortir – pas même la lumière.",
 "talk_black_holes_2": "La limite d'où l'on ne peut pas revenir s'appelle l'horizon des événements. En dehors, un trou noir attire comme n'importe quel objet lourd.",
 "talk_black_holes_3": "En 2019, l'Event Horizon Telescope – des radiotélescopes du monde entier qui travaillent ensemble – a montré la première image de l'ombre d'un trou noir : un centre sombre entouré d'un anneau de gaz chaud et lumineux.",
 "talk_black_holes_4": "Au centre de notre propre galaxie, il y a un trou noir quatre millions de fois plus lourd que le Soleil. Il est très loin, et nous sommes tout à fait en sécurité.",
 "q_bh_light": "La lumière peut-elle sortir de l'intérieur d'un trou noir : {first} ou {second} ?",
 "step_why_bh_light": "Non. À l'intérieur de l'horizon des événements, même la lumière est retenue – c'est pour ça qu'il est noir.",
 "q_bh_picture": "Que montre la célèbre image d'un trou noir : {first} ou {second} ?",
 "opt_shadow": "son ombre sombre entourée de gaz lumineux",
 "opt_inside": "à quoi il ressemble à l'intérieur",
 "step_why_bh_picture": "L'ombre entourée de gaz lumineux. Personne ne peut voir à l'intérieur d'un trou noir – aucune lumière n'en sort.",
 "hint_black_holes": "Que te dit le mot noir sur la lumière ?",
 "close_black_holes_1": "Si l'on remplaçait le Soleil par un trou noir du même poids, la Terre continuerait à tourner autour exactement pareil – il ferait juste noir et froid.",
 "topic_big_bang": "le Big Bang",
 "talk_big_bang_1": "Il y a environ 13,8 milliards d'années, tout l'univers que nous pouvons voir était tassé, incroyablement chaud et dense. Depuis, il s'étend et se refroidit.",
 "talk_big_bang_2": "Nous le savons parce que les galaxies lointaines s'éloignent de nous – plus elles sont loin, plus elles vont vite – et parce que nous captons encore la faible lueur du début brûlant, partout dans le ciel.",
 "talk_big_bang_3": "Le Big Bang n'était pas une explosion à un endroit. C'est l'espace lui-même qui s'étire, partout à la fois.",
 "q_universe_age": "Quel âge a l'univers : {first} ou {second} ?",
 "opt_about_14_billion": "environ 14 milliards d'années",
 "opt_about_6000": "environ 6000 ans",
 "step_why_universe_age": "Environ 13,8 milliards d'années. La Terre a environ 4,5 milliards d'années – un tiers de ça.",
 "q_expanding": "Qu'est-ce qui est vrai pour l'univers : {first} ou {second} ?",
 "opt_getting_bigger": "il grandit",
 "opt_staying_same": "il garde toujours la même taille",
 "step_why_expanding": "Il grandit. Les galaxies s'éloignent les unes des autres parce que l'espace entre elles s'étire.",
 "hint_big_bang": "Pense aux galaxies qui s'éloignent de nous.",
 "close_big_bang_1": "Quand tu regardes Andromède, tu vois une lumière partie il y a deux millions et demi d'années. Regarder loin, c'est regarder dans le passé.",
 "topic_exoplanets": "les planètes autour d'autres étoiles",
 "talk_exoplanets_1": "Beaucoup d'étoiles ont aussi des planètes. On les appelle des exoplanètes, et on en a trouvé plus de cinq mille.",
 "talk_exoplanets_2": "Elles sont bien trop petites et faibles pour être vues à côté de leur étoile brillante. La plupart sont trouvées parce que l'étoile faiblit un tout petit peu chaque fois qu'une planète passe devant, ou parce que l'étoile bouge un peu quand la planète la tire.",
 "talk_exoplanets_3": "Certaines sont peut-être juste à la bonne distance de leur étoile pour que l'eau y soit liquide. Si quelque chose y vit, personne ne le sait encore.",
 "q_exo_what": "Qu'est-ce qu'une exoplanète : {first} ou {second} ?",
 "opt_planet_other_star": "une planète autour d'une autre étoile",
 "opt_new_star": "une nouvelle étoile",
 "step_why_exo_what": "Une planète autour d'une autre étoile que le Soleil – exo veut dire en dehors.",
 "q_exo_found": "Comment trouve-t-on la plupart des exoplanètes : {first} ou {second} ?",
 "opt_star_dims": "l'étoile faiblit un peu quand la planète passe devant",
 "opt_photo_easy": "on prend simplement la planète en photo",
 "step_why_exo_found": "L'étoile faiblit un peu quand la planète passe devant. La planète elle-même est bien trop faible pour être vue à côté de son étoile.",
 "hint_exoplanets": "Une planète est minuscule et sombre à côté d'une étoile.",
 "close_exoplanets_1": "Peut-être que quelqu'un trouvera des traces de vie sur l'une d'elles de ton vivant.",
 "topic_star_signs": "les signes du zodiaque",
 "talk_star_signs_1": "Au fil de l'année, le Soleil semble se déplacer lentement parmi les étoiles. Les constellations devant lesquelles il passe forment le zodiaque.",
 "talk_star_signs_2": "Les douze signes ont reçu leur nom d'après elles il y a plus de 2000 ans. Mais l'axe de la Terre oscille lentement, alors aujourd'hui le Soleil est presque une constellation plus loin – et il traverse aussi une treizième, Ophiuchus.",
 "talk_star_signs_3": "L'astrologie dit que les signes révèlent comment on est et ce qui va arriver. C'est une vieille tradition, et beaucoup aiment leur horoscope – mais ce n'est pas de la science. Quand on l'a testée, les étoiles n'ont rien dit sur les gens.",
 "q_sign_matches": "Ton signe du calendrier correspond-il toujours à la constellation où était le Soleil à ta naissance : {first} ou {second} ?",
 "step_why_sign_matches": "Non – le plus souvent, c'est la constellation d'à côté, parce que le ciel s'est décalé depuis que les signes ont reçu leur nom. Demande-moi « où est le Soleil parmi les étoiles ? » et je te dirai celle d'aujourd'hui.",
 "q_astrology_science": "L'astrologie est-elle une science : {first} ou {second} ?",
 "step_why_astrology_science": "Non. C'est une tradition et une croyance, et tu as le droit de l'aimer. Mais lors de tests, les signes n'ont rien pu dire de vrai sur les gens.",
 "hint_star_signs": "Pense à l'axe de la Terre qui oscille lentement.",
 "close_star_signs_1": "L'astronomie, c'est savoir où sont vraiment les étoiles. Et c'est déjà passionnant.",
 "topic_sky_coordinates": "se repérer dans le ciel",
 "talk_sky_coordinates_1": "Chaque étoile a une adresse dans le ciel : l'ascension droite et la déclinaison – une sorte de longitude et de latitude sur le ciel lui-même.",
 "talk_sky_coordinates_2": "Là où tu la vois depuis ton jardin, c'est plutôt la hauteur et la direction : combien de degrés au-dessus de l'horizon, et de quel côté. Ça change pendant la nuit, pendant que la Terre tourne.",
 "talk_sky_coordinates_3": "Ta main est une règle : un poing à bout de bras couvre environ dix degrés, un doigt environ un. De l'horizon jusqu'au-dessus de ta tête, il y a quatre-vingt-dix degrés.",
 "talk_sky_coordinates_4": "Avec des jumelles, on part d'une étoile brillante qu'on connaît et on saute d'étoile en étoile jusqu'à ce qu'on cherche. C'est comme ça que la plupart des gens se repèrent.",
 "q_sky_address": "Qu'utilisent les astronomes comme adresse d'une étoile dans le ciel : {first} ou {second} ?",
 "opt_ra_dec": "l'ascension droite et la déclinaison",
 "opt_street_address": "la direction depuis ta maison",
 "step_why_sky_address": "L'ascension droite et la déclinaison. Elles restent les mêmes pour une étoile où que tu sois, alors que la direction et la hauteur changent avec le lieu et l'heure.",
 "q_fist_degrees": "Quelle part du ciel couvre un poing à bout de bras : {first} ou {second} ?",
 "opt_ten_degrees": "environ dix degrés",
 "opt_one_degree": "environ un degré",
 "step_why_fist_degrees": "Environ dix degrés. Un doigt fait environ un degré – deux fois la largeur de la pleine lune.",
 "hint_sky_coordinates": "Tends le bras et regarde.",
 "close_sky_coordinates_1": "La prochaine fois que je dis que quelque chose est à mi-hauteur, c'est environ quatre ou cinq poings au-dessus de l'horizon.",
 "topic_how_computed": "comment je calcule le ciel",
 "talk_how_computed_1": "Je ne cherche rien sur Internet. Je calcule le ciel ici, sur l'appareil, avec une petite bibliothèque qui s'appelle Astronomy Engine.",
 "talk_how_computed_2": "Elle connaît les orbites des planètes sous forme de longues séries de nombres calculées par des astronomes – des modèles comme VSOP87 – et additionne où est chaque planète au moment où tu demandes.",
 "talk_how_computed_3": "Ensuite je calcule où tu la verrais depuis chez toi : la rotation de la Terre, son inclinaison, et même la façon dont l'air courbe la lumière près de l'horizon.",
 "talk_how_computed_4": "Les étoiles viennent du Yale Bright Star Catalogue, et nous avons dessiné nous-mêmes les constellations.",
 "q_where_from": "Comment je sais où sont les planètes : {first} ou {second} ?",
 "opt_calculates": "je le calcule à partir de leurs orbites",
 "opt_internet": "je demande à Internet",
 "step_why_where_from": "Je le calcule à partir de leurs orbites, ici même. C'est pour ça que ça marche sans Internet, et que rien sur l'endroit où tu es ne quitte l'appareil.",
 "q_how_exact": "C'est précis comment : {first} ou {second} ?",
 "opt_arcminute": "environ une minute d'arc – bien mieux que ce que l'œil peut voir",
 "opt_rough": "à peu près seulement – environ un point cardinal entier",
 "step_why_how_exact": "Environ une minute d'arc – un trentième de la largeur de la Lune. J'arrondis quand je te le dis, parce que « bas au sud-ouest » est plus facile à utiliser dehors.",
 "hint_how_computed": "Pense à ce qui se passe quand il n'y a pas d'Internet.",
 "close_how_computed_1": "Le même genre de calcul envoie des sondes vers Mars et prédit des éclipses des centaines d'années à l'avance.",
 "topic_light_pollution": "la pollution lumineuse et le ciel noir",
 "talk_light_pollution_1": "En ville, les lampadaires et les enseignes éclairées font briller le ciel, et la plupart des étoiles disparaissent dedans.",
 "talk_light_pollution_2": "Sous un ciel vraiment noir, tu peux voir quelques milliers d'étoiles et la Voie lactée. Dans une grande ville, peut-être quelques dizaines.",
 "talk_light_pollution_3": "Tes yeux ont aussi besoin de temps : il faut environ vingt minutes dans le noir pour qu'ils voient les étoiles faibles. Un coup d'œil sur un téléphone lumineux et tu recommences – la lumière rouge est plus douce pour eux.",
 "q_stars_city": "En ville, voit-on {first} ou {second} d'étoiles ?",
 "opt_fewer": "moins",
 "opt_more": "plus",
 "step_why_stars_city": "Moins. La lumière de la ville éclaire l'air, et les étoiles faibles s'y noient.",
 "q_dark_eyes": "Combien de temps faut-il aux yeux pour s'habituer au noir : {first} ou {second} ?",
 "opt_twenty_minutes": "environ vingt minutes",
 "step_why_dark_eyes": "Environ vingt minutes – et ils continuent de s'améliorer un peu encore plus longtemps.",
 "hint_light_pollution": "Pense à une nuit à la campagne et à une nuit en ville.",
 "close_light_pollution_1": "Un ciel noir mérite d'être protégé : pour les étoiles, et pour les animaux qui ont besoin de la nuit.",
 "topic_myth_fact": "mythe ou réalité",
 "talk_myth_fact_1": "On dit beaucoup de choses sur l'espace. Certaines sont vraies, d'autres sont des mythes.",
 "talk_myth_fact_2": "Je dis quelque chose, et tu me dis : mythe ou réalité ?",
 "opt_myth": "mythe",
 "opt_fact": "réalité",
 "hint_myth_fact": "Réfléchis : est-ce que ça peut vraiment être comme ça ?",
 "q_myth_dark_side": "La Lune a une face cachée qui ne reçoit jamais de lumière du Soleil. {first} ou {second} ?",
 "step_why_myth_dark_side": "Mythe. La Lune a une face qu'on ne voit jamais depuis la Terre, mais elle reçoit autant de lumière du Soleil que l'autre.",
 "q_myth_great_wall": "On peut voir la Grande Muraille de Chine depuis la Lune. {first} ou {second} ?",
 "step_why_myth_great_wall": "Mythe. La muraille est longue mais très étroite. Même depuis la station spatiale, les astronautes la distinguent à peine – et la Lune est mille fois plus loin.",
 "q_myth_seasons_distance": "C'est l'été parce que la Terre est plus près du Soleil. {first} ou {second} ?",
 "step_why_myth_seasons_distance": "Mythe. C'est parce que la Terre est penchée. La Terre est même au plus près du Soleil début janvier.",
 "q_myth_sun_star": "Le Soleil est une étoile. {first} ou {second} ?",
 "step_why_myth_sun_star": "Réalité. Le Soleil est une étoile tout à fait ordinaire – il paraît juste beaucoup plus grand parce qu'il est très proche.",
 "q_myth_same_face": "La Lune nous montre toujours la même face. {first} ou {second} ?",
 "step_why_myth_same_face": "Réalité. La Lune fait un tour sur elle-même à chaque tour autour de la Terre, alors c'est toujours la même face qui est tournée vers nous.",
 "q_myth_space_silent": "Il n'y a pas de son dans l'espace. {first} ou {second} ?",
 "step_why_myth_space_silent": "Réalité. Le son a besoin d'air ou d'autre chose pour voyager, et l'espace est presque vide. Les boums dans les films sont ajoutés pour le spectacle.",
 "q_myth_sign_personality": "Ton signe du zodiaque décide de ton caractère. {first} ou {second} ?",
 "step_why_myth_sign_personality": "Mythe. Beaucoup aiment les horoscopes, mais quand on l'a testé, les signes n'ont rien dit sur le caractère des gens.",
 "q_myth_black_hole_vacuum": "Les trous noirs aspirent tout autour d'eux comme un aspirateur. {first} ou {second} ?",
 "step_why_myth_black_hole_vacuum": "Mythe. Loin d'un trou noir, il attire comme une étoile du même poids. Les choses peuvent tourner autour sans problème – il faut s'approcher très près pour tomber dedans.",
 "q_myth_twinkle_air": "Les étoiles scintillent à cause de l'air. {first} ou {second} ?",
 "step_why_myth_twinkle_air": "Réalité. L'air au-dessus de nous bouge tout le temps et dévie un peu la lumière des étoiles. Vues de l'espace, les étoiles ne scintillent pas.",
 "q_myth_venus_hotter": "Vénus est plus chaude que Mercure, même si Mercure est plus près du Soleil. {first} ou {second} ?",
 "step_why_myth_venus_hotter": "Réalité. L'air épais de dioxyde de carbone de Vénus garde la chaleur – il y fait plus de 460 degrés, jour et nuit.",
 "q_myth_north_star_brightest": "L'étoile Polaire est l'étoile la plus brillante du ciel. {first} ou {second} ?",
 "step_why_myth_north_star_brightest": "Mythe. L'étoile Polaire a un éclat plutôt ordinaire. Elle est célèbre parce qu'elle reste immobile au nord, pas parce qu'elle brille le plus – c'est Sirius.",
 "q_myth_old_light": "Quand tu regardes une étoile, tu la vois telle qu'elle était il y a longtemps. {first} ou {second} ?",
 "step_why_myth_old_light": "Réalité. La lumière a voyagé pendant des années, parfois des milliers d'années. Tu regardes dans le passé.",
 "close_myth_fact_1": "Bien réfléchi ! Ça vaut toujours la peine de demander : comment le sait-on ?"
})
F.update({
 "q_sun_sign.voc": [
  "signe du zodiaque",
  "signe astrologique",
  "zodiaque",
  "où est le soleil parmi les étoiles",
  "dans quelle constellation est le soleil",
  "horoscope"
 ],
 "topic_star_lives.voc": [
  "la vie des étoiles",
  "vie des étoiles",
  "comment naissent les étoiles",
  "supernova",
  "naines blanches"
 ],
 "topic_galaxies.voc": [
  "les galaxies et les années lumière",
  "les galaxies",
  "galaxies",
  "la voie lactée",
  "années lumière",
  "andromède"
 ],
 "topic_black_holes.voc": [
  "les trous noirs",
  "trous noirs",
  "trou noir"
 ],
 "topic_big_bang.voc": [
  "le big bang",
  "big bang",
  "l'univers"
 ],
 "topic_exoplanets.voc": [
  "les planètes autour d'autres étoiles",
  "exoplanètes",
  "exoplanète",
  "la vie dans l'espace"
 ],
 "topic_star_signs.voc": [
  "les signes du zodiaque",
  "signes du zodiaque",
  "zodiaque",
  "astrologie",
  "horoscopes"
 ],
 "topic_sky_coordinates.voc": [
  "se repérer dans le ciel",
  "coordonnées",
  "jumelles",
  "télescope"
 ],
 "topic_how_computed.voc": [
  "comment tu calcules le ciel",
  "comment tu calcules",
  "astronomy engine"
 ],
 "topic_light_pollution.voc": [
  "la pollution lumineuse",
  "pollution lumineuse",
  "ciel noir"
 ],
 "topic_myth_fact.voc": [
  "mythe ou réalité",
  "les mythes",
  "mythes",
  "mythe"
 ],
 "opt_in_clouds.voc": [
  "dans des nuages",
  "nuages",
  "gaz et poussière"
 ],
 "opt_from_planets.voc": [
  "à partir de planètes",
  "planètes"
 ],
 "opt_white_dwarf.voc": [
  "une naine blanche",
  "naine blanche"
 ],
 "opt_black_hole.voc": [
  "un trou noir",
  "trou noir"
 ],
 "opt_a_distance.voc": [
  "une distance",
  "distance"
 ],
 "opt_a_time.voc": [
  "une durée",
  "durée",
  "un temps"
 ],
 "opt_hundreds_of_billions.voc": [
  "des centaines de milliards",
  "milliards"
 ],
 "opt_a_few_thousand.voc": [
  "quelques milliers",
  "milliers"
 ],
 "opt_shadow.voc": [
  "son ombre",
  "l'ombre",
  "ombre",
  "gaz lumineux"
 ],
 "opt_inside.voc": [
  "l'intérieur",
  "à l'intérieur"
 ],
 "opt_about_14_billion.voc": [
  "14 milliards",
  "quatorze milliards",
  "milliards d'années"
 ],
 "opt_about_6000.voc": [
  "6000",
  "six mille",
  "6000 ans"
 ],
 "opt_getting_bigger.voc": [
  "il grandit",
  "plus grand",
  "s'étend"
 ],
 "opt_staying_same.voc": [
  "la même taille",
  "même taille"
 ],
 "opt_planet_other_star.voc": [
  "une planète autour d'une autre étoile",
  "une planète",
  "planète"
 ],
 "opt_new_star.voc": [
  "une nouvelle étoile",
  "nouvelle étoile"
 ],
 "opt_star_dims.voc": [
  "faiblit",
  "l'étoile faiblit",
  "moins brillante"
 ],
 "opt_photo_easy.voc": [
  "une photo",
  "photo"
 ],
 "opt_ra_dec.voc": [
  "ascension droite",
  "déclinaison",
  "l'ascension droite et la déclinaison"
 ],
 "opt_street_address.voc": [
  "la direction depuis ta maison",
  "direction",
  "maison"
 ],
 "opt_ten_degrees.voc": [
  "dix degrés",
  "10 degrés",
  "dix"
 ],
 "opt_one_degree.voc": [
  "un degré",
  "1 degré"
 ],
 "opt_calculates.voc": [
  "tu le calcules",
  "calcules",
  "calcul",
  "orbites"
 ],
 "opt_internet.voc": [
  "internet",
  "tu demandes à internet"
 ],
 "opt_arcminute.voc": [
  "une minute d'arc",
  "minute d'arc",
  "très précis",
  "bien mieux"
 ],
 "opt_rough.voc": [
  "à peu près",
  "à peu près seulement"
 ],
 "opt_fewer.voc": [
  "moins"
 ],
 "opt_more.voc": [
  "plus"
 ],
 "opt_twenty_minutes.voc": [
  "vingt minutes",
  "20 minutes",
  "minutes"
 ],
 "opt_myth.voc": [
  "mythe",
  "un mythe",
  "faux",
  "pas vrai"
 ],
 "opt_fact.voc": [
  "réalité",
  "vrai",
  "c'est vrai",
  "un fait"
 ],
 "sign.intent": [
  "quel est mon signe du zodiaque",
  "quel signe est-ce en ce moment",
  "où est le soleil parmi les étoiles",
  "dans quelle constellation est le soleil",
  "parle-moi des signes du zodiaque",
  "quel est le signe du moment"
 ],
 "find.intent": [
  "que puis-je trouver dans le ciel ce soir",
  "sortons trouver quelque chose dans le ciel",
  "aide-moi à trouver quelque chose dans le ciel",
  "que dois-je chercher ce soir",
  "allons observer les étoiles"
 ]
})

# every way of asking for the star sign is also heard as the question
F["q_sun_sign.voc"] = list(dict.fromkeys(F["q_sun_sign.voc"] + F["sign.intent"]))
# horoscopes are the horoscope skill's – the star sign question never takes them
F["q_sun_sign.voc"] = [x for x in F["q_sun_sign.voc"] if "horo" not in x]


# NASA pictures and the calm starry screen – machine translated from English, not reviewed
TJ.update({
 "picture_blue_marble": "Voici la Terre, telle que les astronautes d'Apollo 17 l'ont vue en route vers la Lune.",
 "picture_earthrise": "Voici la Terre qui se lève au-dessus de la Lune, vue depuis Apollo 8 – les premiers humains à faire le tour de la Lune.",
 "picture_pale_blue_dot": "Ce tout petit point dans la bande de lumière, c'est la Terre, vue par Voyager 1 à six milliards de kilomètres.",
 "picture_earth_mars": "Voici la Terre et Mars côte à côte, à la même échelle. Mars est à peu près deux fois moins large.",
 "picture_by": "Image : {credit}",
 "calm_start": "Voici le ciel au-dessus de toi en ce moment. Il tourne lentement, comme le vrai. Dis stop quand tu veux qu'il disparaisse.",
 "calm_no_screen": "Le ciel étoilé a besoin d'un écran, et cet appareil n'en a pas."
})
F.update({"calm.intent": ["montre-moi le ciel étoilé", "montre le ciel de nuit", "ciel étoilé", "mets les étoiles à l'écran"]})


# Milestone 5: the space station – machine translated from English, not reviewed
TJ.update({
 "title_iss": "La station spatiale",
 "iss_off": "Je peux trouver la Station spatiale internationale, mais pour ça je dois récupérer son orbite sur Internet une fois par jour, et c'est désactivé. Un adulte peut l'activer dans le panneau de contrôle, chez le professeur de l'espace.",
 "iss_no_orbit": "Je n'ai pas pu récupérer l'orbite de la station spatiale pour l'instant – il n'y a peut-être pas d'Internet. Réessaie plus tard.",
 "iss_none": "Tu ne peux pas voir la station spatiale d'ici dans les {days} prochains jours : elle passe en plein jour ou dans l'ombre de la Terre. Redemande-moi dans quelques jours.",
 "iss_pass": "Tu peux voir la Station spatiale internationale à {time} {day}.",
 "iss_path": "Elle apparaît {from_dir}, passe {height} dans le ciel et disparaît {to_dir}. Ça dure environ {length}.",
 "iss_look": "On dirait une étoile brillante qui avance tranquillement dans le ciel – elle ne clignote pas. Des astronautes vivent à bord.",
 "iss_more": "Elle passe encore {n} fois dans les {days} prochains jours."
})
F.update({"q_iss.voc": ["station spatiale", "la station spatiale", "l'iss", "iss", "quand puis-je voir la station spatiale", "quand passe la station spatiale", "est-ce que je peux voir la station spatiale ce soir", "où est la station spatiale"], "iss.intent": ["quand puis-je voir la station spatiale", "quand passe la station spatiale", "est-ce que je peux voir la station spatiale ce soir", "où est la station spatiale"]})
PANEL.update({"space.iss": "La Station spatiale internationale", "space.iss.hint": "Trouver les passages de la station spatiale. Récupère l'orbite de la station sur CelesTrak (celestrak.org) une fois par jour – rien sur cet appareil ni sur le lieu n'est envoyé – et la requête apparaît dans le journal réseau. Désactivé au départ."})
TJ["iss_one_more"] = "Elle passe encore une fois dans les {days} prochains jours."


# Milestone 6: what's happening in the sky – machine translated from English, not reviewed
TJ.update({
 "title_events": "Ce qui se passe dans le ciel",
 "events_intro": "Voici ce qui se passe dans le ciel dans les {days} prochains jours.",
 "events_none": "Il ne se passe rien de spécial dans le ciel dans les {days} prochains jours – mais les planètes et la Lune valent toujours le coup d'œil.",
 "ev_opposition": "{Day}, {Planet} est à l'opposé du Soleil : visible toute la nuit et au plus brillant de l'année.",
 "ev_elong_evening": "{Day}, {Planet} est au plus loin du Soleil : facile à voir bas à l'ouest après le coucher du soleil.",
 "ev_elong_morning": "{Day}, {Planet} est au plus loin du Soleil : facile à voir bas à l'est avant le lever du soleil.",
 "ev_pair": "{Day}, {Planet} et {other} sont tout près l'une de l'autre dans le ciel – seulement {deg} degrés d'écart.",
 "ev_moon_near": "{Day}, la Lune est juste à côté de {Planet}.",
 "ev_supermoon": "{Day}, la pleine lune est une super lune – plus proche que d'habitude, à environ {km} kilomètres, un peu plus grande et plus brillante.",
 "ev_equinox": "{Day}, c'est l'équinoxe : le jour et la nuit ont la même durée partout sur Terre.",
 "ev_solstice_long": "{Day}, c'est le solstice et le jour le plus long de l'année ici.",
 "ev_solstice_short": "{Day}, c'est le solstice et le jour le plus court de l'année ici – ensuite les jours rallongent.",
 "ev_eclipse_moon": "{Day}, il y a une éclipse de Lune visible d'ici – demande-moi les éclipses pour en savoir plus.",
 "ev_eclipse_sun": "{Day}, il y a une éclipse de Soleil visible d'ici – ne regarde jamais le Soleil directement. Demande-moi les éclipses pour en savoir plus.",
 "ev_shower": "{Day}, les étoiles filantes des {shower} sont à leur maximum."
})
F.update({"q_events.voc": ["que se passe-t-il dans le ciel ce mois-ci", "que se passe-t-il bientôt dans le ciel", "quelque chose d'intéressant dans le ciel", "événements dans le ciel"], "events.intent": ["que se passe-t-il dans le ciel ce mois-ci", "que se passe-t-il bientôt dans le ciel", "quelque chose d'intéressant dans le ciel", "événements dans le ciel"]})


# Milestone 6: launches, people in space, live and the probes – machine translated from English, not reviewed
TJ.update({
 "title_launches": "Lancements et atterrissages",
 "title_people": "Qui est dans l'espace",
 "title_live": "En direct de l'espace",
 "title_probes": "Les sondes là-haut",
 "news_off": "Je peux te parler des lancements, des atterrissages et de qui est dans l'espace, mais je dois aller le chercher sur Internet, et c'est désactivé. Un adulte peut l'activer dans le panneau de contrôle, sous le Professeur de l'espace.",
 "news_no_net": "Je n'ai pas pu récupérer les nouvelles de l'espace – il n'y a peut-être pas d'Internet. Réessaie plus tard.",
 "news_source": "D'après Launch Library 2 de The Space Devs.",
 "launch_exact": "{Day} à {time}, une fusée {rocket} décolle de {where} avec {mission}.",
 "launch_day": "{Day}, une fusée {rocket} doit décoller de {where} avec {mission} – l'heure n'est pas encore fixée.",
 "launch_crewed": "Il y a des gens à bord !",
 "happening": "{Day} : {name}.",
 "people_count": "Il y a {n} personnes dans l'espace en ce moment.",
 "people_iss": "Dans la Station spatiale internationale : {names}.",
 "people_tiangong": "Dans la station spatiale chinoise Tiangong : {names}.",
 "live_now": "En direct maintenant : {name}.",
 "live_next": "La prochaine retransmission en direct est {Day} à {time} : {name}.",
 "live_none": "Je ne connais rien qui soit retransmis en direct de l'espace dans les prochains jours.",
 "live_where": "Tu peux regarder les retransmissions sur Internet, par exemple sur NASA+ ou les chaînes YouTube des agences spatiales.",
 "probes_off": "Je peux te dire à quelle distance sont Voyager et les autres sondes, mais je dois le demander à la NASA une fois par jour, et c'est désactivé. Un adulte peut l'activer dans le panneau de contrôle. Mars, je peux le calculer moi-même :",
 "probes_no_net": "Je n'ai pas pu savoir où sont les sondes – il n'y a peut-être pas d'Internet. Réessaie plus tard.",
 "probes_source": "Les distances sont calculées par Horizons de la NASA/JPL.",
 "probes_more": "Il y en a d'autres – demande-moi Juice, Psyche, la sonde solaire Parker ou le télescope James Webb.",
 "probe_where": "{probe} est à {dist} de la Terre – ses signaux radio mettent {light} pour nous parvenir.",
 "probe_mars": "Mars est à {dist} de la Terre en ce moment. Les robots Perseverance et Curiosity y roulent, et leurs signaux radio mettent {light} pour nous parvenir.",
 "probe_voyager_1_what": "Voyager 1 a été lancée en 1977. C'est l'objet le plus lointain jamais fabriqué par l'homme, et elle a quitté la bulle du Soleil.",
 "probe_voyager_2_what": "Voyager 2 a aussi été lancée en 1977. C'est la seule sonde à avoir visité Uranus et Neptune.",
 "probe_new_horizons_what": "New Horizons est passée près de Pluton en 2015 et en a pris les premières photos de près.",
 "probe_europa_clipper_what": "Europa Clipper a été lancée en 2024. Elle va vers Europe, une lune de Jupiter qui cache un océan sous sa glace.",
 "probe_juice_what": "Juice est la sonde européenne vers les lunes glacées de Jupiter. Elle a été lancée en 2023.",
 "probe_psyche_what": "Psyche va vers un astéroïde qui est peut-être en métal. Elle a été lancée en 2023.",
 "probe_parker_what": "La sonde solaire Parker passe plus près du Soleil que tout ce qui l'a précédée – et plus vite que tout ce que l'homme a fabriqué.",
 "probe_jwst_what": "Le télescope spatial James Webb observe les premières galaxies et des planètes autour d'autres étoiles. Il a été lancé en 2021.",
 "probe_name_voyager_1": "Voyager 1",
 "probe_name_voyager_2": "Voyager 2",
 "probe_name_new_horizons": "New Horizons",
 "probe_name_europa_clipper": "Europa Clipper",
 "probe_name_juice": "Juice",
 "probe_name_psyche": "Psyche",
 "probe_name_parker": "La sonde solaire Parker",
 "probe_name_jwst": "Le télescope James Webb",
 "dist_billion": "{n} milliards de kilomètres",
 "dist_million": "{n} millions de kilomètres",
 "decimal_sep": ",",
 "dur_seconds": "{n} secondes"
})
F.update({"q_launches.voc": ["lancement de fusée", "lancements", "prochain lancement", "atterrissages", "sortie dans l'espace", "nouvelles de l'espace"], "q_people.voc": ["qui est dans l'espace", "qui est dans la station spatiale", "combien de personnes sont dans l'espace"], "q_live.voc": ["nasa tv", "nasa en direct", "en direct de l'espace"], "q_probes.voc": ["sondes spatiales", "sondes", "voyager", "new horizons", "europa clipper", "sonde solaire parker", "james webb", "à quelle distance est mars", "perseverance", "curiosity", "rover martien"], "probe_voyager_1.voc": ["voyager 1", "voyager un"], "probe_voyager_2.voc": ["voyager 2", "voyager deux"], "probe_new_horizons.voc": ["new horizons"], "probe_europa_clipper.voc": ["europa clipper"], "probe_juice.voc": ["juice"], "probe_psyche.voc": ["psyche"], "probe_parker.voc": ["parker"], "probe_jwst.voc": ["james webb", "télescope webb", "jwst"], "probe_mars.voc": ["perseverance", "curiosity", "rover martien", "à quelle distance est mars", "mars est à quelle distance"], "launches.intent": ["quand est le prochain lancement de fusée", "que se passe-t-il dans l'espace", "parle-moi des lancements de fusées", "y a-t-il des sorties dans l'espace"], "people.intent": ["qui est dans l'espace en ce moment", "qui est dans la station spatiale", "combien de personnes sont dans l'espace"], "live.intent": ["qu'est-ce qu'il y a sur nasa tv", "y a-t-il quelque chose en direct de l'espace", "que diffuse la nasa"], "probes.intent": ["où est voyager 1", "où sont les sondes spatiales", "à quelle distance est voyager", "à quelle distance est mars"]})
PANEL.update({"space.news": "Lancements, atterrissages et qui est dans l'espace", "space.news.hint": "Récupère les lancements de fusées, atterrissages, sorties dans l'espace, retransmissions en direct et qui est dans l'espace auprès de Launch Library 2 (thespacedevs.com) et les garde quelques heures – rien sur cet appareil ou le lieu n'est envoyé, et les requêtes apparaissent dans le journal réseau. Désactivé au départ.", "space.probes": "Les sondes là-haut", "space.probes.hint": "Récupère une fois par jour la distance de Voyager et des autres sondes auprès d'Horizons de la NASA/JPL (ssd.jpl.nasa.gov) – rien sur cet appareil ou le lieu n'est envoyé, et les requêtes apparaissent dans le journal réseau. Désactivé au départ."})

# every sentence of the intent files is also heard as the question itself
for _v, _i in (("q_launches.voc", "launches.intent"), ("q_people.voc", "people.intent"),
               ("q_live.voc", "live.intent"), ("q_probes.voc", "probes.intent")):
    F[_v] = F[_v] + [x for x in F[_i] if x not in F[_v]]
