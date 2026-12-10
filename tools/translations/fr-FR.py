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
