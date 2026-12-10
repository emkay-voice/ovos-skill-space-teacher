"""Catalan – machine translated from English, not reviewed (review.json).
The months carry their own "de"/"d'" ("el 2 d'agost", "el 14 de desembre")."""
SKILL = {"name": "Professor de l'espai",
         "description": "El cel on ets, amb la veu: què pots veure aquesta nit, la sortida i la posta del sol, la fase de la Lluna i la propera lluna plena, els planetes, els estels fugaços i els eclipsis – calculat al dispositiu per al teu lloc i la teva hora, sense internet. Els textos encara no els ha revisat cap astrònom ni cap professor de ciències.",
         "examples": ["Què puc veure al cel aquesta nit?", "A quina hora es pon el sol?", "Quan és la propera lluna plena?",
                      "Puc veure Júpiter aquesta nit?", "Quan hi ha estels fugaços?", "Quan és el proper eclipsi de sol?"]}
PANEL = {"space.title": "Professor de l'espai",
         "space.intro": "El cel on ets. Pregunta «què puc veure al cel aquesta nit?», «a quina hora es pon el sol?», «quan hi ha lluna plena?», «puc veure Júpiter aquesta nit?», «quan hi ha estels fugaços?» o «quan és el proper eclipsi?». Tot es calcula en aquest dispositiu per al seu lloc i l'hora d'ara – no es baixa res d'internet. Més endavant hi haurà lliçons sobre els planetes, les estrelles i l'univers, i un mapa del cel.",
         "space.not_reviewed": "Els textos encara no els ha llegit cap astrònom ni cap professor de ciències, i 12 dels 14 idiomes són traducció automàtica. És una versió alfa: llegeix la guia i digues-nos si alguna cosa no està bé. La botiga d'Emkay la marca com a no revisada.",
         "space.place": "El lloc és la ubicació d'aquest dispositiu (Ubicació a la configuració). Sense ubicació – o amb la predeterminada d'OpenVoiceOS, Lawrence a Kansas, que ningú no ha triat – el professor diu que no sap on ets, en lloc de respondre per al cel equivocat. No es guarda res sobre on vius o on mires."}
TJ = {
 "subject": "Professor de l'espai",
 "lessons_later": "Les meves lliçons sobre l'espai encara no estan llestes. Però ja em pots preguntar què hi ha al cel aquesta nit, quan es pon el sol, quan hi ha lluna plena o quan hi ha estels fugaços.",
 "title_no_place": "On ets?",
 "no_place": "No sé on ets, així que no puc calcular el teu cel – el cel es veu diferent des de cada lloc de la Terra. Posa la teva ciutat al tauler de control, a Ubicació, i t'ho podré dir.",
 "clock_said": "{hour}:{mm}{ampm}", "clock_said_hour": "{hour}:00{ampm}", "clock_said_low": "{hour}:0{m}{ampm}",
 "clock_written": "{hour}:{mm}{ampm}", "clock_am": "", "clock_pm": "",
 "date_today": "avui", "date_tomorrow": "demà",
 "date": "el {weekday} {day} {month}", "date_said": "el {weekday} {day} {month}",
 "date_year": "el {weekday} {day} {month} de {year}", "date_year_said": "el {weekday} {day} {month} de {year}",
 "day_ordinals": "",
 "weekday_0": "dilluns", "weekday_1": "dimarts", "weekday_2": "dimecres", "weekday_3": "dijous",
 "weekday_4": "divendres", "weekday_5": "dissabte", "weekday_6": "diumenge",
 "month_1": "de gener", "month_2": "de febrer", "month_3": "de març", "month_4": "d'abril", "month_5": "de maig",
 "month_6": "de juny", "month_7": "de juliol", "month_8": "d'agost", "month_9": "de setembre", "month_10": "d'octubre",
 "month_11": "de novembre", "month_12": "de desembre",
 "dur_hour": "{n} hora", "dur_hours": "{n} hores", "dur_minute": "{n} minut", "dur_minutes": "{n} minuts",
 "dir_n": "al nord", "dir_ne": "al nord-est", "dir_e": "a l'est", "dir_se": "al sud-est", "dir_s": "al sud",
 "dir_sw": "al sud-oest", "dir_w": "a l'oest", "dir_nw": "al nord-oest",
 "height_low": "baix", "height_mid": "a mitja altura", "height_high": "alt",
 "at_dusk": "quan es fa fosc", "at_now": "ara mateix",
 "name_mercury": "Mercuri", "name_venus": "Venus", "name_mars": "Mart", "name_jupiter": "Júpiter",
 "name_saturn": "Saturn", "name_uranus": "Urà", "name_neptune": "Neptú", "name_earth": "la Terra",
 "title_sun": "El Sol",
 "sun_set": "El sol es pon a les {time} {day}.",
 "sun_set_past": "El sol s'ha post a les {time} avui.",
 "sun_set_next": "Demà es pon a les {time}.",
 "sun_rise": "El sol surt a les {time} {day}.",
 "sun_length_short": "Així el dia dura {length}.",
 "sun_length": "El dia dura {length} {day}.",
 "sun_times": "El sol surt a les {rise} i es pon a les {set}.",
 "sun_up_all": "El sol no es pon en tot el dia {day} – aquí és el sol de mitjanit.",
 "sun_down_all": "El sol no surt en tot el dia {day} – aquí és la nit polar.",
 "solstice_winter": "I aviat els dies tornen a allargar-se: el dia més curt de l'any és {date}.",
 "solstice_summer": "I aviat els dies tornen a escurçar-se: el dia més llarg de l'any és {date}.",
 "title_moon": "La Lluna",
 "moon_label": "{lit} % il·luminada",
 "moon_is_new": "És lluna nova: la Lluna és entre nosaltres i el Sol, així que la cara que ens mira és fosca.",
 "moon_is_waxing_crescent": "La Lluna és una falç fina que va creixent – el {lit} per cent està il·luminat.",
 "moon_is_first_quarter": "La Lluna és al quart creixent: la meitat està il·luminada, i va creixent.",
 "moon_is_waxing_gibbous": "La Lluna creix i és gairebé plena – el {lit} per cent està il·luminat.",
 "moon_is_full": "És lluna plena – tota la cara de la Lluna està il·luminada.",
 "moon_is_waning_gibbous": "La Lluna acaba de ser plena i es va fent petita – el {lit} per cent està il·luminat.",
 "moon_is_last_quarter": "La Lluna és al quart minvant: la meitat està il·luminada, i va minvant.",
 "moon_is_waning_crescent": "La Lluna és una falç fina que es va fent petita – el {lit} per cent està il·luminat.",
 "moon_up_until": "És al cel {at_start}, {dir}, fins que es pon a les {set}.",
 "moon_up_all": "És al cel {at_start}, {dir}, i s'hi queda tota la nit.",
 "moon_rises": "Surt {dir} a les {rise}.",
 "moon_not_up": "No és al cel mentre és fosc aquesta nit.",
 "full_next": "La propera lluna plena és {day} a les {time}.",
 "full_next_night": "La propera lluna plena és de matinada, {day}, a les {time}.",
 "full_was": "Ara és lluna plena – la Lluna va ser més plena {day} a les {time}.",
 "full_after": "La següent és {day} a les {time}.",
 "full_after_night": "La següent és de matinada, {day}, a les {time}.",
 "new_next": "La propera lluna nova és {day} a les {time}. Llavors la Lluna no es veu gens.",
 "new_next_night": "La propera lluna nova és de matinada, {day}, a les {time}. Llavors la Lluna no es veu gens.",
 "title_planets": "Els planetes",
 "planets_intro": "Planetes que pots veure aquesta nit a ull nu:",
 "planets_intro_one": "Un planeta que pots veure aquesta nit a ull nu:",
 "planets_none": "Cap dels planetes brillants no és al cel mentre és fosc aquesta nit.",
 "planet_all": "{Planet} es veu tota la nit: {dir} {at_start}, i al més amunt {best_dir} cap a les {best}.",
 "planet_evening_all": "{Planet} és {height} {dir} {at_start} i s'hi queda tota la nit.",
 "planet_evening": "{Planet} és {height} {dir} {at_start}, fins cap a les {last}.",
 "planet_rises": "{Planet} surt {dir} cap a les {first} i és al més amunt {best_dir} cap a les {best}.",
 "planet_morning": "{Planet} només es veu tard a la nit: {dir} des de cap a les {first} fins que es fa de dia.",
 "planet_middle": "{Planet} es veu des de cap a les {first} fins a les {last}, al més amunt {best_dir}.",
 "note_venus": "És el punt més brillant del cel després de la Lluna.",
 "note_jupiter": "És molt brillant i no fa pampallugues com les estrelles.",
 "note_mars": "Es veu una mica vermellós.",
 "note_saturn": "Es veu groguenc – amb un telescopi se'n veuen els anells.",
 "note_mercury": "És baix al crepuscle i costa de trobar.",
 "planet_not_sun": "No pots veure {planet} aquesta nit – ara és massa a prop del Sol al cel i es perd en la seva llum.",
 "planet_not_day": "No pots veure {planet} aquesta nit – només és al cel de dia.",
 "planet_faint": "{Planet} és massa feble per veure'l a ull nu. Necessites uns prismàtics o un telescopi – i saber exactament on mirar.",
 "planet_earth": "Mira avall – hi estàs a sobre!",
 "clouds": "Si el cel és clar, és clar – els núvols no els puc veure.",
 "title_tonight": "El cel aquesta nit",
 "tonight_sun_sets": "El sol es pon a les {set}, i des de cap a les {dark} ja és prou fosc per veure els planetes.",
 "tonight_sun_was": "El sol s'ha post a les {set}, i des de cap a les {dark} ja és prou fosc per veure els planetes.",
 "tonight_dark_now": "Ara és fosc, i continuarà fosc fins cap a les {end}.",
 "tonight_not_dark": "Aquesta nit aquí no es fa fosc del tot – la nit d'estiu és massa clara per veure els planetes.",
 "tonight_meteors_peak": "I aquesta nit és la millor nit per a les {shower}: estels fugaços! En passen més tard al vespre i després de mitjanit.",
 "tonight_meteors_soon": "I estigues atent als estels fugaços: les {shower} són al màxim la nit que comença {night}.",
 "title_meteors": "Estels fugaços",
 "night_date": "eve",
 "shower_quadrantids": "Quadràntides", "shower_lyrids": "Lírides", "shower_eta_aquariids": "Eta Aquàrides",
 "shower_perseids": "Perseides", "shower_orionids": "Oriònides", "shower_leonids": "Leònides",
 "shower_geminids": "Gemínides", "shower_ursids": "Úrsides",
 "meteors_tonight": "Aquesta nit és la millor nit per a les {shower}!",
 "meteors_active": "Les {shower} estan en marxa, i són al màxim la nit que comença {night}.",
 "meteors_next": "La propera gran pluja d'estels fugaços són les {shower}, al màxim la nit que comença {night}.",
 "meteors_named": "Les {shower} són al màxim la nit que comença {night}.",
 "meteors_rate": "Sota un cel ben fosc, lluny dels llums de la ciutat, se'n poden veure com a molt unes {n} per hora. A prop d'una ciutat se'n veuen menys.",
 "meteors_evening": "Mira des del vespre – la majoria passen després de mitjanit.",
 "meteors_late": "La majoria passen tard a la nit, després de mitjanit.",
 "meteors_south": "Des d'aquí són baixes al cel, així que se'n veuen menys que més al sud.",
 "meteors_moon_bright": "Aquella nit la Lluna brilla molt, així que en veuràs menys.",
 "meteors_moon_dark": "Aquella nit la Lluna és petita o no hi és – bé per als estels fugaços.",
 "meteors_what": "Els estels fugaços són granets de pols de cometes que es cremen molt amunt a l'aire.",
 "title_eclipse": "Eclipsis",
 "eclipse_moon_partial": "El proper eclipsi de Lluna que es pot veure des d'aquí és {day}: cap a les {time} l'ombra de la Terra cobreix una part de la Lluna.",
 "eclipse_moon_total": "El proper eclipsi de Lluna que es pot veure des d'aquí és {day}: cap a les {time} l'ombra de la Terra cobreix tota la Lluna, i es torna d'un vermell coure fosc.",
 "eclipse_moon_safe": "Un eclipsi de Lluna es pot mirar a ull nu – és del tot segur.",
 "eclipse_moon_none": "No hi ha cap eclipsi de Lluna per veure des d'aquí en els propers {years} anys.",
 "eclipse_sun_partial": "El proper eclipsi de Sol que es pot veure des d'aquí és {day}: cap a les {time} la Lluna cobreix més o menys el {pct} per cent del Sol.",
 "eclipse_sun_annular": "El proper eclipsi de Sol que es pot veure des d'aquí és {day}: cap a les {time} la Lluna cobreix el Sol, menys un anell fi de llum.",
 "eclipse_sun_total": "El proper eclipsi de Sol que es pot veure des d'aquí és {day}: cap a les {time} la Lluna cobreix tot el Sol, i durant uns minuts el dia es fa nit.",
 "eclipse_sun_safe": "No miris mai directament el Sol – ni tan sols amb ulleres de sol. Fes servir ulleres d'eclipsi de veritat, o fes una càmera estenopeica amb una capsa.",
 "eclipse_sun_none": "No hi ha cap eclipsi de Sol per veure des d'aquí en els propers {years} anys.",
 "clock_hours": "24",
}
F = {
 "subject.voc": ["l'espai", "espai", "professor de l'espai", "astronomia", "el cel", "l'univers", "els planetes"],
 "q_tonight.voc": ["cel d'aquesta nit", "què puc veure al cel aquesta nit", "què hi ha al cel aquesta nit", "el cel aquesta nit", "el cel nocturn",
                   "què puc veure al cel", "què hi ha al cel ara"],
 "q_sunset.voc": ["posta de sol", "es pon el sol", "es fa fosc"],
 "q_sunrise.voc": ["sortida del sol", "surt el sol", "es fa de dia"],
 "q_daylength.voc": ["quant dura el dia", "durada del dia", "quantes hores de llum"],
 "q_moon_phase.voc": ["fase de la lluna", "fase lunar", "en quina fase és la lluna", "com és la lluna", "la lluna creix",
                      "la lluna minva"],
 "q_moon.voc": ["és la lluna", "on és la lluna", "quan surt la lluna", "puc veure la lluna", "la lluna aquesta nit"],
 "q_full_moon.voc": ["lluna plena"],
 "q_new_moon.voc": ["lluna nova"],
 "q_planets.voc": ["quins planetes puc veure", "planetes aquesta nit", "quins planetes hi ha al cel", "planetes al cel"],
 "q_see.voc": ["puc veure", "on és", "on puc veure", "quan puc veure"],
 "q_meteors.voc": ["estel fugaç", "estels fugaços", "pluja d'estels", "pluja de meteors", "meteors", "gemínides", "perseides",
                   "quadràntides", "lírides", "oriònides", "leònides", "úrsides"],
 "q_eclipse.voc": ["eclipsi", "eclipsis"],
 "q_eclipse_sun.voc": ["eclipsi de sol", "eclipsi solar", "eclipsis de sol"],
 "q_eclipse_moon.voc": ["eclipsi de lluna", "eclipsi lunar", "lluna de sang", "eclipsis de lluna"],
 "day_today.voc": ["avui", "aquest vespre"],
 "day_tomorrow.voc": ["demà"],
 "name_mercury.voc": ["mercuri"], "name_venus.voc": ["venus"], "name_mars.voc": ["mart"], "name_jupiter.voc": ["júpiter", "jupiter"],
 "name_saturn.voc": ["saturn"], "name_uranus.voc": ["urà"], "name_neptune.voc": ["neptú"], "name_earth.voc": ["la terra"],
 "shower_quadrantids.voc": ["quadràntides"], "shower_lyrids.voc": ["lírides"], "shower_eta_aquariids.voc": ["eta aquàrides"],
 "shower_perseids.voc": ["perseides"], "shower_orionids.voc": ["oriònides"], "shower_leonids.voc": ["leònides"],
 "shower_geminids.voc": ["gemínides"], "shower_ursids.voc": ["úrsides"],
 "tonight.intent": ["què puc veure al cel aquesta nit", "què hi ha al cel aquesta nit", "parla'm del cel d'aquesta nit",
                    "què puc veure al cel nocturn", "què hi ha al cel ara"],
 "sun.intent": ["a quina hora es pon el sol", "a quina hora surt el sol", "quan és la posta de sol", "quan surt el sol",
                "a quina hora es pon el sol demà", "quant dura el dia avui", "quan es fa fosc"],
 "moon.intent": ["en quina fase és la lluna", "quan hi ha lluna plena", "quan és la propera lluna plena", "quan hi ha lluna nova",
                 "on és la lluna", "quan surt la lluna", "aquesta nit hi ha lluna plena"],
 "planets.intent": ["quins planetes puc veure aquesta nit", "quins planetes hi ha al cel",
                    "puc veure (júpiter|venus|mart|saturn|mercuri) aquesta nit", "on és (júpiter|venus|mart|saturn|mercuri)"],
 "meteors.intent": ["quan hi ha estels fugaços", "quan és la propera pluja d'estels", "hi ha estels fugaços aquesta nit",
                    "quan són les (gemínides|perseides|quadràntides|lírides|oriònides|leònides)"],
 "eclipse.intent": ["quan és el proper eclipsi", "quan és el proper eclipsi de sol", "quan és el proper eclipsi de lluna",
                    "quan puc veure un eclipsi", "quan hi ha lluna de sang"],
}


# Milestone 2: the star map – machine translated from English, not reviewed
TJ.update({
 "title_map": "Mapa del cel",
 "map_n": "N",
 "map_e": "E",
 "map_s": "S",
 "map_w": "O",
 "name_star_polaris": "l'estrella Polar",
 "map_intro_now": "Aquest és el cel sobre {place} ara mateix, a les {time}. El centre del mapa és just a sobre teu, i la vora és l'horitzó.",
 "map_intro_later": "Aquest és el cel sobre {place} aquesta nit a les {time}, quan és fosc. El centre del mapa és just a sobre teu, i la vora és l'horitzó.",
 "map_hold": "Aguanta la pantalla per sobre del cap amb la part de dalt cap al nord – així el mapa coincideix amb el cel.",
 "map_planet": "{Planet} és el punt brillant, {height} {dir}.",
 "map_figure": "Busca {con}, {height} {dir}.",
 "qa_offer_map": "Ho vols veure al mapa del cel?",
 "planet_in": "Ara mateix {planet} és a la constel·lació de {con}.",
 "con_UMa": "l'Óssa Major",
 "con_UMi": "l'Óssa Menor",
 "con_Cas": "Cassiopea",
 "con_Cep": "Cefeu",
 "con_Ori": "Orió",
 "con_Cyg": "el Cigne",
 "con_Lyr": "la Lira",
 "con_Aql": "l'Àguila",
 "con_Leo": "Lleó",
 "con_Tau": "Taure",
 "con_Gem": "Bessons",
 "con_CMa": "el Ca Major",
 "con_CMi": "el Ca Menor",
 "con_Sco": "Escorpí",
 "con_Boo": "el Bover",
 "con_CrB": "la Corona Boreal",
 "con_Per": "Perseu",
 "con_And": "Andròmeda",
 "con_Peg": "Pegàs",
 "con_Aur": "el Cotxer",
 "con_Sgr": "Sagitari",
 "con_Vir": "Verge",
 "con_Lib": "Balança",
 "con_Cnc": "Cranc",
 "con_Ari": "Àries",
 "con_Psc": "Peixos",
 "con_Aqr": "Aquari",
 "con_Cap": "Capricorn",
 "con_Cru": "la Creu del Sud",
 "con_Cen": "el Centaure",
 "con_Oph": "Serpentari",
 "con_Cet": "la Balena"
})
F.update({
 "q_map.voc": [
  "mapa del cel",
  "quines constel·lacions puc veure",
  "constel·lacions aquesta nit",
  "ensenya'm les estrelles",
  "ensenya'm el cel"
 ],
 "map.intent": [
  "ensenya'm el mapa del cel",
  "ensenya'm les estrelles",
  "ensenya'm el cel",
  "quines constel·lacions puc veure aquesta nit",
  "obre el mapa del cel"
 ]
})


# Milestone 3: the lessons – machine translated from English, not reviewed
TJ.pop("lessons_later", None)
TJ.update({
 "progress_none": "Encara no hem vist res de l'espai, {name}.",
 "progress_talked": "{name} i jo hem vist {topics}.",
 "topic_unknown": "Aquest tema encara no el conec. Et puc ensenyar {topics}.",
 "questions_intro": "Ara, unes quantes preguntes curtes.",
 "chose_right": "Sí, correcte!",
 "chose_other": "No del tot – és així.",
 "topic_day_night": "el dia i la nit",
 "talk_day_night_1": "Cada matí sembla que el sol surt, i cada vespre sembla que es pon.",
 "talk_day_night_2": "Però el sol no gira al nostre voltant. És la Terra la que gira – com una baldufa gran i lenta.",
 "talk_day_night_3": "Quan el teu costat de la Terra mira cap al sol, és de dia. Quan se n'allunya, és de nit.",
 "q_who_moves": "El sol fa la volta a la Terra cada dia, o la Terra gira? És {first} o {second}?",
 "opt_earth_spins": "la Terra gira",
 "opt_sun_moves": "el sol fa la volta",
 "step_why_who_moves": "La Terra gira. No ho notem perquè girem amb ella – igual que en un tren que va suau no notes que es mou.",
 "q_one_turn": "Quant triga la Terra a fer una volta sobre si mateixa: {first} o {second}?",
 "opt_one_day": "un dia",
 "opt_one_year": "un any",
 "step_why_one_turn": "Una volta dura un dia – 24 hores. Un any és el que triga la Terra a fer tota la volta al sol.",
 "hint_day_night": "Pensa en el que passa d'un matí al següent.",
 "close_day_night_1": "Així que el sol està quiet, i som nosaltres els que girem – tota l'estona, fins i tot mentre dorms.",
 "topic_moon_phases": "les fases de la Lluna",
 "talk_moon_phases_1": "La Lluna no brilla sola. És una gran bola de roca grisa il·luminada pel sol.",
 "talk_moon_phases_2": "La Lluna gira al voltant de la Terra. Pel camí en veiem més o menys del costat il·luminat.",
 "talk_moon_phases_3": "Per això la Lluna creix d'una falç prima fins a lluna plena, i després torna a minvar.",
 "q_moon_light": "D'on ve la llum de la Lluna: {first} o {second}?",
 "opt_from_sun": "del sol",
 "opt_own_light": "la seva pròpia llum",
 "step_why_moon_light": "És llum del sol. La Lluna és com un gran mirall gris i polsós que ens envia una mica de llum del sol.",
 "q_full_to_full": "Quant temps passa d'una lluna plena a la següent: {first} o {second}?",
 "opt_about_month": "més o menys un mes",
 "opt_one_week": "una setmana",
 "step_why_full_to_full": "Més o menys un mes – 29 dies i mig. Els mesos venen precisament de la Lluna.",
 "hint_moon_phases": "Els mesos tenen a veure amb la Lluna.",
 "close_moon_phases_1": "Pregunta'm aquesta nit com és la Lluna i et diré en quina fase és.",
 "topic_planets_order": "els planetes",
 "talk_planets_order_1": "Vuit planetes giren al voltant del sol. Aquí els tens, començant pel més proper:",
 "talk_planets_order_2": "Mercuri, Venus, la Terra, Mart – i després els grans: Júpiter, Saturn, Urà i Neptú.",
 "talk_planets_order_3": "Els quatre primers són petits i de roca. Els quatre últims són gegants de gas i gel.",
 "q_closest_planet": "Quin planeta és més a prop del sol: {first} o {second}?",
 "step_why_closest_planet": "Mercuri és el més proper. Fa la volta al sol en només 88 dies. Neptú és el més llunyà i triga 165 anys.",
 "q_our_planet": "En quin planeta vivim: {first} o {second}?",
 "step_why_our_planet": "Vivim a la Terra, el tercer planeta des del sol – ni massa calent ni massa fred, amb aigua i aire.",
 "hint_planets_order": "Mercuri, Venus, la Terra, Mart …",
 "close_planets_order_1": "Els saps dir tu? Mercuri, Venus, la Terra, Mart, Júpiter, Saturn, Urà, Neptú.",
 "topic_stars_suns": "les estrelles",
 "talk_stars_suns_1": "Les estrelles són sols – com el nostre sol, però tan lluny que semblen puntets.",
 "talk_stars_suns_2": "Algunes són molt més grans que el sol, altres més petites. La seva llum ha viatjat molts anys per arribar als teus ulls.",
 "talk_stars_suns_3": "Al nord hi ha una estrella que es queda al mateix lloc tota la nit: l'estrella Polar. L'Óssa Major l'assenyala.",
 "q_what_star": "Què és una estrella: {first} o {second}?",
 "opt_far_sun": "un sol molt llunyà",
 "opt_small_lamp": "un llumet al cel",
 "step_why_what_star": "Una estrella és un sol molt llunyà. L'estrella més propera després del sol és tan lluny que la seva llum triga quatre anys a arribar.",
 "q_north_star": "L'estrella Polar es mou pel cel durant la nit: {first} o {second}?",
 "opt_stays": "es queda quieta",
 "opt_moves": "es mou",
 "step_why_north_star": "Es queda quieta. És just a sobre del pol nord de la Terra, així que tot el cel sembla girar al seu voltant.",
 "hint_stars_suns": "El nostre sol n'és una.",
 "close_stars_suns_1": "Una nit clara, busca el Carro – i segueix les dues estrelles del davant cap amunt fins a la Polar.",
 "topic_solar_system": "el sistema solar",
 "talk_solar_system_1": "El sistema solar és el sol i tot el que gira al seu voltant: vuit planetes, les seves llunes i moltíssimes coses més petites.",
 "talk_solar_system_2": "Els quatre planetes de dins són de roca. Júpiter, Saturn, Urà i Neptú són gegants de gas i gel, i tots quatre tenen anells.",
 "talk_solar_system_3": "Entre Mart i Júpiter hi ha moltes roques anomenades asteroides. I molt lluny hi ha cometes: boles de gel i pols.",
 "talk_solar_system_4": "Quan un cometa s'acosta al sol, el gel s'escalfa i li surt una cua llarga i brillant.",
 "q_jupiter_made": "De què està fet sobretot Júpiter: de {first} o de {second}?",
 "opt_gas": "gas",
 "opt_rock": "roca",
 "step_why_jupiter_made": "Sobretot de gas – hidrogen i heli, com el sol. No et pots posar dret a Júpiter: no hi ha res on trepitjar.",
 "q_comet_tail": "De què és la cua d'un cometa: de {first} o de {second}?",
 "opt_ice_dust": "gel i pols",
 "opt_fire": "foc",
 "step_why_comet_tail": "De gel i pols que el sol escalfa fins que en surten disparats. La cua sempre apunta en sentit contrari al sol.",
 "hint_solar_system": "Pensa en els planetes gegants i en el fred d'allà lluny.",
 "close_solar_system_1": "Prova «quin planeta?» – et dono una pista i tu endevines el planeta.",
 "topic_seasons": "les estacions",
 "talk_seasons_1": "La Terra està una mica inclinada – com una baldufa que s'ajup cap a un costat.",
 "talk_seasons_2": "A l'estiu, la nostra meitat de la Terra s'inclina cap al sol. El sol puja alt, els dies són llargs i fa calor.",
 "talk_seasons_3": "A l'hivern, la nostra meitat s'inclina cap a l'altre costat. El sol és baix, i els dies són curts i freds.",
 "q_why_summer": "Per què és estiu: {first} o {second}?",
 "opt_tilt": "la Terra s'inclina cap al sol",
 "opt_closer": "la Terra és més a prop del sol",
 "step_why_why_summer": "Perquè la Terra està inclinada. De fet, la Terra és una mica més a prop del sol al gener que al juliol.",
 "q_south_summer": "És estiu a Austràlia quan aquí és hivern: {first} o {second}?",
 "opt_true": "sí",
 "opt_false": "no",
 "step_why_south_summer": "Sí! Quan la nostra meitat s'allunya del sol, la meitat sud s'hi inclina. A Austràlia, Nadal és a l'estiu.",
 "hint_seasons": "Pensa en com s'inclina la Terra.",
 "close_seasons_1": "El dia més curt de l'any és cap al 21 de desembre, i el més llarg cap al 21 de juny.",
 "topic_eclipses": "els eclipsis",
 "talk_eclipses_1": "De vegades el sol, la Terra i la Lluna es posen just en línia. Aleshores hi ha un eclipsi.",
 "talk_eclipses_2": "En un eclipsi de Lluna, l'ombra de la Terra cau sobre la Lluna, que es pot tornar vermella fosca.",
 "talk_eclipses_3": "En un eclipsi de sol, la Lluna es posa davant del sol i el tapa – una mica o del tot.",
 "q_lunar_when": "Quan hi pot haver un eclipsi de Lluna: amb {first} o amb {second}?",
 "opt_full_moon": "lluna plena",
 "opt_new_moon": "lluna nova",
 "step_why_lunar_when": "Amb lluna plena – aleshores la Terra és entre el sol i la Lluna, i la seva ombra pot arribar a la Lluna. Un eclipsi de sol passa amb lluna nova.",
 "q_solar_look": "Com es pot mirar un eclipsi de sol: amb {first} o amb {second}?",
 "opt_eclipse_glasses": "ulleres d'eclipsi de veritat",
 "opt_sunglasses": "ulleres de sol",
 "step_why_solar_look": "Només amb ulleres d'eclipsi de veritat o amb una cambra estenopeica. Les ulleres de sol no protegeixen els ulls – no miris mai directament el sol.",
 "hint_eclipses": "On ha de ser la Terra perquè la seva ombra arribi a la Lluna?",
 "close_eclipses_1": "Pregunta'm «quan és el pròxim eclipsi?» i t'explicaré el pròxim que es veurà des d'aquí.",
 "topic_shooting_stars": "els estels fugaços",
 "talk_shooting_stars_1": "Un estel fugaç no és una estrella. És una mota de pols de l'espai, sovint no més gran que un gra de sorra.",
 "talk_shooting_stars_2": "Entra a l'aire tan ràpid que es posa incandescent i es crema, molt per sobre nostre.",
 "talk_shooting_stars_3": "Quan la Terra travessa el rastre de pols d'un cometa, en cauen molts alhora: una pluja d'estels.",
 "q_are_stars": "Un estel fugaç és una estrella: {first} o {second}?",
 "opt_dust": "no, una mota de pols",
 "opt_real_stars": "sí, una estrella de veritat",
 "step_why_are_stars": "És una mota de pols. Una estrella de veritat és un sol, molt més gran que la Terra – no pot caure.",
 "q_how_high": "A quina altura es crema un estel fugaç: {first} o {second}?",
 "opt_about_100_km": "a uns 100 quilòmetres",
 "opt_in_the_garden": "al jardí",
 "step_why_how_high": "A uns 100 quilòmetres – molt més amunt del que volen els avions. Gairebé mai no arriben a terra.",
 "hint_shooting_stars": "Pensa en com n'és de petit.",
 "close_shooting_stars_1": "Pregunta'm «quan hi ha estels fugaços?» i t'explicaré la pròxima gran pluja.",
 "topic_constellations": "les constel·lacions",
 "talk_constellations_1": "Fa molt de temps, la gent veia dibuixos a les estrelles: un ós, un caçador, un cigne. Les anomenem constel·lacions.",
 "talk_constellations_2": "Avui n'hi ha 88, i cobreixen tot el cel com les peces d'un trencaclosques.",
 "talk_constellations_3": "Les set estrelles brillants de l'Óssa Major les anomenem el Carro.",
 "talk_constellations_4": "Les estrelles d'una constel·lació només semblen a prop. La majoria són molt lluny les unes de les altres.",
 "q_close_together": "Les estrelles d'una constel·lació són a prop les unes de les altres: {first} o {second}?",
 "opt_far_apart": "no, molt lluny les unes de les altres",
 "opt_close": "sí, a prop",
 "step_why_close_together": "Són molt lluny les unes de les altres. Només semblen a prop perquè les veiem en la mateixa direcció.",
 "q_find_north": "Com es troba l'estrella Polar: amb {first} o amb {second}?",
 "opt_pointer_stars": "les dues estrelles del davant del Carro",
 "opt_brightest_star": "l'estrella més brillant del cel",
 "step_why_find_north": "Segueix cap amunt les dues estrelles del davant del Carro. La Polar no és l'estrella més brillant – però no es mou.",
 "hint_constellations": "El Carro t'hi pot ajudar.",
 "close_constellations_1": "Digues «ensenya'm el mapa del cel» i t'ensenyaré les constel·lacions que tens a sobre aquesta nit.",
 "topic_spaceflight": "els viatges espacials",
 "talk_spaceflight_1": "Per arribar a l'espai, un coet ha d'anar rapidíssim – uns 28 000 quilòmetres per hora.",
 "talk_spaceflight_2": "L'Estació Espacial Internacional fa voltes a la Terra a uns 400 quilòmetres d'altura, amb astronautes a dins.",
 "talk_spaceflight_3": "Encara ningú no ha estat a Mart. Però robots amb rodes, anomenats ròvers, s'hi passegen i ens envien fotos.",
 "q_mars_drivers": "Qui es passeja per Mart: {first} o {second}?",
 "opt_robots": "robots",
 "opt_astronauts": "astronautes",
 "step_why_mars_drivers": "Robots. Les persones han caminat per la Lluna, però mai per Mart – el viatge duraria més de mig any.",
 "q_iss_round": "Quant triga l'estació espacial a fer la volta a la Terra: {first} o {second}?",
 "opt_ninety_minutes": "més o menys una hora i mitja",
 "step_why_iss_round": "Més o menys una hora i mitja. Els astronautes veuen sortir i pondre's el sol 16 vegades al dia.",
 "hint_spaceflight": "L'estació espacial va molt, molt ràpid.",
 "close_spaceflight_1": "Potser algú de la teva classe viatjarà algun dia a Mart.",
 "topic_how_big": "que gran i que lluny",
 "talk_how_big_1": "L'espai és tan gran que costa d'imaginar. Provem-ho amb unes endevinalles.",
 "talk_how_big_2": "Jo pregunto i tu tries una de tres respostes.",
 "q_earths_in_sun": "Quantes Terres cabrien dins del sol: {first}, {second} o {third}?",
 "opt_a_thousand": "mil",
 "opt_a_million": "un milió",
 "opt_a_billion": "mil milions",
 "step_why_earths_in_sun": "Més o menys un milió – de fet 1,3 milions. El sol és {sun_wide} vegades més ample que la Terra.",
 "hint_earths_in_sun": "El sol és més de cent vegades més ample que la Terra.",
 "q_jupiter_earths": "Quantes Terres es podrien posar en fila d'un costat a l'altre de Júpiter: {first}, {second} o {third}?",
 "opt_two": "dues",
 "opt_eleven": "onze",
 "opt_a_hundred": "cent",
 "step_why_jupiter_earths": "Unes {jupiter_wide}. Júpiter és el planeta més gran – tots els altres planetes hi cabrien.",
 "hint_jupiter_earths": "Júpiter és gran, però molt més petit que el sol.",
 "q_walk_moon": "Si poguessis caminar fins a la Lluna sense parar, quant trigaries: {first}, {second} o {third}?",
 "opt_nine_days": "nou dies",
 "opt_nine_years": "nou anys",
 "opt_nine_hundred_years": "nou-cents anys",
 "step_why_walk_moon": "Uns {walk_years} anys, de dia i de nit. La Lluna és a 384 000 quilòmetres.",
 "hint_walk_moon": "És molt lluny – però no tant com el sol.",
 "q_light_sun": "Quant triga la llum del sol a arribar fins a nosaltres: {first}, {second} o {third}?",
 "opt_eight_seconds": "vuit segons",
 "opt_eight_minutes": "vuit minuts",
 "opt_eight_hours": "vuit hores",
 "step_why_light_sun": "{sun_minutes} minuts i {sun_seconds} segons. Quan veus el sol, el veus com era fa 8 minuts.",
 "hint_light_sun": "La llum és el més ràpid que existeix, i el sol és a 150 milions de quilòmetres.",
 "q_light_moon": "Quant triga la llum de la Lluna a arribar fins a nosaltres: {first}, {second} o {third}?",
 "opt_one_second": "més o menys un segon",
 "opt_one_minute": "un minut",
 "opt_one_hour": "una hora",
 "step_why_light_moon": "Una mica més d'un segon. En aquest segon, la llum podria fer set vegades la volta a la Terra.",
 "hint_light_moon": "La Lluna és molt més a prop que el sol.",
 "q_moon_distance": "A quina distància és la Lluna: {first}, {second} o {third}?",
 "opt_km_384": "384 quilòmetres",
 "opt_km_384_thousand": "384 mil quilòmetres",
 "opt_km_384_million": "384 milions de quilòmetres",
 "step_why_moon_distance": "Uns 384 mil quilòmetres. Hi cabrien trenta Terres en fila entre nosaltres i la Lluna.",
 "hint_moon_distance": "Els astronautes van trigar tres dies a arribar-hi volant.",
 "q_sun_distance": "A quina distància és el sol: {first}, {second} o {third}?",
 "opt_km_150_thousand": "150 mil quilòmetres",
 "opt_km_150_million": "150 milions de quilòmetres",
 "opt_km_150_billion": "150 mil milions de quilòmetres",
 "step_why_sun_distance": "Uns 150 milions de quilòmetres. Un avió trigaria uns 20 anys a arribar-hi.",
 "hint_sun_distance": "És unes 400 vegades més lluny que la Lluna.",
 "q_mars_age": "Un any a Mart dura gairebé dos dels nostres. Si tens {age} anys a la Terra, quants en tens a Mart: {first}, {second} o {third}?",
 "step_why_mars_age": "Uns {answer}. Mart triga 687 dies a fer la volta al sol, així que allà se'n fan menys.",
 "hint_mars_age": "Un any marcià és més llarg, així que en tens menys.",
 "close_how_big_1": "L'espai és enorme – i nosaltres només en som un trosset petit.",
 "topic_which_planet": "quin planeta",
 "talk_which_planet_1": "Estic pensant en un planeta. Et dono una pista i tu endevines quin és.",
 "q_planet_red": "Aquest planeta es veu vermell perquè el seu terra és ple de rovell. És {first}, {second} o {third}?",
 "step_why_planet_red": "És Mart – el planeta vermell.",
 "hint_planet_red": "Hi ha robots que s'hi passegen.",
 "q_planet_rings": "Aquest planeta té grans anells brillants de gel. És {first}, {second} o {third}?",
 "step_why_planet_rings": "És Saturn. Els altres gegants també tenen anells, però els de Saturn són de lluny els més grans i brillants.",
 "hint_planet_rings": "És el segon planeta més gran.",
 "q_planet_biggest": "Aquest és el planeta més gran de tots. És {first}, {second} o {third}?",
 "step_why_planet_biggest": "És Júpiter – tots els altres planetes hi cabrien.",
 "hint_planet_biggest": "És un gegant de gas, el cinquè des del sol.",
 "q_planet_home": "Aquest planeta té aigua, aire – i a tu! És {first}, {second} o {third}?",
 "step_why_planet_home": "És la Terra, és clar.",
 "hint_planet_home": "Mira cap avall.",
 "q_planet_closest": "Aquest planeta és el més proper al sol. És {first}, {second} o {third}?",
 "step_why_planet_closest": "És Mercuri – el planeta més petit i el més ràpid al voltant del sol.",
 "hint_planet_closest": "És el primer de la llista.",
 "q_planet_hottest": "Aquest és el planeta més calent – tant que fondria el plom. És {first}, {second} o {third}?",
 "step_why_planet_hottest": "És Venus. Els seus núvols espessos guarden la calor, així que és encara més calent que Mercuri.",
 "hint_planet_hottest": "És el planeta més brillant del nostre cel.",
 "q_planet_on_its_side": "Aquest planeta va estirat de costat mentre fa la volta al sol. És {first}, {second} o {third}?",
 "step_why_planet_on_its_side": "És Urà – segurament alguna cosa grossa el va xocar fa moltíssim temps.",
 "hint_planet_on_its_side": "És un gegant de gel, el setè des del sol.",
 "q_planet_farthest": "Aquest planeta és el més llunyà del sol. És {first}, {second} o {third}?",
 "step_why_planet_farthest": "És Neptú. Triga 165 anys a fer una volta al sol.",
 "hint_planet_farthest": "És l'últim de la llista.",
 "q_planet_backwards": "Aquest planeta gira al revés, així que allà el sol surt per l'oest. És {first}, {second} o {third}?",
 "step_why_planet_backwards": "És Venus – i gira tan a poc a poc que un dia allà dura més que el seu any.",
 "hint_planet_backwards": "És el nostre veí, més a prop del sol.",
 "q_planet_volcano": "Aquest planeta té el volcà més gran del sistema solar, gairebé tres vegades més alt que l'Everest. És {first}, {second} o {third}?",
 "step_why_planet_volcano": "És Mart. El volcà es diu Olympus Mons.",
 "hint_planet_volcano": "És el planeta vermell.",
 "q_planet_red_spot": "Aquest planeta té una tempesta més gran que tota la Terra – una taca vermella enorme. És {first}, {second} o {third}?",
 "step_why_planet_red_spot": "És Júpiter. La Gran Taca Vermella fa centenars d'anys que bufa.",
 "hint_planet_red_spot": "És el planeta més gran.",
 "q_planet_short_year": "En aquest planeta, un any dura només 88 dies. És {first}, {second} o {third}?",
 "step_why_planet_short_year": "És Mercuri – és el més proper al sol, així que la seva volta és la més curta.",
 "hint_planet_short_year": "Pensa en el que és més a prop del sol.",
 "q_planet_windy": "Aquest planeta té els vents més forts del sistema solar. És {first}, {second} o {third}?",
 "step_why_planet_windy": "És Neptú – allà el vent bufa a més de 2000 quilòmetres per hora.",
 "hint_planet_windy": "És el planeta més llunyà.",
 "q_planet_would_float": "Aquest planeta és tan lleuger per la seva mida que suraria en una banyera gegant. És {first}, {second} o {third}?",
 "step_why_planet_would_float": "És Saturn – és més lleuger que l'aigua per la seva mida.",
 "hint_planet_would_float": "Té grans anells.",
 "close_which_planet_1": "Ben endevinat! Pregunta'm «puc veure Júpiter aquesta nit?» i potser en veuràs un de veritat."
})
F.update({
 "topic_day_night.voc": [
  "el dia i la nit",
  "dia i nit"
 ],
 "topic_moon_phases.voc": [
  "les fases de la lluna",
  "fases de la lluna"
 ],
 "topic_planets_order.voc": [
  "els planetes",
  "planetes"
 ],
 "topic_stars_suns.voc": [
  "les estrelles",
  "estrelles"
 ],
 "topic_solar_system.voc": [
  "el sistema solar",
  "sistema solar",
  "cometes"
 ],
 "topic_seasons.voc": [
  "les estacions",
  "estacions"
 ],
 "topic_eclipses.voc": [
  "els eclipsis",
  "eclipsis"
 ],
 "topic_shooting_stars.voc": [
  "els estels fugaços",
  "estels fugaços"
 ],
 "topic_constellations.voc": [
  "les constel·lacions",
  "constel·lacions"
 ],
 "topic_spaceflight.voc": [
  "els viatges espacials",
  "coets",
  "astronautes"
 ],
 "topic_how_big.voc": [
  "que gran i que lluny",
  "que gran",
  "que lluny"
 ],
 "topic_which_planet.voc": [
  "quin planeta",
  "endevina el planeta"
 ],
 "opt_earth_spins.voc": [
  "la terra gira",
  "la terra"
 ],
 "opt_sun_moves.voc": [
  "el sol fa la volta",
  "el sol"
 ],
 "opt_one_day.voc": [
  "un dia",
  "dia"
 ],
 "opt_one_year.voc": [
  "un any",
  "any"
 ],
 "opt_from_sun.voc": [
  "del sol",
  "sol"
 ],
 "opt_own_light.voc": [
  "la seva pròpia llum",
  "pròpia llum"
 ],
 "opt_about_month.voc": [
  "més o menys un mes",
  "un mes",
  "mes"
 ],
 "opt_one_week.voc": [
  "una setmana",
  "setmana"
 ],
 "opt_far_sun.voc": [
  "un sol llunyà",
  "un sol"
 ],
 "opt_small_lamp.voc": [
  "un llumet",
  "llumet"
 ],
 "opt_stays.voc": [
  "es queda quieta",
  "quieta"
 ],
 "opt_moves.voc": [
  "es mou"
 ],
 "opt_gas.voc": [
  "gas"
 ],
 "opt_rock.voc": [
  "roca"
 ],
 "opt_ice_dust.voc": [
  "gel i pols",
  "gel",
  "pols"
 ],
 "opt_fire.voc": [
  "foc"
 ],
 "opt_tilt.voc": [
  "s'inclina",
  "inclinada"
 ],
 "opt_closer.voc": [
  "més a prop del sol",
  "més a prop"
 ],
 "opt_true.voc": [
  "sí",
  "cert"
 ],
 "opt_false.voc": [
  "no",
  "fals"
 ],
 "opt_full_moon.voc": [
  "lluna plena"
 ],
 "opt_new_moon.voc": [
  "lluna nova"
 ],
 "opt_eclipse_glasses.voc": [
  "ulleres d'eclipsi",
  "ulleres d'eclipsi de veritat"
 ],
 "opt_sunglasses.voc": [
  "ulleres de sol"
 ],
 "opt_dust.voc": [
  "una mota de pols",
  "mota de pols",
  "pols"
 ],
 "opt_real_stars.voc": [
  "una estrella de veritat",
  "estrella de veritat"
 ],
 "opt_about_100_km.voc": [
  "100 quilòmetres",
  "cent quilòmetres"
 ],
 "opt_in_the_garden.voc": [
  "al jardí",
  "jardí"
 ],
 "opt_far_apart.voc": [
  "molt lluny",
  "lluny"
 ],
 "opt_close.voc": [
  "a prop"
 ],
 "opt_pointer_stars.voc": [
  "el carro",
  "estrelles del davant"
 ],
 "opt_brightest_star.voc": [
  "l'estrella més brillant",
  "la més brillant"
 ],
 "opt_robots.voc": [
  "robots",
  "robot",
  "ròvers"
 ],
 "opt_astronauts.voc": [
  "astronautes",
  "persones"
 ],
 "opt_ninety_minutes.voc": [
  "una hora i mitja",
  "noranta minuts",
  "90 minuts"
 ],
 "opt_a_thousand.voc": [
  "mil",
  "1000"
 ],
 "opt_a_million.voc": [
  "un milió",
  "milió"
 ],
 "opt_a_billion.voc": [
  "mil milions"
 ],
 "opt_two.voc": [
  "dues",
  "dos",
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
  "nou dies",
  "dies"
 ],
 "opt_nine_years.voc": [
  "nou anys"
 ],
 "opt_nine_hundred_years.voc": [
  "nou-cents anys",
  "900 anys"
 ],
 "opt_eight_seconds.voc": [
  "vuit segons",
  "segons"
 ],
 "opt_eight_minutes.voc": [
  "vuit minuts",
  "minuts"
 ],
 "opt_eight_hours.voc": [
  "vuit hores",
  "hores"
 ],
 "opt_one_second.voc": [
  "un segon",
  "segon"
 ],
 "opt_one_minute.voc": [
  "un minut",
  "minut"
 ],
 "opt_one_hour.voc": [
  "una hora",
  "hora"
 ],
 "opt_km_384.voc": [
  "384 quilòmetres",
  "només 384"
 ],
 "opt_km_384_thousand.voc": [
  "384 mil",
  "mil"
 ],
 "opt_km_384_million.voc": [
  "384 milions",
  "milions"
 ],
 "opt_km_150_thousand.voc": [
  "150 mil",
  "mil"
 ],
 "opt_km_150_million.voc": [
  "150 milions",
  "milions"
 ],
 "opt_km_150_billion.voc": [
  "150 mil milions",
  "mil milions"
 ],
 "lesson.intent": [
  "ensenya'm sobre l'espai",
  "ensenya'm astronomia",
  "comença el professor de l'espai",
  "ensenya'm {topic}",
  "parlem de {topic}",
  "vull aprendre {topic}",
  "juguem a {topic}"
 ],
 "progress.intent": [
  "què hem vist amb el professor de l'espai",
  "què he après de l'espai"
 ]
})

PANEL["space.intro"] = "El cel on ets. Pregunta «què puc veure al cel aquesta nit?», «a quina hora es pon el sol?», «quan hi ha lluna plena?», «puc veure Júpiter aquesta nit?», «quan hi ha estels fugaços?» o «quan és el proper eclipsi?». Tot es calcula en aquest dispositiu per al seu lloc i l'hora d'ara – no es baixa res d'internet. Digues «ensenya'm el mapa del cel» per veure el cel que tens a sobre, i «ensenya'm sobre l'espai» per a lliçons i petites endevinalles sobre el dia i la nit, la Lluna, els planetes, les estrelles i com n'és de gran tot."


# Milestone 4: levels 3 and 4, star signs, myth or fact, find it tonight – machine translated from English, not reviewed
TJ.update({
 "title_sign": "El sol i els signes del zodíac",
 "sign_sun_in": "Avui la constel·lació que hi ha darrere del sol és {con}.",
 "sign_same": "Aquest és també el signe del calendari ara mateix: {con}.",
 "sign_calendar": "Però el signe del calendari ara mateix és {con}.",
 "sign_why": "No coincideixen perquè l'eix de la Terra trontolla a poc a poc, com una baldufa. Des que els signes van rebre el nom fa més de 2000 anys, el cel s'ha desplaçat gairebé un signe sencer.",
 "sign_oph": "El Serpentari ni tan sols és un dels dotze signes, tot i que el sol hi passa cada any a finals de novembre i al desembre.",
 "sign_astrology": "Els horòscops es basen en els signes del zodíac. És una tradició antiga que molta gent coneix i gaudeix, però no és ciència: les estrelles no decideixen qui ets ni què et passarà.",
 "title_find": "Troba-ho al cel",
 "find_intro_now": "Sortim a buscar alguna cosa al cel ara mateix.",
 "find_intro_later": "Aquesta nit a les {time}, quan sigui fosc, pots sortir a buscar això.",
 "find_eyes": "Posa't en un lloc fosc, lluny dels llums, i deixa que els ulls s'acostumin a la foscor uns minuts.",
 "find_nothing": "Aquesta nit no hi ha gaire cosa fàcil de trobar. Prova-ho una altra nit – i pregunta'm què hi ha al cel.",
 "find_moon": "Primer la Lluna: mira {height} {dir}.",
 "find_planet": "Després {planet}: un punt brillant que no fa pampallugues, {height} {dir}.",
 "find_figure": "I després {con}: mira {height} {dir}.",
 "find_found_q": "L'has trobat?",
 "find_yes": "Molt bé!",
 "find_hint_moon": "Potser és darrere d'una casa o d'un arbre. Mou-te una mica o torna a mirar més tard aquesta nit.",
 "find_hint_planet": "{Planet} brilla més que les estrelles del voltant, i la seva llum és tranquil·la mentre les estrelles fan pampallugues.",
 "find_hint_figure": "Busca primer les estrelles més brillants en aquella direcció i després el dibuix entre elles. El mapa del cel t'hi pot ajudar – només demana'm que te l'ensenyi.",
 "find_done": "Aquest és el cel d'aquesta nit. Que el gaudeixis!",
 "topic_star_lives": "la vida de les estrelles",
 "talk_star_lives_1": "Les estrelles neixen en núvols enormes de gas i pols. On el núvol és més dens, la gravetat l'ajunta fins que al centre fa tanta calor que l'estrella comença a brillar.",
 "talk_star_lives_2": "Una estrella com el sol brilla uns deu mil milions d'anys. El nostre sol va més o menys per la meitat.",
 "talk_star_lives_3": "Al final, el sol s'inflarà fins a ser una gegant vermella, deixarà anar les capes de fora i quedarà un nucli petit i calent: una nana blanca.",
 "talk_star_lives_4": "Només les estrelles molt més pesants que el sol acaben en una explosió enorme, una supernova – i les més pesants de totes deixen un forat negre.",
 "q_star_born": "On neixen les estrelles: {first} o {second}?",
 "opt_in_clouds": "en núvols de gas i pols",
 "opt_from_planets": "a partir de planetes",
 "step_why_star_born": "En núvols de gas i pols. La gravetat ajunta el gas fins que al centre fa tanta calor i és tan dens que l'hidrogen es fusiona en heli – i l'estrella brilla.",
 "q_sun_end": "En què es convertirà el nostre sol al final de tot: {first} o {second}?",
 "opt_white_dwarf": "una nana blanca",
 "opt_black_hole": "un forat negre",
 "step_why_sun_end": "En una nana blanca. El sol és massa lleuger per convertir-se en un forat negre – cal una estrella moltes vegades més pesant. I no passarà fins d'aquí a uns cinc mil milions d'anys.",
 "hint_star_lives": "Pensa en el que pesa el sol comparat amb les estrelles més grans.",
 "close_star_lives_1": "El ferro de la teva sang i el calci dels teus ossos es van fabricar en estrelles que van morir molt abans que nasqués el sol. Estàs fet de pols d'estrelles.",
 "topic_galaxies": "les galàxies i els anys llum",
 "talk_galaxies_1": "El sol és una estrella entre centenars de milers de milions de la nostra galàxia, la Via Làctia – una espiral enorme i plana dins de la qual vivim.",
 "talk_galaxies_2": "En una nit fosca la veus com una banda pàl·lida que travessa el cel. Aquesta banda és la llum de milers de milions d'estrelles, massa lluny per veure-les una a una.",
 "talk_galaxies_3": "Allà fora, les distàncies es mesuren en anys llum: el que recorre la llum en un any – gairebé deu bilions de quilòmetres.",
 "talk_galaxies_4": "La galàxia gran més propera, Andròmeda, és a dos milions i mig d'anys llum. Des d'un lloc fosc la pots veure a ull nu com una taqueta tènue.",
 "q_light_year": "Un any llum és {first} o {second}?",
 "opt_a_distance": "una distància",
 "opt_a_time": "un temps",
 "step_why_light_year": "Una distància – el que recorre la llum en un any. La paraula any només diu quant de temps ha viatjat la llum.",
 "q_milky_way_stars": "Quantes estrelles hi ha a la Via Làctia: {first} o {second}?",
 "opt_hundreds_of_billions": "centenars de milers de milions",
 "opt_a_few_thousand": "uns quants milers",
 "step_why_milky_way_stars": "Centenars de milers de milions. A ull nu en pots veure com a molt uns quants milers en una nit fosca – una part minúscula.",
 "hint_galaxies": "Pensa en com de lluny pot arribar la llum en tot un any.",
 "close_galaxies_1": "I la Via Làctia és només una de potser dos bilions de galàxies de l'univers que podem veure.",
 "topic_black_holes": "els forats negres",
 "talk_black_holes_1": "Un forat negre és un lloc on hi ha tanta matèria atapeïda que la gravetat no deixa sortir res – ni tan sols la llum.",
 "talk_black_holes_2": "La vora d'on ja no es pot tornar es diu horitzó d'esdeveniments. Fora d'aquesta vora, un forat negre atreu com qualsevol altra cosa pesant.",
 "talk_black_holes_3": "El 2019, l'Event Horizon Telescope – radiotelescopis de tota la Terra treballant junts – va mostrar la primera imatge de l'ombra d'un forat negre: un centre fosc amb un anell de gas calent i brillant al voltant.",
 "talk_black_holes_4": "Al centre de la nostra pròpia galàxia hi ha un forat negre quatre milions de vegades més pesant que el sol. És molt lluny, i estem ben segurs.",
 "q_bh_light": "Pot sortir la llum de dins d'un forat negre: {first} o {second}?",
 "step_why_bh_light": "No. Dins de l'horitzó d'esdeveniments, fins i tot la llum queda atrapada – per això és negre.",
 "q_bh_picture": "Què mostra la famosa imatge d'un forat negre: {first} o {second}?",
 "opt_shadow": "la seva ombra fosca amb gas brillant al voltant",
 "opt_inside": "com és per dins",
 "step_why_bh_picture": "L'ombra amb el gas brillant al voltant. Ningú no pot veure dins d'un forat negre – no en surt gens de llum.",
 "hint_black_holes": "Què et diu la paraula negre sobre la llum?",
 "close_black_holes_1": "Si canviéssim el sol per un forat negre que pesés el mateix, la Terra continuaria girant-hi al voltant igual – només que seria fosc i faria fred.",
 "topic_big_bang": "el Big Bang",
 "talk_big_bang_1": "Fa uns 13.800 milions d'anys, tot l'univers que podem veure estava atapeït, increïblement calent i dens. Des d'aleshores s'expandeix i es refreda.",
 "talk_big_bang_2": "Ho sabem perquè les galàxies llunyanes s'allunyen de nosaltres – com més lluny, més de pressa – i perquè encara captem la feble lluentor del començament calent, per tot el cel.",
 "talk_big_bang_3": "El Big Bang no va ser una explosió en un lloc. És el mateix espai que s'estira, a tot arreu alhora.",
 "q_universe_age": "Quants anys té l'univers: {first} o {second}?",
 "opt_about_14_billion": "uns 14.000 milions d'anys",
 "opt_about_6000": "uns 6000 anys",
 "step_why_universe_age": "Uns 13.800 milions d'anys. La Terra en té uns 4500 milions – un terç d'això.",
 "q_expanding": "Què és cert de l'univers: {first} o {second}?",
 "opt_getting_bigger": "s'està fent més gran",
 "opt_staying_same": "sempre té la mateixa mida",
 "step_why_expanding": "S'està fent més gran. Les galàxies s'allunyen les unes de les altres perquè l'espai entre elles s'estira.",
 "hint_big_bang": "Pensa en les galàxies que s'allunyen de nosaltres.",
 "close_big_bang_1": "Quan mires Andròmeda, veus llum que en va sortir fa dos milions i mig d'anys. Mirar lluny és mirar el passat.",
 "topic_exoplanets": "els planetes d'altres estrelles",
 "talk_exoplanets_1": "Moltes estrelles també tenen planetes. Els anomenem exoplanetes, i ja se n'han trobat més de cinc mil.",
 "talk_exoplanets_2": "Són massa petits i febles per veure'ls al costat de la seva estrella brillant. La majoria es troben perquè l'estrella s'apaga una miqueta cada vegada que un planeta hi passa per davant, o perquè l'estrella es belluga una mica quan el planeta l'estira.",
 "talk_exoplanets_3": "Alguns potser són just a la distància bona de la seva estrella perquè l'aigua sigui líquida. Si hi viu alguna cosa, encara ningú no ho sap.",
 "q_exo_what": "Què és un exoplaneta: {first} o {second}?",
 "opt_planet_other_star": "un planeta al voltant d'una altra estrella",
 "opt_new_star": "una estrella nova",
 "step_why_exo_what": "Un planeta al voltant d'una estrella que no és el sol – exo vol dir fora.",
 "q_exo_found": "Com es troben la majoria dels exoplanetes: {first} o {second}?",
 "opt_star_dims": "l'estrella s'apaga una mica quan el planeta hi passa per davant",
 "opt_photo_easy": "es fa una foto del planeta i ja està",
 "step_why_exo_found": "L'estrella s'apaga una mica quan el planeta hi passa per davant. El planeta mateix és massa feble per veure'l al costat de la seva estrella.",
 "hint_exoplanets": "Un planeta és minúscul i fosc al costat d'una estrella.",
 "close_exoplanets_1": "Potser algú trobarà senyals de vida en un d'ells mentre tu visquis.",
 "topic_star_signs": "els signes del zodíac",
 "talk_star_signs_1": "Al llarg de l'any, el sol sembla moure's a poc a poc entre les estrelles. Les constel·lacions per davant de les quals passa formen el zodíac.",
 "talk_star_signs_2": "Els dotze signes van rebre el nom per elles fa més de 2000 anys. Però l'eix de la Terra trontolla a poc a poc, així que avui el sol és gairebé una constel·lació més enllà – i a més passa per una tretzena, el Serpentari.",
 "talk_star_signs_3": "L'astrologia diu que els signes expliquen com ets i què passarà. És una tradició antiga, i a molta gent li agrada el seu horòscop – però no és ciència. Quan s'ha posat a prova, les estrelles no han dit res sobre les persones.",
 "q_sign_matches": "El teu signe del calendari coincideix sempre amb la constel·lació on era el sol quan vas néixer: {first} o {second}?",
 "step_why_sign_matches": "No – gairebé sempre és la constel·lació del costat, perquè el cel s'ha desplaçat des que els signes van rebre el nom. Pregunta'm «on és el sol entre les estrelles?» i et dic la d'avui.",
 "q_astrology_science": "L'astrologia és ciència: {first} o {second}?",
 "step_why_astrology_science": "No. És una tradició i una creença, i la pots gaudir si vols. Però a les proves, els signes no han pogut dir res de cert sobre les persones.",
 "hint_star_signs": "Pensa en l'eix de la Terra, que trontolla a poc a poc.",
 "close_star_signs_1": "L'astronomia tracta d'on són de debò les estrelles. I això ja és prou emocionant.",
 "topic_sky_coordinates": "orientar-se al cel",
 "talk_sky_coordinates_1": "Cada estrella té una adreça al cel: ascensió recta i declinació – una mena de longitud i latitud al mateix cel.",
 "talk_sky_coordinates_2": "On la veus des del teu jardí és, en canvi, altura i direcció: quants graus sobre l'horitzó i cap a quin costat. Això canvia durant la nit mentre la Terra gira.",
 "talk_sky_coordinates_3": "La teva mà és un regle: un puny amb el braç estirat tapa uns deu graus, un dit més o menys un. De l'horitzó fins just a sobre del cap hi ha noranta graus.",
 "talk_sky_coordinates_4": "Amb uns prismàtics es comença per una estrella brillant que coneixes i se salta d'estrella en estrella fins al que busques. Així s'orienta la majoria.",
 "q_sky_address": "Què fan servir els astrònoms com a adreça d'una estrella al cel: {first} o {second}?",
 "opt_ra_dec": "ascensió recta i declinació",
 "opt_street_address": "la direcció des de casa teva",
 "step_why_sky_address": "Ascensió recta i declinació. Són les mateixes per a una estrella siguis on siguis, mentre que la direcció i l'altura canvien amb el lloc i l'hora.",
 "q_fist_degrees": "Quant cel tapa un puny amb el braç estirat: {first} o {second}?",
 "opt_ten_degrees": "uns deu graus",
 "opt_one_degree": "més o menys un grau",
 "step_why_fist_degrees": "Uns deu graus. Un dit és més o menys un grau – el doble d'ample que la lluna plena.",
 "hint_sky_coordinates": "Estira el braç i mira.",
 "close_sky_coordinates_1": "La propera vegada que et digui que una cosa és a mitja altura, són uns quatre o cinc punys sobre l'horitzó.",
 "topic_how_computed": "com calculo el cel",
 "talk_how_computed_1": "No busco res a internet. Calculo el cel aquí, a l'aparell, amb una petita biblioteca que es diu Astronomy Engine.",
 "talk_how_computed_2": "Coneix les òrbites dels planetes com a llargues sèries de nombres que han calculat els astrònoms – models com VSOP87 – i suma on és cada planeta en el moment que preguntes.",
 "talk_how_computed_3": "Després calculo on el veuries des del teu lloc: el gir de la Terra, la seva inclinació, fins i tot com l'aire doblega la llum a prop de l'horitzó.",
 "talk_how_computed_4": "Les estrelles vénen del Yale Bright Star Catalogue, i les constel·lacions les hem dibuixat nosaltres.",
 "q_where_from": "Com sé on són els planetes: {first} o {second}?",
 "opt_calculates": "ho calculo a partir de les seves òrbites",
 "opt_internet": "ho pregunto a internet",
 "step_why_where_from": "Ho calculo a partir de les seves òrbites, aquí mateix. Per això funciona sense internet, i res sobre on ets no surt de l'aparell.",
 "q_how_exact": "Quina precisió té: {first} o {second}?",
 "opt_arcminute": "més o menys un minut d'arc – molt millor del que veu l'ull",
 "opt_rough": "només aproximada – més o menys un punt cardinal sencer",
 "step_why_how_exact": "Més o menys un minut d'arc – una trentena part de l'amplada de la Lluna. Arrodoneixo quan t'ho dic, perquè «baix al sud-oest» és més fàcil de fer servir a fora.",
 "hint_how_computed": "Pensa en el que passa quan no hi ha internet.",
 "close_how_computed_1": "Aquest mateix tipus de càlcul envia sondes a Mart i prediu eclipsis amb centenars d'anys d'antelació.",
 "topic_light_pollution": "la contaminació lumínica i el cel fosc",
 "talk_light_pollution_1": "En una ciutat, els fanals i els rètols lluminosos fan brillar el cel, i la majoria de les estrelles hi desapareixen.",
 "talk_light_pollution_2": "Sota un cel ben fosc pots veure uns quants milers d'estrelles i la Via Làctia. En una gran ciutat, potser unes poques dotzenes.",
 "talk_light_pollution_3": "Els ulls també necessiten temps: triguen uns vint minuts a les fosques a veure les estrelles febles. Una ullada a un mòbil brillant i tornes a començar – la llum vermella és més suau per a ells.",
 "q_stars_city": "En una ciutat es veuen {first} o {second} estrelles?",
 "opt_fewer": "menys",
 "opt_more": "més",
 "step_why_stars_city": "Menys. La llum de la ciutat il·lumina l'aire, i les estrelles febles s'hi ofeguen.",
 "q_dark_eyes": "Quant triguen els ulls a acostumar-se a la foscor: {first} o {second}?",
 "opt_twenty_minutes": "uns vint minuts",
 "step_why_dark_eyes": "Uns vint minuts – i continuen millorant una mica durant més temps.",
 "hint_light_pollution": "Pensa en una nit al camp i una altra a la ciutat.",
 "close_light_pollution_1": "Val la pena tenir cura d'un cel fosc: per les estrelles i pels animals que necessiten la nit.",
 "topic_myth_fact": "mite o realitat",
 "talk_myth_fact_1": "Es diuen moltes coses sobre l'espai. Algunes són veritat, i d'altres són mites.",
 "talk_myth_fact_2": "Jo dic una cosa, i tu em dius: mite o realitat?",
 "opt_myth": "mite",
 "opt_fact": "realitat",
 "hint_myth_fact": "Pensa si de debò pot ser així.",
 "q_myth_dark_side": "La Lluna té una cara fosca que mai no rep llum del sol. {first} o {second}?",
 "step_why_myth_dark_side": "Mite. La Lluna té una cara que mai no veiem des de la Terra, però rep tanta llum del sol com l'altra.",
 "q_myth_great_wall": "La Gran Muralla Xinesa es veu des de la Lluna. {first} o {second}?",
 "step_why_myth_great_wall": "Mite. La muralla és llarga, però molt estreta. Fins i tot des de l'estació espacial els astronautes amb prou feines la veuen – i la Lluna és mil vegades més lluny.",
 "q_myth_seasons_distance": "És estiu perquè la Terra és més a prop del sol. {first} o {second}?",
 "step_why_myth_seasons_distance": "Mite. És perquè la Terra està inclinada. De fet, la Terra és més a prop del sol a principis de gener.",
 "q_myth_sun_star": "El sol és una estrella. {first} o {second}?",
 "step_why_myth_sun_star": "Realitat. El sol és una estrella normal i corrent – només sembla molt més gran perquè és molt a prop.",
 "q_myth_same_face": "La Lluna ens ensenya sempre la mateixa cara. {first} o {second}?",
 "step_why_myth_same_face": "Realitat. La Lluna fa una volta sobre si mateixa per cada volta que fa a la Terra, així que sempre ens mira la mateixa cara.",
 "q_myth_space_silent": "A l'espai no hi ha so. {first} o {second}?",
 "step_why_myth_space_silent": "Realitat. El so necessita aire o alguna cosa per on viatjar, i l'espai és gairebé buit. Les explosions de les pel·lícules s'hi afegeixen per donar-hi emoció.",
 "q_myth_sign_personality": "El teu signe del zodíac decideix com ets. {first} o {second}?",
 "step_why_myth_sign_personality": "Mite. A molta gent li agraden els horòscops, però quan s'ha posat a prova, els signes no diuen res de com són les persones.",
 "q_myth_black_hole_vacuum": "Els forats negres s'empassen tot el que tenen al voltant com un aspirador. {first} o {second}?",
 "step_why_myth_black_hole_vacuum": "Mite. Lluny d'un forat negre, atreu igual que una estrella que pesi el mateix. Les coses hi poden girar al voltant sense problema – cal acostar-s'hi moltíssim per caure-hi.",
 "q_myth_twinkle_air": "Les estrelles fan pampallugues per culpa de l'aire. {first} o {second}?",
 "step_why_myth_twinkle_air": "Realitat. L'aire que tenim a sobre es mou tota l'estona i doblega una mica la llum de les estrelles. Vistes des de l'espai, les estrelles no fan pampallugues.",
 "q_myth_venus_hotter": "Venus és més calenta que Mercuri, tot i que Mercuri és més a prop del sol. {first} o {second}?",
 "step_why_myth_venus_hotter": "Realitat. L'aire espès de diòxid de carboni de Venus guarda la calor – allà fa més de 460 graus, de dia i de nit.",
 "q_myth_north_star_brightest": "L'estrella Polar és l'estrella més brillant del cel. {first} o {second}?",
 "step_why_myth_north_star_brightest": "Mite. La Polar té una brillantor força normal. És famosa perquè es queda quieta al nord, no perquè brilli més – aquesta és Sírius.",
 "q_myth_old_light": "Quan mires una estrella, la veus com era fa molt de temps. {first} o {second}?",
 "step_why_myth_old_light": "Realitat. La llum ha viatjat durant anys, de vegades milers d'anys. Estàs mirant el passat.",
 "close_myth_fact_1": "Ben pensat! Sempre val la pena preguntar: com ho sabem?"
})
F.update({
 "q_sun_sign.voc": [
  "signe del zodíac",
  "el meu signe",
  "zodíac",
  "on és el sol entre les estrelles",
  "en quina constel·lació és el sol",
  "horòscop"
 ],
 "topic_star_lives.voc": [
  "la vida de les estrelles",
  "vida de les estrelles",
  "com neixen les estrelles",
  "supernoves",
  "nanes blanques"
 ],
 "topic_galaxies.voc": [
  "les galàxies i els anys llum",
  "les galàxies",
  "galàxies",
  "la via làctia",
  "anys llum",
  "andròmeda"
 ],
 "topic_black_holes.voc": [
  "els forats negres",
  "forats negres",
  "forat negre"
 ],
 "topic_big_bang.voc": [
  "el big bang",
  "big bang",
  "l'univers"
 ],
 "topic_exoplanets.voc": [
  "els planetes d'altres estrelles",
  "exoplanetes",
  "exoplaneta",
  "vida a l'espai"
 ],
 "topic_star_signs.voc": [
  "els signes del zodíac",
  "signes del zodíac",
  "zodíac",
  "astrologia",
  "horòscops"
 ],
 "topic_sky_coordinates.voc": [
  "orientar-se al cel",
  "coordenades",
  "prismàtics",
  "telescopi"
 ],
 "topic_how_computed.voc": [
  "com calcules el cel",
  "com calcules",
  "astronomy engine"
 ],
 "topic_light_pollution.voc": [
  "la contaminació lumínica",
  "contaminació lumínica",
  "cel fosc"
 ],
 "topic_myth_fact.voc": [
  "mite o realitat",
  "els mites",
  "mites",
  "mite"
 ],
 "opt_in_clouds.voc": [
  "en núvols",
  "núvols",
  "gas i pols"
 ],
 "opt_from_planets.voc": [
  "a partir de planetes",
  "planetes"
 ],
 "opt_white_dwarf.voc": [
  "una nana blanca",
  "nana blanca"
 ],
 "opt_black_hole.voc": [
  "un forat negre",
  "forat negre"
 ],
 "opt_a_distance.voc": [
  "una distància",
  "distància"
 ],
 "opt_a_time.voc": [
  "un temps",
  "temps"
 ],
 "opt_hundreds_of_billions.voc": [
  "centenars de milers de milions",
  "milers de milions"
 ],
 "opt_a_few_thousand.voc": [
  "uns quants milers",
  "milers"
 ],
 "opt_shadow.voc": [
  "la seva ombra",
  "l'ombra",
  "ombra",
  "gas brillant"
 ],
 "opt_inside.voc": [
  "per dins",
  "dins"
 ],
 "opt_about_14_billion.voc": [
  "14.000 milions",
  "catorze mil milions",
  "milions d'anys"
 ],
 "opt_about_6000.voc": [
  "6000",
  "sis mil",
  "6000 anys"
 ],
 "opt_getting_bigger.voc": [
  "més gran",
  "es fa més gran",
  "s'expandeix"
 ],
 "opt_staying_same.voc": [
  "la mateixa mida",
  "mateixa mida"
 ],
 "opt_planet_other_star.voc": [
  "un planeta al voltant d'una altra estrella",
  "un planeta",
  "planeta"
 ],
 "opt_new_star.voc": [
  "una estrella nova",
  "estrella nova"
 ],
 "opt_star_dims.voc": [
  "s'apaga",
  "l'estrella s'apaga",
  "menys brillant"
 ],
 "opt_photo_easy.voc": [
  "una foto",
  "foto"
 ],
 "opt_ra_dec.voc": [
  "ascensió recta",
  "declinació",
  "ascensió recta i declinació"
 ],
 "opt_street_address.voc": [
  "la direcció des de casa teva",
  "direcció",
  "casa"
 ],
 "opt_ten_degrees.voc": [
  "deu graus",
  "10 graus",
  "deu"
 ],
 "opt_one_degree.voc": [
  "un grau",
  "1 grau"
 ],
 "opt_calculates.voc": [
  "ho calcules",
  "calcules",
  "calcular",
  "òrbites"
 ],
 "opt_internet.voc": [
  "internet",
  "ho preguntes a internet"
 ],
 "opt_arcminute.voc": [
  "un minut d'arc",
  "minut d'arc",
  "molt precís",
  "molt millor"
 ],
 "opt_rough.voc": [
  "aproximada",
  "només aproximada"
 ],
 "opt_fewer.voc": [
  "menys"
 ],
 "opt_more.voc": [
  "més"
 ],
 "opt_twenty_minutes.voc": [
  "vint minuts",
  "20 minuts",
  "minuts"
 ],
 "opt_myth.voc": [
  "mite",
  "un mite",
  "fals",
  "no és veritat"
 ],
 "opt_fact.voc": [
  "realitat",
  "veritat",
  "és veritat",
  "un fet"
 ],
 "sign.intent": [
  "quin és el meu signe del zodíac",
  "quin signe és ara",
  "on és el sol entre les estrelles",
  "en quina constel·lació és el sol",
  "parla'm dels signes del zodíac",
  "quin signe del zodíac toca ara"
 ],
 "find.intent": [
  "què puc trobar al cel aquesta nit",
  "sortim a buscar alguna cosa al cel",
  "ajuda'm a trobar alguna cosa al cel",
  "què he de buscar aquesta nit",
  "anem a mirar les estrelles"
 ]
})

# every way of asking for the star sign is also heard as the question
F["q_sun_sign.voc"] = list(dict.fromkeys(F["q_sun_sign.voc"] + F["sign.intent"]))
# horoscopes are the horoscope skill's – the star sign question never takes them
F["q_sun_sign.voc"] = [x for x in F["q_sun_sign.voc"] if "horo" not in x]


# NASA pictures and the calm starry screen – machine translated from English, not reviewed
TJ.update({
 "picture_blue_marble": "Aquí tens la Terra, tal com la van veure els astronautes de l'Apol·lo 17 de camí cap a la Lluna.",
 "picture_earthrise": "Aquí surt la Terra sobre la Lluna, vista des de l'Apol·lo 8 – les primeres persones que van fer la volta a la Lluna.",
 "picture_pale_blue_dot": "Aquest puntet a la franja de llum és la Terra, vista per la Voyager 1 des de sis mil milions de quilòmetres.",
 "picture_earth_mars": "Aquí tens la Terra i Mart l'una al costat de l'altre, a la mateixa escala. Mart és més o menys la meitat d'ample.",
 "picture_by": "Imatge: {credit}",
 "calm_start": "Aquest és el cel que tens a sobre ara mateix. Gira a poc a poc, igual que el de debò. Digues para quan vulguis treure'l.",
 "calm_no_screen": "El cel estrellat necessita una pantalla, i aquest aparell no en té."
})
F.update({"calm.intent": ["ensenya'm el cel estrellat", "ensenya el cel de nit", "cel estrellat", "posa les estrelles a la pantalla"]})


# Milestone 5: the space station – machine translated from English, not reviewed
TJ.update({
 "title_iss": "L'estació espacial",
 "iss_off": "Puc trobar l'Estació Espacial Internacional, però per això he de descarregar la seva òrbita d'internet un cop al dia, i això està desactivat. Un adult ho pot activar al tauler de control, al professor de l'espai.",
 "iss_no_orbit": "Ara mateix no he pogut descarregar l'òrbita de l'estació espacial – potser no hi ha internet. Torna-ho a provar més tard.",
 "iss_none": "Els propers {days} dies no es pot veure l'estació espacial des d'aquí: passa de dia o a l'ombra de la Terra. Torna-m'ho a preguntar d'aquí a uns dies.",
 "iss_pass": "Pots veure l'Estació Espacial Internacional a les {time} {day}.",
 "iss_path": "Apareix {from_dir}, travessa el cel {height} i desapareix {to_dir}. Triga uns {length}.",
 "iss_look": "Sembla una estrella brillant que es mou tranquil·la pel cel – no fa pampallugues. A bord hi viuen astronautes.",
 "iss_more": "Passa {n} vegades més els propers {days} dies."
})
F.update({"q_iss.voc": ["estació espacial", "l'estació espacial", "la iss", "iss", "quan puc veure l'estació espacial", "quan passa l'estació espacial", "puc veure l'estació espacial aquesta nit", "on és l'estació espacial"], "iss.intent": ["quan puc veure l'estació espacial", "quan passa l'estació espacial", "puc veure l'estació espacial aquesta nit", "on és l'estació espacial"]})
PANEL.update({"space.iss": "L'Estació Espacial Internacional", "space.iss.hint": "Buscar els passos de l'estació espacial. Descarrega l'òrbita de l'estació de CelesTrak (celestrak.org) un cop al dia – no s'envia res sobre aquest aparell ni el lloc – i la petició apareix al registre de xarxa. Desactivat d'entrada."})
TJ["iss_one_more"] = "Passa una vegada més els propers {days} dies."


# Milestone 6: what's happening in the sky – machine translated from English, not reviewed
TJ.update({
 "title_events": "El que passa al cel",
 "events_intro": "Això és el que passa al cel els propers {days} dies.",
 "events_none": "Els propers {days} dies no passa res d'especial al cel – però els planetes i la Lluna sempre mereixen una ullada.",
 "ev_opposition": "{Day}, {Planet} és just davant del sol: es veu tota la nit i brilla més que en tot l'any.",
 "ev_elong_evening": "{Day}, {Planet} és tan lluny del sol com pot: és fàcil de veure baix, a l'oest, després de la posta de sol.",
 "ev_elong_morning": "{Day}, {Planet} és tan lluny del sol com pot: és fàcil de veure baix, a l'est, abans que surti el sol.",
 "ev_pair": "{Day}, {Planet} i {other} són molt a prop al cel – a només {deg} graus.",
 "ev_moon_near": "{Day}, la Lluna és just al costat de {Planet}.",
 "ev_supermoon": "{Day}, la lluna plena és una superlluna – més a prop que de costum, a uns {km} quilòmetres, i una mica més gran i brillant.",
 "ev_equinox": "{Day} és l'equinocci: el dia i la nit duren el mateix a tota la Terra.",
 "ev_solstice_long": "{Day} és el solstici i el dia més llarg de l'any aquí.",
 "ev_solstice_short": "{Day} és el solstici i el dia més curt de l'any aquí – després els dies s'allarguen.",
 "ev_eclipse_moon": "{Day} hi ha un eclipsi de Lluna que es veu des d'aquí – pregunta'm pels eclipsis per saber-ne més.",
 "ev_eclipse_sun": "{Day} hi ha un eclipsi de sol que es veu des d'aquí – no miris mai directament el sol. Pregunta'm pels eclipsis per saber-ne més.",
 "ev_shower": "{Day}, els estels fugaços de les {shower} són al seu millor moment."
})
F.update({"q_events.voc": ["què passa al cel aquest mes", "què passa aviat al cel", "alguna cosa interessant al cel", "esdeveniments al cel"], "events.intent": ["què passa al cel aquest mes", "què passa aviat al cel", "alguna cosa interessant al cel", "esdeveniments al cel"]})


# Milestone 6: launches, people in space, live and the probes – machine translated from English, not reviewed
TJ.update({
 "title_launches": "Llançaments i aterratges",
 "title_people": "Qui és a l'espai",
 "title_live": "En directe des de l'espai",
 "title_probes": "Les sondes d'allà fora",
 "news_off": "Et puc explicar llançaments, aterratges i qui és a l'espai, però ho he d'anar a buscar a internet, i això està desactivat. Un adult ho pot activar al tauler de control, al Professor de l'espai.",
 "news_no_net": "No he pogut portar notícies de l'espai ara mateix – potser no hi ha internet. Torna-ho a provar més tard.",
 "news_source": "De Launch Library 2 de The Space Devs.",
 "launch_exact": "{Day} a les {time} s'enlaira un {rocket} des de {where} amb {mission}.",
 "launch_day": "{Day} s'ha d'enlairar un {rocket} des de {where} amb {mission} – l'hora encara no està fixada.",
 "launch_crewed": "Hi ha persones a bord!",
 "happening": "{Day}: {name}.",
 "people_count": "Ara mateix hi ha {n} persones a l'espai.",
 "people_iss": "A l'Estació Espacial Internacional: {names}.",
 "people_tiangong": "A l'estació espacial xinesa Tiangong: {names}.",
 "live_now": "En directe ara: {name}.",
 "live_next": "El pròxim que s'emet en directe és {Day} a les {time}: {name}.",
 "live_none": "No sé de res que s'emeti en directe des de l'espai els pròxims dies.",
 "live_where": "Pots veure les emissions a internet, per exemple a NASA+ o als canals de YouTube de les agències espacials.",
 "probes_off": "Et puc dir com de lluny són la Voyager i les altres sondes, però ho he de demanar a la NASA un cop al dia, i això està desactivat. Un adult ho pot activar al tauler de control. Mart el puc calcular jo:",
 "probes_no_net": "No he pogut saber on són les sondes ara mateix – potser no hi ha internet. Torna-ho a provar més tard.",
 "probes_source": "Les distàncies les calcula Horizons de la NASA/JPL.",
 "probes_more": "N'hi ha més – pregunta'm per Juice, Psyche, la sonda solar Parker o el telescopi James Webb.",
 "probe_where": "{probe} és a {dist} de la Terra – els seus senyals de ràdio triguen {light} a arribar fins aquí.",
 "probe_mars": "Mart és ara a {dist} de la Terra. Allà hi circulen els robots Perseverance i Curiosity, i els seus senyals de ràdio triguen {light} a arribar fins aquí.",
 "probe_voyager_1_what": "La Voyager 1 es va llançar el 1977. És la cosa més llunyana que mai ha fet l'ésser humà, i ha sortit de la bombolla del Sol.",
 "probe_voyager_2_what": "La Voyager 2 també es va llançar el 1977. És l'única sonda que ha visitat Urà i Neptú.",
 "probe_new_horizons_what": "New Horizons va passar per Plutó el 2015 i en va fer les primeres fotos de prop.",
 "probe_europa_clipper_what": "Europa Clipper es va llançar el 2024. Va cap a Europa, una lluna de Júpiter que té un oceà sota el gel.",
 "probe_juice_what": "Juice és la sonda europea cap a les llunes gelades de Júpiter. Es va llançar el 2023.",
 "probe_psyche_what": "Psyche va cap a un asteroide que potser és de metall. Es va llançar el 2023.",
 "probe_parker_what": "La sonda solar Parker passa més a prop del Sol que res abans – i més de pressa que res que hagi fet l'ésser humà.",
 "probe_jwst_what": "El telescopi espacial James Webb mira les primeres galàxies i planetes al voltant d'altres estrelles. Es va llançar el 2021.",
 "probe_name_voyager_1": "La Voyager 1",
 "probe_name_voyager_2": "La Voyager 2",
 "probe_name_new_horizons": "New Horizons",
 "probe_name_europa_clipper": "Europa Clipper",
 "probe_name_juice": "Juice",
 "probe_name_psyche": "Psyche",
 "probe_name_parker": "La sonda solar Parker",
 "probe_name_jwst": "El telescopi James Webb",
 "dist_billion": "{n} mil milions de quilòmetres",
 "dist_million": "{n} milions de quilòmetres",
 "decimal_sep": ",",
 "dur_seconds": "{n} segons"
})
F.update({"q_launches.voc": ["llançament de coet", "llançaments", "pròxim llançament", "aterratges", "passeig espacial", "notícies de l'espai"], "q_people.voc": ["qui és a l'espai", "qui és a l'estació espacial", "quantes persones hi ha a l'espai"], "q_live.voc": ["nasa tv", "nasa en directe", "en directe des de l'espai"], "q_probes.voc": ["sondes espacials", "sondes", "voyager", "new horizons", "europa clipper", "sonda solar parker", "james webb", "a quina distància és mart", "perseverance", "curiosity", "astromòbil de mart"], "probe_voyager_1.voc": ["voyager 1", "voyager u"], "probe_voyager_2.voc": ["voyager 2", "voyager dos"], "probe_new_horizons.voc": ["new horizons"], "probe_europa_clipper.voc": ["europa clipper"], "probe_juice.voc": ["juice"], "probe_psyche.voc": ["psyche"], "probe_parker.voc": ["parker"], "probe_jwst.voc": ["james webb", "telescopi webb", "jwst"], "probe_mars.voc": ["perseverance", "curiosity", "astromòbil de mart", "a quina distància és mart", "que lluny és mart"], "launches.intent": ["quan és el pròxim llançament de coet", "què passa a l'espai", "explica'm llançaments de coets", "hi ha passeigs espacials"], "people.intent": ["qui és a l'espai ara", "qui és a l'estació espacial", "quantes persones hi ha a l'espai"], "live.intent": ["què fan a nasa tv", "s'emet alguna cosa en directe des de l'espai", "què emet la nasa"], "probes.intent": ["on és la voyager 1", "on són les sondes espacials", "que lluny és la voyager", "a quina distància és mart"]})
PANEL.update({"space.news": "Llançaments, aterratges i qui és a l'espai", "space.news.hint": "Porta llançaments de coets, aterratges, passeigs espacials, emissions en directe i qui és a l'espai de Launch Library 2 (thespacedevs.com) i els guarda unes hores – no s'envia res sobre aquest dispositiu ni el lloc, i les peticions surten al registre de xarxa. Desactivat al principi.", "space.probes": "Les sondes d'allà fora", "space.probes.hint": "Porta un cop al dia com de lluny són la Voyager i les altres sondes des d'Horizons de la NASA/JPL (ssd.jpl.nasa.gov) – no s'envia res sobre aquest dispositiu ni el lloc, i les peticions surten al registre de xarxa. Desactivat al principi."})

# every sentence of the intent files is also heard as the question itself
for _v, _i in (("q_launches.voc", "launches.intent"), ("q_people.voc", "people.intent"),
               ("q_live.voc", "live.intent"), ("q_probes.voc", "probes.intent")):
    F[_v] = F[_v] + [x for x in F[_i] if x not in F[_v]]
