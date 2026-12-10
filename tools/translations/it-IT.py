"""Italian – machine translated from English, not reviewed (review.json)."""
SKILL = {"name": "Insegnante dello spazio",
         "description": "Il cielo dove sei, con la voce: cosa puoi vedere stasera, l'alba e il tramonto, la fase della Luna e la prossima luna piena, i pianeti, le stelle cadenti e le eclissi – calcolati sul dispositivo per il tuo luogo e la tua ora, senza internet. I testi non sono ancora stati rivisti da un astronomo o da un insegnante di scienze.",
         "examples": ["Cosa posso vedere in cielo stasera?", "A che ora tramonta il sole?", "Quando è la prossima luna piena?",
                      "Posso vedere Giove stasera?", "Quando ci sono le stelle cadenti?", "Quando è la prossima eclissi di Sole?"]}
PANEL = {"space.title": "Insegnante dello spazio",
         "space.intro": "Il cielo dove sei. Chiedi «cosa posso vedere in cielo stasera?», «a che ora tramonta il sole?», «quando c'è la luna piena?», «posso vedere Giove stasera?», «quando ci sono le stelle cadenti?» o «quando è la prossima eclissi?». Tutto viene calcolato su questo dispositivo per il suo luogo e l'ora attuale – niente viene preso da internet. Più avanti arriveranno lezioni sui pianeti, le stelle e l'universo, e una mappa del cielo.",
         "space.not_reviewed": "I testi non sono ancora stati letti da un astronomo o da un insegnante di scienze, e 12 delle 14 lingue sono tradotte automaticamente. È una versione alfa: leggi la guida e dicci se qualcosa non va. Lo store di Emkay la segna come non rivista.",
         "space.place": "Il luogo è la posizione di questo dispositivo (Posizione nelle impostazioni). Senza posizione – o con quella predefinita di OpenVoiceOS, Lawrence in Kansas, che nessuno ha scelto – l'insegnante dice che non sa dove sei, invece di rispondere per il cielo sbagliato. Non viene conservato nulla su dove abiti o guardi."}
TJ = {
 "subject": "Insegnante dello spazio",
 "lessons_later": "Le mie lezioni sullo spazio non sono ancora pronte. Ma puoi già chiedermi cosa c'è in cielo stasera, quando tramonta il sole, quando c'è la luna piena o quando ci sono le stelle cadenti.",
 "title_no_place": "Dove sei?",
 "no_place": "Non so dove sei, quindi non posso calcolare il tuo cielo – il cielo appare diverso da ogni luogo della Terra. Imposta la tua città nel pannello di controllo, in Posizione, e potrò dirtelo.",
 "clock_said": "{hour}:{mm}{ampm}", "clock_said_hour": "{hour}:00{ampm}", "clock_said_low": "{hour}:0{m}{ampm}",
 "clock_written": "{hour}:{mm}{ampm}", "clock_am": "", "clock_pm": "",
 "date_today": "oggi", "date_tomorrow": "domani",
 "date": "{weekday} {day} {month}", "date_said": "{weekday} {day} {month}",
 "date_year": "{weekday} {day} {month} {year}", "date_year_said": "{weekday} {day} {month} {year}",
 "day_ordinals": "",
 "weekday_0": "lunedì", "weekday_1": "martedì", "weekday_2": "mercoledì", "weekday_3": "giovedì",
 "weekday_4": "venerdì", "weekday_5": "sabato", "weekday_6": "domenica",
 "month_1": "gennaio", "month_2": "febbraio", "month_3": "marzo", "month_4": "aprile", "month_5": "maggio", "month_6": "giugno",
 "month_7": "luglio", "month_8": "agosto", "month_9": "settembre", "month_10": "ottobre", "month_11": "novembre",
 "month_12": "dicembre",
 "dur_hour": "{n} ora", "dur_hours": "{n} ore", "dur_minute": "{n} minuto", "dur_minutes": "{n} minuti",
 "dir_n": "a nord", "dir_ne": "a nord-est", "dir_e": "a est", "dir_se": "a sud-est", "dir_s": "a sud",
 "dir_sw": "a sud-ovest", "dir_w": "a ovest", "dir_nw": "a nord-ovest",
 "height_low": "basso", "height_mid": "a metà altezza", "height_high": "alto",
 "at_dusk": "quando fa buio", "at_now": "proprio adesso",
 "name_mercury": "Mercurio", "name_venus": "Venere", "name_mars": "Marte", "name_jupiter": "Giove",
 "name_saturn": "Saturno", "name_uranus": "Urano", "name_neptune": "Nettuno", "name_earth": "la Terra",
 "title_sun": "Il Sole",
 "sun_set": "Il sole tramonta alle {time} {day}.",
 "sun_set_past": "Il sole è tramontato alle {time} oggi.",
 "sun_set_next": "Domani tramonta alle {time}.",
 "sun_rise": "Il sole sorge alle {time} {day}.",
 "sun_length_short": "Quindi la giornata dura {length}.",
 "sun_length": "La giornata dura {length} {day}.",
 "sun_times": "Il sole sorge alle {rise} e tramonta alle {set}.",
 "sun_up_all": "Il sole non tramonta per niente {day} – qui c'è il sole di mezzanotte.",
 "sun_down_all": "Il sole non sorge per niente {day} – qui c'è la notte polare.",
 "solstice_winter": "E presto le giornate ricominciano ad allungarsi: il giorno più corto dell'anno è {date}.",
 "solstice_summer": "E presto le giornate ricominciano ad accorciarsi: il giorno più lungo dell'anno è {date}.",
 "title_moon": "La Luna",
 "moon_label": "{lit} % illuminata",
 "moon_is_new": "È luna nuova: la Luna sta tra noi e il Sole, quindi il lato rivolto verso di noi è buio.",
 "moon_is_waxing_crescent": "La Luna è una falce sottile che cresce – il {lit} per cento è illuminato.",
 "moon_is_first_quarter": "La Luna è al primo quarto: metà è illuminata, e sta crescendo.",
 "moon_is_waxing_gibbous": "La Luna cresce ed è quasi piena – il {lit} per cento è illuminato.",
 "moon_is_full": "È luna piena – tutta la faccia della Luna è illuminata.",
 "moon_is_waning_gibbous": "La Luna è appena stata piena e sta diventando più piccola – il {lit} per cento è illuminato.",
 "moon_is_last_quarter": "La Luna è all'ultimo quarto: metà è illuminata, e sta calando.",
 "moon_is_waning_crescent": "La Luna è una falce sottile che sta diventando più piccola – il {lit} per cento è illuminato.",
 "moon_up_until": "È in cielo {at_start}, {dir}, finché tramonta alle {set}.",
 "moon_up_all": "È in cielo {at_start}, {dir}, e resta su tutta la notte.",
 "moon_rises": "Sorge {dir} alle {rise}.",
 "moon_not_up": "Non è in cielo mentre è buio stanotte.",
 "full_next": "La prossima luna piena è {day} alle {time}.",
 "full_next_night": "La prossima luna piena è nella notte di {day}, alle {time}.",
 "full_was": "Adesso è luna piena – la Luna è stata più piena {day} alle {time}.",
 "full_after": "La successiva è {day} alle {time}.",
 "full_after_night": "La successiva è nella notte di {day}, alle {time}.",
 "new_next": "La prossima luna nuova è {day} alle {time}. Allora la Luna non si vede proprio.",
 "new_next_night": "La prossima luna nuova è nella notte di {day}, alle {time}. Allora la Luna non si vede proprio.",
 "title_planets": "I pianeti",
 "planets_intro": "Pianeti che puoi vedere stanotte a occhio nudo:",
 "planets_intro_one": "Un pianeta che puoi vedere stanotte a occhio nudo:",
 "planets_none": "Nessuno dei pianeti luminosi è in cielo mentre è buio stanotte.",
 "planet_all": "{Planet} si vede tutta la notte: {dir} {at_start}, e nel punto più alto {best_dir} verso le {best}.",
 "planet_evening_all": "{Planet} è {height} {dir} {at_start} e resta su tutta la notte.",
 "planet_evening": "{Planet} è {height} {dir} {at_start}, fino alle {last} circa.",
 "planet_rises": "{Planet} sorge {dir} verso le {first} ed è nel punto più alto {best_dir} verso le {best}.",
 "planet_morning": "{Planet} si vede solo tardi nella notte: {dir} dalle {first} circa finché fa giorno.",
 "planet_middle": "{Planet} si vede dalle {first} circa alle {last}, nel punto più alto {best_dir}.",
 "note_venus": "È il puntino più luminoso del cielo dopo la Luna.",
 "note_jupiter": "È molto luminoso e non brilla a intermittenza come le stelle.",
 "note_mars": "Sembra un po' rossiccio.",
 "note_saturn": "Sembra giallastro – con un telescopio si vedono i suoi anelli.",
 "note_mercury": "È basso nel crepuscolo ed è difficile da trovare.",
 "planet_not_sun": "Non puoi vedere {planet} stanotte – adesso è troppo vicino al Sole nel cielo e si perde nella sua luce.",
 "planet_not_day": "Non puoi vedere {planet} stanotte – è in cielo solo quando è giorno.",
 "planet_faint": "{Planet} è troppo debole per vederlo a occhio nudo. Ti serve un binocolo o un telescopio – e sapere esattamente dove guardare.",
 "planet_earth": "Guarda in basso – ci stai sopra!",
 "clouds": "Se il cielo è sereno, s'intende – le nuvole non le posso vedere.",
 "title_tonight": "Il cielo stasera",
 "tonight_sun_sets": "Il sole tramonta alle {set}, e dalle {dark} circa è abbastanza buio per vedere i pianeti.",
 "tonight_sun_was": "Il sole è tramontato alle {set}, e dalle {dark} circa è abbastanza buio per vedere i pianeti.",
 "tonight_dark_now": "Adesso è buio, e resterà buio fino alle {end} circa.",
 "tonight_not_dark": "Stanotte qui non fa davvero buio – la notte d'estate è troppo chiara per vedere i pianeti.",
 "tonight_meteors_peak": "E stanotte è la notte migliore per le {shower}: stelle cadenti! Le più numerose arrivano tardi la sera e dopo mezzanotte.",
 "tonight_meteors_soon": "E tieni d'occhio le stelle cadenti: le {shower} sono al massimo nella notte di {night}.",
 "title_meteors": "Stelle cadenti",
 "night_date": "eve",
 "shower_quadrantids": "Quadrantidi", "shower_lyrids": "Liridi", "shower_eta_aquariids": "Eta Aquaridi",
 "shower_perseids": "Perseidi", "shower_orionids": "Orionidi", "shower_leonids": "Leonidi",
 "shower_geminids": "Geminidi", "shower_ursids": "Ursidi",
 "meteors_tonight": "Stanotte è la notte migliore per le {shower}!",
 "meteors_active": "Le {shower} sono in corso, e sono al massimo nella notte di {night}.",
 "meteors_next": "Il prossimo grande sciame di stelle cadenti sono le {shower}, al massimo nella notte di {night}.",
 "meteors_named": "Le {shower} sono al massimo nella notte di {night}.",
 "meteors_rate": "Sotto un cielo davvero buio, lontano dalle luci della città, se ne possono vedere al massimo circa {n} all'ora. Vicino a una città se ne vedono meno.",
 "meteors_evening": "Guarda fin dalla sera – le più numerose arrivano dopo mezzanotte.",
 "meteors_late": "Le più numerose arrivano tardi nella notte, dopo mezzanotte.",
 "meteors_south": "Da qui sono basse nel cielo, quindi se ne vedono meno che più a sud.",
 "meteors_moon_bright": "Quella notte la Luna è luminosa, quindi ne vedrai meno.",
 "meteors_moon_dark": "Quella notte la Luna è piccola o tramontata – bene per le stelle cadenti.",
 "meteors_what": "Le stelle cadenti sono minuscoli granelli di polvere delle comete che bruciano molto in alto nell'aria.",
 "title_eclipse": "Eclissi",
 "eclipse_moon_partial": "La prossima eclissi di Luna che si può vedere da qui è {day}: verso le {time} l'ombra della Terra copre una parte della Luna.",
 "eclipse_moon_total": "La prossima eclissi di Luna che si può vedere da qui è {day}: verso le {time} l'ombra della Terra copre tutta la Luna, che diventa di un rosso rame scuro.",
 "eclipse_moon_safe": "Un'eclissi di Luna si può guardare a occhio nudo – è del tutto sicuro.",
 "eclipse_moon_none": "Nei prossimi {years} anni non c'è nessuna eclissi di Luna da vedere da qui.",
 "eclipse_sun_partial": "La prossima eclissi di Sole che si può vedere da qui è {day}: verso le {time} la Luna copre circa il {pct} per cento del Sole.",
 "eclipse_sun_annular": "La prossima eclissi di Sole che si può vedere da qui è {day}: verso le {time} la Luna copre il Sole, tranne un sottile anello di luce.",
 "eclipse_sun_total": "La prossima eclissi di Sole che si può vedere da qui è {day}: verso le {time} la Luna copre tutto il Sole, e per qualche minuto il giorno diventa notte.",
 "eclipse_sun_safe": "Non guardare mai direttamente il Sole – nemmeno con gli occhiali da sole. Usa veri occhiali per eclissi, oppure costruisci una camera oscura con una scatola.",
 "eclipse_sun_none": "Nei prossimi {years} anni non c'è nessuna eclissi di Sole da vedere da qui.",
 "clock_hours": "24",
}
F = {
 "subject.voc": ["lo spazio", "spazio", "insegnante dello spazio", "astronomia", "il cielo", "l'universo", "i pianeti"],
 "q_tonight.voc": ["cielo di stasera", "cosa posso vedere in cielo stasera", "cosa c'è in cielo stasera", "il cielo stasera", "il cielo notturno",
                   "cosa posso vedere in cielo", "cosa c'è in cielo adesso"],
 "q_sunset.voc": ["tramonto", "tramonta il sole", "il sole tramonta", "fa buio"],
 "q_sunrise.voc": ["alba", "sorge il sole", "il sole sorge", "fa giorno"],
 "q_daylength.voc": ["quanto dura la giornata", "durata del giorno", "quante ore di luce"],
 "q_moon_phase.voc": ["fase della luna", "fase lunare", "in che fase è la luna", "com'è la luna", "la luna cresce", "la luna cala"],
 "q_moon.voc": ["c'è la luna", "dov'è la luna", "quando sorge la luna", "posso vedere la luna", "la luna stasera"],
 "q_full_moon.voc": ["luna piena"],
 "q_new_moon.voc": ["luna nuova"],
 "q_planets.voc": ["quali pianeti posso vedere", "pianeti stasera", "quali pianeti ci sono in cielo", "pianeti in cielo"],
 "q_see.voc": ["posso vedere", "dov'è", "dove posso vedere", "quando posso vedere"],
 "q_meteors.voc": ["stella cadente", "stelle cadenti", "sciame meteorico", "pioggia di stelle", "meteore", "geminidi",
                   "perseidi", "quadrantidi", "liridi", "orionidi", "leonidi", "ursidi", "lacrime di san lorenzo"],
 "q_eclipse.voc": ["eclissi"],
 "q_eclipse_sun.voc": ["eclissi di sole", "eclissi solare"],
 "q_eclipse_moon.voc": ["eclissi di luna", "eclissi lunare", "luna di sangue"],
 "day_today.voc": ["oggi", "stasera"],
 "day_tomorrow.voc": ["domani"],
 "name_mercury.voc": ["mercurio"], "name_venus.voc": ["venere"], "name_mars.voc": ["marte"], "name_jupiter.voc": ["giove"],
 "name_saturn.voc": ["saturno"], "name_uranus.voc": ["urano"], "name_neptune.voc": ["nettuno"], "name_earth.voc": ["la terra"],
 "shower_quadrantids.voc": ["quadrantidi"], "shower_lyrids.voc": ["liridi"], "shower_eta_aquariids.voc": ["eta aquaridi"],
 "shower_perseids.voc": ["perseidi", "lacrime di san lorenzo"], "shower_orionids.voc": ["orionidi"], "shower_leonids.voc": ["leonidi"],
 "shower_geminids.voc": ["geminidi"], "shower_ursids.voc": ["ursidi"],
 "tonight.intent": ["cosa posso vedere in cielo stasera", "cosa c'è in cielo stasera", "parlami del cielo di stasera",
                    "cosa posso vedere nel cielo notturno", "cosa c'è in cielo adesso"],
 "sun.intent": ["a che ora tramonta il sole", "a che ora sorge il sole", "quando è il tramonto", "quando è l'alba",
                "a che ora tramonta il sole domani", "quanto dura la giornata oggi", "quando fa buio"],
 "moon.intent": ["in che fase è la luna", "quando c'è la luna piena", "quando è la prossima luna piena", "quando c'è la luna nuova",
                 "dov'è la luna", "quando sorge la luna", "stasera c'è la luna piena"],
 "planets.intent": ["quali pianeti posso vedere stasera", "quali pianeti ci sono in cielo",
                    "posso vedere (giove|venere|marte|saturno|mercurio) stasera", "dov'è (giove|venere|marte|saturno|mercurio)"],
 "meteors.intent": ["quando ci sono le stelle cadenti", "quando è il prossimo sciame meteorico", "ci sono stelle cadenti stanotte",
                    "quando ci sono le (geminidi|perseidi|quadrantidi|liridi|orionidi|leonidi)"],
 "eclipse.intent": ["quando è la prossima eclissi", "quando è la prossima eclissi di sole", "quando è la prossima eclissi di luna",
                    "quando posso vedere un'eclissi", "quando c'è la luna di sangue"],
}


# Milestone 2: the star map – machine translated from English, not reviewed
TJ.update({
 "title_map": "Mappa del cielo",
 "map_n": "N",
 "map_e": "E",
 "map_s": "S",
 "map_w": "O",
 "name_star_polaris": "la Stella Polare",
 "map_intro_now": "Ecco il cielo sopra {place} in questo momento, alle {time}. Il centro della mappa è proprio sopra di te, e il bordo è l'orizzonte.",
 "map_intro_later": "Ecco il cielo sopra {place} stasera alle {time}, quando è buio. Il centro della mappa è proprio sopra di te, e il bordo è l'orizzonte.",
 "map_hold": "Tieni lo schermo sopra la testa con il lato in alto verso nord – così la mappa corrisponde al cielo.",
 "map_planet": "{Planet} è il puntino luminoso, {height} {dir}.",
 "map_figure": "Cerca {con}, {height} {dir}.",
 "qa_offer_map": "Vuoi vederlo sulla mappa del cielo?",
 "planet_in": "In questo momento {planet} si trova nella costellazione: {con}.",
 "con_UMa": "l'Orsa Maggiore",
 "con_UMi": "l'Orsa Minore",
 "con_Cas": "Cassiopea",
 "con_Cep": "Cefeo",
 "con_Ori": "Orione",
 "con_Cyg": "il Cigno",
 "con_Lyr": "la Lira",
 "con_Aql": "l'Aquila",
 "con_Leo": "il Leone",
 "con_Tau": "il Toro",
 "con_Gem": "i Gemelli",
 "con_CMa": "il Cane Maggiore",
 "con_CMi": "il Cane Minore",
 "con_Sco": "lo Scorpione",
 "con_Boo": "il Boote",
 "con_CrB": "la Corona Boreale",
 "con_Per": "Perseo",
 "con_And": "Andromeda",
 "con_Peg": "Pegaso",
 "con_Aur": "l'Auriga",
 "con_Sgr": "il Sagittario",
 "con_Vir": "la Vergine",
 "con_Lib": "la Bilancia",
 "con_Cnc": "il Cancro",
 "con_Ari": "l'Ariete",
 "con_Psc": "i Pesci",
 "con_Aqr": "l'Acquario",
 "con_Cap": "il Capricorno",
 "con_Cru": "la Croce del Sud",
 "con_Cen": "il Centauro",
 "con_Oph": "l'Ofiuco",
 "con_Cet": "la Balena"
})
F.update({
 "q_map.voc": [
  "mappa del cielo",
  "quali costellazioni posso vedere",
  "costellazioni stasera",
  "mostrami le stelle",
  "mostrami il cielo"
 ],
 "map.intent": [
  "mostrami la mappa del cielo",
  "mostrami le stelle",
  "mostrami il cielo",
  "quali costellazioni posso vedere stasera",
  "apri la mappa del cielo"
 ]
})


# Milestone 3: the lessons – machine translated from English, not reviewed
TJ.pop("lessons_later", None)
TJ.update({
 "progress_none": "Non abbiamo ancora visto niente sullo spazio, {name}.",
 "progress_talked": "{name} e io abbiamo visto {topics}.",
 "topic_unknown": "Questo argomento non lo conosco ancora. Posso insegnarti {topics}.",
 "questions_intro": "Adesso qualche domandina.",
 "chose_right": "Sì, giusto!",
 "chose_other": "Non proprio – funziona così.",
 "topic_day_night": "il giorno e la notte",
 "talk_day_night_1": "Ogni mattina sembra che il sole sorga, e ogni sera sembra che tramonti.",
 "talk_day_night_2": "Ma il sole non gira intorno a noi. È la Terra che gira – come una grande trottola lenta.",
 "talk_day_night_3": "Quando il tuo lato della Terra si gira verso il sole, è giorno. Quando si gira dall'altra parte, è notte.",
 "q_who_moves": "Il sole gira intorno alla Terra ogni giorno, o è la Terra che gira? È {first} o {second}?",
 "opt_earth_spins": "la Terra gira",
 "opt_sun_moves": "il sole gira intorno",
 "step_why_who_moves": "La Terra gira. Non lo sentiamo perché giriamo con lei – come su un treno che va piano non ti accorgi che si muove.",
 "q_one_turn": "Quanto ci mette la Terra a fare un giro su se stessa: {first} o {second}?",
 "opt_one_day": "un giorno",
 "opt_one_year": "un anno",
 "step_why_one_turn": "Un giro dura un giorno – 24 ore. Un anno è il tempo che ci mette la Terra a fare tutto il giro intorno al sole.",
 "hint_day_night": "Pensa a cosa succede da una mattina alla successiva.",
 "close_day_night_1": "Quindi il sole sta fermo, e siamo noi che giriamo – sempre, anche mentre dormi.",
 "topic_moon_phases": "le fasi della Luna",
 "talk_moon_phases_1": "La Luna non brilla da sola. È una grande palla di roccia grigia illuminata dal sole.",
 "talk_moon_phases_2": "La Luna gira intorno alla Terra. Lungo la strada vediamo più o meno del suo lato illuminato.",
 "talk_moon_phases_3": "Per questo la Luna cresce da una falce sottile fino alla luna piena, e poi torna a calare.",
 "q_moon_light": "Da dove viene la luce della Luna: {first} o {second}?",
 "opt_from_sun": "dal sole",
 "opt_own_light": "la sua luce",
 "step_why_moon_light": "È luce del sole. La Luna è come un grande specchio grigio e polveroso che ci rimanda un po' di luce del sole.",
 "q_full_to_full": "Quanto tempo passa da una luna piena alla successiva: {first} o {second}?",
 "opt_about_month": "circa un mese",
 "opt_one_week": "una settimana",
 "step_why_full_to_full": "Circa un mese – 29 giorni e mezzo. I mesi vengono proprio dalla Luna.",
 "hint_moon_phases": "I mesi hanno a che fare con la Luna.",
 "close_moon_phases_1": "Chiedimi stasera com'è la Luna e ti dirò in che fase è.",
 "topic_planets_order": "i pianeti",
 "talk_planets_order_1": "Otto pianeti girano intorno al sole. Eccoli, a partire dal più vicino:",
 "talk_planets_order_2": "Mercurio, Venere, la Terra, Marte – e poi i grandi: Giove, Saturno, Urano e Nettuno.",
 "talk_planets_order_3": "I primi quattro sono piccoli e di roccia. Gli ultimi quattro sono giganti di gas e ghiaccio.",
 "q_closest_planet": "Quale pianeta è più vicino al sole: {first} o {second}?",
 "step_why_closest_planet": "Mercurio è il più vicino. Fa il giro del sole in soli 88 giorni. Nettuno è il più lontano e ci mette 165 anni.",
 "q_our_planet": "Su quale pianeta viviamo: {first} o {second}?",
 "step_why_our_planet": "Viviamo sulla Terra, il terzo pianeta dal sole – né troppo caldo né troppo freddo, con acqua e aria.",
 "hint_planets_order": "Mercurio, Venere, la Terra, Marte …",
 "close_planets_order_1": "Sai dirli tu? Mercurio, Venere, la Terra, Marte, Giove, Saturno, Urano, Nettuno.",
 "topic_stars_suns": "le stelle",
 "talk_stars_suns_1": "Le stelle sono soli – come il nostro sole, ma così lontane che sembrano puntini.",
 "talk_stars_suns_2": "Alcune sono molto più grandi del sole, altre più piccole. La loro luce ha viaggiato per molti anni per arrivare ai tuoi occhi.",
 "talk_stars_suns_3": "A nord c'è una stella che resta nello stesso posto tutta la notte: la stella Polare. L'Orsa Maggiore la indica.",
 "q_what_star": "Che cos'è una stella: {first} o {second}?",
 "opt_far_sun": "un sole lontanissimo",
 "opt_small_lamp": "una lucina nel cielo",
 "step_why_what_star": "Una stella è un sole lontanissimo. La stella più vicina dopo il sole è così lontana che la sua luce ci mette quattro anni ad arrivare.",
 "q_north_star": "La stella Polare si muove nel cielo durante la notte: {first} o {second}?",
 "opt_stays": "resta ferma",
 "opt_moves": "si muove",
 "step_why_north_star": "Resta ferma. È proprio sopra il polo nord della Terra, quindi tutto il cielo sembra girarle intorno.",
 "hint_stars_suns": "Il nostro sole è una di loro.",
 "close_stars_suns_1": "In una sera serena, cerca il Grande Carro – e segui le sue due stelle davanti verso l'alto fino alla Polare.",
 "topic_solar_system": "il sistema solare",
 "talk_solar_system_1": "Il sistema solare è il sole e tutto quello che gli gira intorno: otto pianeti, le loro lune e tantissime cose più piccole.",
 "talk_solar_system_2": "I quattro pianeti interni sono di roccia. Giove, Saturno, Urano e Nettuno sono giganti di gas e ghiaccio, e tutti e quattro hanno degli anelli.",
 "talk_solar_system_3": "Tra Marte e Giove ci sono tantissimi sassi chiamati asteroidi. E lontanissimo ci sono le comete: palle di ghiaccio e polvere.",
 "talk_solar_system_4": "Quando una cometa si avvicina al sole, il ghiaccio si scalda e le spunta una lunga coda luminosa.",
 "q_jupiter_made": "Di che cosa è fatto soprattutto Giove: di {first} o di {second}?",
 "opt_gas": "gas",
 "opt_rock": "roccia",
 "step_why_jupiter_made": "Soprattutto di gas – idrogeno ed elio, come il sole. Non puoi stare in piedi su Giove: non c'è niente su cui stare.",
 "q_comet_tail": "Di che cosa è fatta la coda di una cometa: di {first} o di {second}?",
 "opt_ice_dust": "ghiaccio e polvere",
 "opt_fire": "fuoco",
 "step_why_comet_tail": "Di ghiaccio e polvere che il sole scalda finché escono fuori. La coda punta sempre dalla parte opposta al sole.",
 "hint_solar_system": "Pensa ai pianeti giganti e al freddo laggiù.",
 "close_solar_system_1": "Prova «quale pianeta?» – ti do un indizio e tu indovini il pianeta.",
 "topic_seasons": "le stagioni",
 "talk_seasons_1": "La Terra è un po' inclinata – come una trottola che pende da una parte.",
 "talk_seasons_2": "D'estate la nostra metà della Terra è inclinata verso il sole. Il sole sale alto, le giornate sono lunghe e fa caldo.",
 "talk_seasons_3": "D'inverno la nostra metà è inclinata dall'altra parte. Il sole sta basso, e le giornate sono corte e fredde.",
 "q_why_summer": "Perché è estate: {first} o {second}?",
 "opt_tilt": "la Terra è inclinata verso il sole",
 "opt_closer": "la Terra è più vicina al sole",
 "step_why_why_summer": "Perché la Terra è inclinata. Anzi, la Terra è un po' più vicina al sole a gennaio che a luglio.",
 "q_south_summer": "In Australia è estate quando da noi è inverno: {first} o {second}?",
 "opt_true": "sì",
 "opt_false": "no",
 "step_why_south_summer": "Sì! Quando la nostra metà è inclinata lontano dal sole, la metà sud è inclinata verso di lui. In Australia Natale è d'estate.",
 "hint_seasons": "Pensa a come è inclinata la Terra.",
 "close_seasons_1": "Il giorno più corto dell'anno è intorno al 21 dicembre, e il più lungo intorno al 21 giugno.",
 "topic_eclipses": "le eclissi",
 "talk_eclipses_1": "A volte il sole, la Terra e la Luna sono proprio in fila. Allora c'è un'eclissi.",
 "talk_eclipses_2": "In un'eclissi di Luna, l'ombra della Terra cade sulla Luna, che può diventare rosso scuro.",
 "talk_eclipses_3": "In un'eclissi di sole, la Luna passa davanti al sole e lo copre – un po' o del tutto.",
 "q_lunar_when": "Quando ci può essere un'eclissi di Luna: con la {first} o con la {second}?",
 "opt_full_moon": "luna piena",
 "opt_new_moon": "luna nuova",
 "step_why_lunar_when": "Con la luna piena – allora la Terra è tra il sole e la Luna, e la sua ombra può raggiungere la Luna. Un'eclissi di sole avviene con la luna nuova.",
 "q_solar_look": "Come si può guardare un'eclissi di sole: con {first} o con {second}?",
 "opt_eclipse_glasses": "veri occhiali per eclissi",
 "opt_sunglasses": "occhiali da sole",
 "step_why_solar_look": "Solo con veri occhiali per eclissi o con una camera stenopeica. Gli occhiali da sole non proteggono gli occhi – non guardare mai direttamente il sole.",
 "hint_eclipses": "Dove deve stare la Terra perché la sua ombra arrivi alla Luna?",
 "close_eclipses_1": "Chiedimi «quando è la prossima eclissi?» e ti racconto la prossima visibile da qui.",
 "topic_shooting_stars": "le stelle cadenti",
 "talk_shooting_stars_1": "Una stella cadente non è una stella. È un granellino di polvere dallo spazio, spesso non più grande di un granello di sabbia.",
 "talk_shooting_stars_2": "Entra nell'aria così veloce che si arroventa e brucia, altissimo sopra di noi.",
 "talk_shooting_stars_3": "Quando la Terra attraversa la scia di polvere di una cometa, ne arrivano tante insieme: uno sciame di stelle cadenti.",
 "q_are_stars": "Una stella cadente è una stella: {first} o {second}?",
 "opt_dust": "no, un granellino di polvere",
 "opt_real_stars": "sì, una stella vera",
 "step_why_are_stars": "È un granellino di polvere. Una stella vera è un sole, molto più grande della Terra – non può cadere.",
 "q_how_high": "A che altezza brucia una stella cadente: {first} o {second}?",
 "opt_about_100_km": "a circa 100 chilometri",
 "opt_in_the_garden": "giù in giardino",
 "step_why_how_high": "A circa 100 chilometri – molto più in alto di dove volano gli aerei. Non arrivano quasi mai a terra.",
 "hint_shooting_stars": "Pensa a quanto è piccolina.",
 "close_shooting_stars_1": "Chiedimi «quando ci sono le stelle cadenti?» e ti racconto il prossimo grande sciame.",
 "topic_constellations": "le costellazioni",
 "talk_constellations_1": "Tanto tempo fa, la gente vedeva figure nelle stelle: un orso, un cacciatore, un cigno. Le chiamiamo costellazioni.",
 "talk_constellations_2": "Oggi sono 88, e coprono tutto il cielo come i pezzi di un puzzle.",
 "talk_constellations_3": "Le sette stelle luminose dell'Orsa Maggiore le chiamiamo il Grande Carro.",
 "talk_constellations_4": "Le stelle di una costellazione sembrano solo vicine. Quasi tutte sono lontanissime l'una dall'altra.",
 "q_close_together": "Le stelle di una costellazione sono vicine tra loro: {first} o {second}?",
 "opt_far_apart": "no, lontanissime",
 "opt_close": "sì, vicine",
 "step_why_close_together": "Sono lontanissime tra loro. Sembrano vicine solo perché le vediamo nella stessa direzione.",
 "q_find_north": "Come si trova la stella Polare: con {first} o con {second}?",
 "opt_pointer_stars": "le due stelle davanti del Grande Carro",
 "opt_brightest_star": "la stella più luminosa del cielo",
 "step_why_find_north": "Segui verso l'alto le due stelle davanti del Grande Carro. La Polare non è la stella più luminosa – ma sta ferma.",
 "hint_constellations": "Il Grande Carro ti può aiutare.",
 "close_constellations_1": "Di' «mostrami la mappa del cielo» e ti mostro le costellazioni sopra di te stasera.",
 "topic_spaceflight": "i viaggi nello spazio",
 "talk_spaceflight_1": "Per arrivare nello spazio, un razzo deve andare velocissimo – circa 28 000 chilometri all'ora.",
 "talk_spaceflight_2": "La Stazione Spaziale Internazionale gira intorno alla Terra a circa 400 chilometri di altezza, con gli astronauti a bordo.",
 "talk_spaceflight_3": "Nessuno è ancora stato su Marte. Ma dei robot con le ruote, chiamati rover, ci girano sopra e ci mandano foto.",
 "q_mars_drivers": "Chi gira su Marte: {first} o {second}?",
 "opt_robots": "dei robot",
 "opt_astronauts": "degli astronauti",
 "step_why_mars_drivers": "Dei robot. Le persone hanno camminato sulla Luna, ma mai su Marte – il viaggio durerebbe più di sei mesi.",
 "q_iss_round": "Quanto ci mette la stazione spaziale a fare il giro della Terra: {first} o {second}?",
 "opt_ninety_minutes": "circa un'ora e mezza",
 "step_why_iss_round": "Circa un'ora e mezza. Gli astronauti vedono il sole sorgere e tramontare 16 volte al giorno.",
 "hint_spaceflight": "La stazione spaziale va molto, molto veloce.",
 "close_spaceflight_1": "Magari un giorno qualcuno della tua classe andrà su Marte.",
 "topic_how_big": "quanto grande e quanto lontano",
 "talk_how_big_1": "Lo spazio è così grande che è difficile immaginarlo. Proviamo con qualche indovinello.",
 "talk_how_big_2": "Io faccio una domanda e tu scegli una di tre risposte.",
 "q_earths_in_sun": "Quante Terre potrebbero stare dentro il sole: {first}, {second} o {third}?",
 "opt_a_thousand": "mille",
 "opt_a_million": "un milione",
 "opt_a_billion": "un miliardo",
 "step_why_earths_in_sun": "Circa un milione – per la precisione 1,3 milioni. Il sole è largo {sun_wide} volte la Terra.",
 "hint_earths_in_sun": "Il sole è largo più di cento volte la Terra.",
 "q_jupiter_earths": "Quante Terre si potrebbero mettere in fila da un lato all'altro di Giove: {first}, {second} o {third}?",
 "opt_two": "due",
 "opt_eleven": "undici",
 "opt_a_hundred": "cento",
 "step_why_jupiter_earths": "Circa {jupiter_wide}. Giove è il pianeta più grande – tutti gli altri pianeti ci starebbero dentro.",
 "hint_jupiter_earths": "Giove è grande, ma molto più piccolo del sole.",
 "q_walk_moon": "Se potessi camminare fino alla Luna senza fermarti, quanto ci metteresti: {first}, {second} o {third}?",
 "opt_nine_days": "nove giorni",
 "opt_nine_years": "nove anni",
 "opt_nine_hundred_years": "novecento anni",
 "step_why_walk_moon": "Circa {walk_years} anni, giorno e notte. La Luna è a 384 000 chilometri.",
 "hint_walk_moon": "È lontanissima – ma non quanto il sole.",
 "q_light_sun": "Quanto ci mette la luce del sole ad arrivare fino a noi: {first}, {second} o {third}?",
 "opt_eight_seconds": "otto secondi",
 "opt_eight_minutes": "otto minuti",
 "opt_eight_hours": "otto ore",
 "step_why_light_sun": "{sun_minutes} minuti e {sun_seconds} secondi. Quando vedi il sole, lo vedi com'era 8 minuti fa.",
 "hint_light_sun": "La luce è la cosa più veloce che esista, e il sole è a 150 milioni di chilometri.",
 "q_light_moon": "Quanto ci mette la luce della Luna ad arrivare fino a noi: {first}, {second} o {third}?",
 "opt_one_second": "circa un secondo",
 "opt_one_minute": "un minuto",
 "opt_one_hour": "un'ora",
 "step_why_light_moon": "Poco più di un secondo. In quel secondo la luce potrebbe fare sette volte il giro della Terra.",
 "hint_light_moon": "La Luna è molto più vicina del sole.",
 "q_moon_distance": "Quanto è lontana la Luna: {first}, {second} o {third}?",
 "opt_km_384": "384 chilometri",
 "opt_km_384_thousand": "384 mila chilometri",
 "opt_km_384_million": "384 milioni di chilometri",
 "step_why_moon_distance": "Circa 384 mila chilometri. Ci starebbero trenta Terre in fila tra noi e la Luna.",
 "hint_moon_distance": "Gli astronauti ci hanno messo tre giorni ad arrivarci in volo.",
 "q_sun_distance": "Quanto è lontano il sole: {first}, {second} o {third}?",
 "opt_km_150_thousand": "150 mila chilometri",
 "opt_km_150_million": "150 milioni di chilometri",
 "opt_km_150_billion": "150 miliardi di chilometri",
 "step_why_sun_distance": "Circa 150 milioni di chilometri. Un aereo ci metterebbe circa 20 anni ad arrivarci.",
 "hint_sun_distance": "È circa 400 volte più lontano della Luna.",
 "q_mars_age": "Un anno su Marte dura quasi due dei nostri. Se hai {age} anni sulla Terra, quanti ne hai su Marte: {first}, {second} o {third}?",
 "step_why_mars_age": "Circa {answer}. Marte ci mette 687 giorni a fare il giro del sole, quindi lì si compiono meno anni.",
 "hint_mars_age": "Un anno marziano è più lungo, quindi ne hai di meno.",
 "close_how_big_1": "Lo spazio è enorme – e noi ne siamo solo un pezzettino.",
 "topic_which_planet": "quale pianeta",
 "talk_which_planet_1": "Sto pensando a un pianeta. Ti do un indizio e tu indovini quale.",
 "q_planet_red": "Questo pianeta sembra rosso perché il suo suolo è pieno di ruggine. È {first}, {second} o {third}?",
 "step_why_planet_red": "È Marte – il pianeta rosso.",
 "hint_planet_red": "Ci girano sopra dei robot.",
 "q_planet_rings": "Questo pianeta ha grandi anelli luminosi di ghiaccio. È {first}, {second} o {third}?",
 "step_why_planet_rings": "È Saturno. Anche gli altri giganti hanno anelli, ma quelli di Saturno sono di gran lunga i più grandi e luminosi.",
 "hint_planet_rings": "È il secondo pianeta più grande.",
 "q_planet_biggest": "Questo è il pianeta più grande di tutti. È {first}, {second} o {third}?",
 "step_why_planet_biggest": "È Giove – tutti gli altri pianeti ci starebbero dentro.",
 "hint_planet_biggest": "È un gigante gassoso, il quinto dal sole.",
 "q_planet_home": "Questo pianeta ha acqua, aria – e te! È {first}, {second} o {third}?",
 "step_why_planet_home": "È la Terra, naturalmente.",
 "hint_planet_home": "Guarda giù.",
 "q_planet_closest": "Questo pianeta è il più vicino al sole. È {first}, {second} o {third}?",
 "step_why_planet_closest": "È Mercurio – il pianeta più piccolo e il più veloce intorno al sole.",
 "hint_planet_closest": "È il primo della fila.",
 "q_planet_hottest": "Questo è il pianeta più caldo – così caldo da fondere il piombo. È {first}, {second} o {third}?",
 "step_why_planet_hottest": "È Venere. Le sue nuvole spesse trattengono il calore, quindi è ancora più calda di Mercurio.",
 "hint_planet_hottest": "È il pianeta più luminoso del nostro cielo.",
 "q_planet_on_its_side": "Questo pianeta sta sdraiato su un fianco mentre gira intorno al sole. È {first}, {second} o {third}?",
 "step_why_planet_on_its_side": "È Urano – probabilmente qualcosa di grosso lo ha colpito tantissimo tempo fa.",
 "hint_planet_on_its_side": "È un gigante di ghiaccio, il settimo dal sole.",
 "q_planet_farthest": "Questo pianeta è il più lontano dal sole. È {first}, {second} o {third}?",
 "step_why_planet_farthest": "È Nettuno. Ci mette 165 anni a fare un giro del sole.",
 "hint_planet_farthest": "È l'ultimo della fila.",
 "q_planet_backwards": "Questo pianeta gira al contrario, quindi lì il sole sorge a ovest. È {first}, {second} o {third}?",
 "step_why_planet_backwards": "È Venere – e gira così piano che un giorno lì dura più del suo anno.",
 "hint_planet_backwards": "È il nostro vicino, più vicino al sole.",
 "q_planet_volcano": "Questo pianeta ha il vulcano più grande del sistema solare, alto quasi tre volte l'Everest. È {first}, {second} o {third}?",
 "step_why_planet_volcano": "È Marte. Il vulcano si chiama Olympus Mons.",
 "hint_planet_volcano": "È il pianeta rosso.",
 "q_planet_red_spot": "Questo pianeta ha una tempesta più grande di tutta la Terra – un'enorme macchia rossa. È {first}, {second} o {third}?",
 "step_why_planet_red_spot": "È Giove. La Grande Macchia Rossa infuria da centinaia di anni.",
 "hint_planet_red_spot": "È il pianeta più grande.",
 "q_planet_short_year": "Su questo pianeta un anno dura solo 88 giorni. È {first}, {second} o {third}?",
 "step_why_planet_short_year": "È Mercurio – è il più vicino al sole, quindi il suo giro è il più corto.",
 "hint_planet_short_year": "Pensa a quello più vicino al sole.",
 "q_planet_windy": "Questo pianeta ha i venti più forti del sistema solare. È {first}, {second} o {third}?",
 "step_why_planet_windy": "È Nettuno – lì il vento soffia a più di 2000 chilometri all'ora.",
 "hint_planet_windy": "È il pianeta più lontano.",
 "q_planet_would_float": "Questo pianeta è così leggero per la sua grandezza che galleggerebbe in una vasca da bagno gigante. È {first}, {second} o {third}?",
 "step_why_planet_would_float": "È Saturno – è più leggero dell'acqua per la sua grandezza.",
 "hint_planet_would_float": "Ha grandi anelli.",
 "close_which_planet_1": "Bravo, indovinato! Chiedimi «posso vedere Giove stasera?» e magari ne vedrai uno davvero."
})
F.update({
 "topic_day_night.voc": [
  "il giorno e la notte",
  "giorno e notte"
 ],
 "topic_moon_phases.voc": [
  "le fasi della luna",
  "fasi della luna"
 ],
 "topic_planets_order.voc": [
  "i pianeti",
  "pianeti"
 ],
 "topic_stars_suns.voc": [
  "le stelle",
  "stelle"
 ],
 "topic_solar_system.voc": [
  "il sistema solare",
  "sistema solare",
  "comete"
 ],
 "topic_seasons.voc": [
  "le stagioni",
  "stagioni"
 ],
 "topic_eclipses.voc": [
  "le eclissi",
  "eclissi"
 ],
 "topic_shooting_stars.voc": [
  "le stelle cadenti",
  "stelle cadenti"
 ],
 "topic_constellations.voc": [
  "le costellazioni",
  "costellazioni"
 ],
 "topic_spaceflight.voc": [
  "i viaggi nello spazio",
  "razzi",
  "astronauti"
 ],
 "topic_how_big.voc": [
  "quanto grande e quanto lontano",
  "quanto grande",
  "quanto lontano"
 ],
 "topic_which_planet.voc": [
  "quale pianeta",
  "indovina il pianeta"
 ],
 "opt_earth_spins.voc": [
  "la terra gira",
  "la terra"
 ],
 "opt_sun_moves.voc": [
  "il sole gira",
  "il sole"
 ],
 "opt_one_day.voc": [
  "un giorno",
  "giorno"
 ],
 "opt_one_year.voc": [
  "un anno",
  "anno"
 ],
 "opt_from_sun.voc": [
  "dal sole",
  "sole"
 ],
 "opt_own_light.voc": [
  "la sua luce",
  "luce propria"
 ],
 "opt_about_month.voc": [
  "circa un mese",
  "un mese",
  "mese"
 ],
 "opt_one_week.voc": [
  "una settimana",
  "settimana"
 ],
 "opt_far_sun.voc": [
  "un sole lontano",
  "un sole"
 ],
 "opt_small_lamp.voc": [
  "una lucina",
  "lucina"
 ],
 "opt_stays.voc": [
  "resta ferma",
  "ferma"
 ],
 "opt_moves.voc": [
  "si muove"
 ],
 "opt_gas.voc": [
  "gas"
 ],
 "opt_rock.voc": [
  "roccia"
 ],
 "opt_ice_dust.voc": [
  "ghiaccio e polvere",
  "ghiaccio",
  "polvere"
 ],
 "opt_fire.voc": [
  "fuoco"
 ],
 "opt_tilt.voc": [
  "inclinata",
  "pende"
 ],
 "opt_closer.voc": [
  "più vicina al sole",
  "più vicina"
 ],
 "opt_true.voc": [
  "sì",
  "vero"
 ],
 "opt_false.voc": [
  "no",
  "falso"
 ],
 "opt_full_moon.voc": [
  "luna piena"
 ],
 "opt_new_moon.voc": [
  "luna nuova"
 ],
 "opt_eclipse_glasses.voc": [
  "occhiali per eclissi",
  "veri occhiali per eclissi"
 ],
 "opt_sunglasses.voc": [
  "occhiali da sole"
 ],
 "opt_dust.voc": [
  "un granellino di polvere",
  "polvere"
 ],
 "opt_real_stars.voc": [
  "una stella vera",
  "stella vera"
 ],
 "opt_about_100_km.voc": [
  "100 chilometri",
  "cento chilometri"
 ],
 "opt_in_the_garden.voc": [
  "in giardino",
  "giardino"
 ],
 "opt_far_apart.voc": [
  "lontanissime",
  "lontane"
 ],
 "opt_close.voc": [
  "vicine"
 ],
 "opt_pointer_stars.voc": [
  "il grande carro",
  "stelle davanti"
 ],
 "opt_brightest_star.voc": [
  "la stella più luminosa",
  "la più luminosa"
 ],
 "opt_robots.voc": [
  "robot",
  "dei robot",
  "rover"
 ],
 "opt_astronauts.voc": [
  "astronauti",
  "degli astronauti",
  "persone"
 ],
 "opt_ninety_minutes.voc": [
  "un'ora e mezza",
  "novanta minuti",
  "90 minuti"
 ],
 "opt_a_thousand.voc": [
  "mille",
  "1000"
 ],
 "opt_a_million.voc": [
  "un milione",
  "milione"
 ],
 "opt_a_billion.voc": [
  "un miliardo",
  "miliardo"
 ],
 "opt_two.voc": [
  "due",
  "2"
 ],
 "opt_eleven.voc": [
  "undici",
  "11"
 ],
 "opt_a_hundred.voc": [
  "cento",
  "100"
 ],
 "opt_nine_days.voc": [
  "nove giorni",
  "giorni"
 ],
 "opt_nine_years.voc": [
  "nove anni"
 ],
 "opt_nine_hundred_years.voc": [
  "novecento anni",
  "900 anni"
 ],
 "opt_eight_seconds.voc": [
  "otto secondi",
  "secondi"
 ],
 "opt_eight_minutes.voc": [
  "otto minuti",
  "minuti"
 ],
 "opt_eight_hours.voc": [
  "otto ore",
  "ore"
 ],
 "opt_one_second.voc": [
  "un secondo",
  "secondo"
 ],
 "opt_one_minute.voc": [
  "un minuto",
  "minuto"
 ],
 "opt_one_hour.voc": [
  "un'ora",
  "ora"
 ],
 "opt_km_384.voc": [
  "384 chilometri",
  "solo 384"
 ],
 "opt_km_384_thousand.voc": [
  "384 mila",
  "mila"
 ],
 "opt_km_384_million.voc": [
  "384 milioni",
  "milioni"
 ],
 "opt_km_150_thousand.voc": [
  "150 mila",
  "mila"
 ],
 "opt_km_150_million.voc": [
  "150 milioni",
  "milioni"
 ],
 "opt_km_150_billion.voc": [
  "150 miliardi",
  "miliardi"
 ],
 "lesson.intent": [
  "insegnami lo spazio",
  "insegnami l'astronomia",
  "avvia l'insegnante dello spazio",
  "insegnami {topic}",
  "parliamo di {topic}",
  "voglio imparare {topic}",
  "giochiamo a {topic}"
 ],
 "progress.intent": [
  "cosa abbiamo visto con l'insegnante dello spazio",
  "cosa ho imparato sullo spazio"
 ]
})

PANEL["space.intro"] = "Il cielo dove sei. Chiedi «cosa posso vedere in cielo stasera?», «a che ora tramonta il sole?», «quando c'è la luna piena?», «posso vedere Giove stasera?», «quando ci sono le stelle cadenti?» o «quando è la prossima eclissi?». Tutto viene calcolato su questo dispositivo per il suo luogo e l'ora attuale – niente viene preso da internet. Di' «mostrami la mappa del cielo» per vedere il cielo sopra di te, e «insegnami lo spazio» per lezioni e piccoli indovinelli sul giorno e la notte, la Luna, i pianeti, le stelle e quanto è grande tutto."
