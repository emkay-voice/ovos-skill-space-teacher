"""Swedish – machine translated from English, not reviewed (review.json)."""
SKILL = {"name": "Rymdläraren",
         "description": "Himlen där du är, med rösten: vad du kan se i kväll, soluppgång och solnedgång, månens fas och nästa fullmåne, planeterna, stjärnfall och förmörkelser – uträknat på enheten för din plats och tid, utan internet. Texterna är ännu inte granskade av en astronom eller en NO-lärare.",
         "examples": ["Vad kan jag se på himlen i kväll?", "När går solen ner?", "När är det fullmåne?",
                      "Kan jag se Jupiter i kväll?", "När finns det stjärnfall?", "När är nästa solförmörkelse?"]}
PANEL = {"space.title": "Rymdläraren",
         "space.intro": "Himlen där du är. Fråga ”vad kan jag se på himlen i kväll?”, ”när går solen ner?”, ”när är det fullmåne?”, ”kan jag se Jupiter i kväll?”, ”när finns det stjärnfall?” eller ”när är nästa förmörkelse?”. Allt räknas ut på den här enheten för dess plats och tiden just nu – inget hämtas från internet. Lektioner om planeterna, stjärnorna och universum, och en stjärnkarta, kommer senare.",
         "space.not_reviewed": "Texterna har ännu inte lästs igenom av en astronom eller en NO-lärare, och 12 av de 14 språken är maskinöversatta. Det är en alfaversion: läs guiden och säg till om något är fel. Emkay-butiken markerar den som inte granskad.",
         "space.place": "Platsen är enhetens plats (Plats i inställningarna). Utan någon – eller med OpenVoiceOS standard, Lawrence i Kansas, som ingen har valt – säger läraren att den inte vet var du är, i stället för att svara för fel himmel. Inget om var du bor eller tittar sparas."}
TJ = {
 "subject": "Rymdläraren",
 "lessons_later": "Mina lektioner om rymden är inte klara än. Men du kan redan fråga mig vad som finns på himlen i kväll, när solen går ner, när det är fullmåne eller när det finns stjärnfall.",
 "title_no_place": "Var är du?",
 "no_place": "Jag vet inte var du är, så jag kan inte räkna ut din himmel – himlen ser olika ut från varje plats på jorden. Ställ in din ort i kontrollpanelen under Plats, så kan jag berätta.",
 "clock_said": "{hour} {mm}{ampm}", "clock_said_hour": "{hour}{ampm}", "clock_said_low": "{hour} noll {m}{ampm}",
 "clock_written": "{hour}.{mm}{ampm}", "clock_am": "", "clock_pm": "",
 "date_today": "i dag", "date_tomorrow": "i morgon",
 "date": "{weekday} den {day} {month}", "date_said": "{weekday} den {day} {month}",
 "date_year": "{weekday} den {day} {month} {year}", "date_year_said": "{weekday} den {day} {month} {year}",
 "day_ordinals": "",
 "weekday_0": "måndag", "weekday_1": "tisdag", "weekday_2": "onsdag", "weekday_3": "torsdag",
 "weekday_4": "fredag", "weekday_5": "lördag", "weekday_6": "söndag",
 "month_1": "januari", "month_2": "februari", "month_3": "mars", "month_4": "april", "month_5": "maj", "month_6": "juni",
 "month_7": "juli", "month_8": "augusti", "month_9": "september", "month_10": "oktober", "month_11": "november",
 "month_12": "december",
 "dur_hour": "{n} timme", "dur_hours": "{n} timmar", "dur_minute": "{n} minut", "dur_minutes": "{n} minuter",
 "dir_n": "norr", "dir_ne": "nordost", "dir_e": "öster", "dir_se": "sydost", "dir_s": "söder",
 "dir_sw": "sydväst", "dir_w": "väster", "dir_nw": "nordväst",
 "height_low": "lågt", "height_mid": "halvhögt", "height_high": "högt",
 "at_dusk": "när det blir mörkt", "at_now": "just nu",
 "name_mercury": "Merkurius", "name_venus": "Venus", "name_mars": "Mars", "name_jupiter": "Jupiter",
 "name_saturn": "Saturnus", "name_uranus": "Uranus", "name_neptune": "Neptunus", "name_earth": "jorden",
 "title_sun": "Solen",
 "sun_set": "Solen går ner klockan {time} {day}.",
 "sun_set_past": "Solen gick ner klockan {time} i dag.",
 "sun_set_next": "I morgon går den ner klockan {time}.",
 "sun_rise": "Solen går upp klockan {time} {day}.",
 "sun_length_short": "Då är dagen {length} lång.",
 "sun_length": "Dagen är {length} lång {day}.",
 "sun_times": "Solen går upp klockan {rise} och ner klockan {set}.",
 "sun_up_all": "Solen går inte ner alls {day} – här är det midnattssol.",
 "sun_down_all": "Solen går inte upp alls {day} – här är det polarnatt.",
 "solstice_winter": "Och snart blir dagarna längre igen: årets kortaste dag är {date}.",
 "solstice_summer": "Och snart blir dagarna kortare igen: årets längsta dag är {date}.",
 "title_moon": "Månen",
 "moon_label": "{lit} % upplyst",
 "moon_is_new": "Det är nymåne: månen står mellan oss och solen, så sidan som är vänd mot oss är mörk.",
 "moon_is_waxing_crescent": "Månen är en tunn skära som växer – {lit} procent av den är upplyst.",
 "moon_is_first_quarter": "Månen är i första kvarteret: hälften är upplyst, och den växer.",
 "moon_is_waxing_gibbous": "Månen växer och är nästan full – {lit} procent av den är upplyst.",
 "moon_is_full": "Det är fullmåne – hela månen är upplyst.",
 "moon_is_waning_gibbous": "Månen har just varit full och blir mindre – {lit} procent av den är upplyst.",
 "moon_is_last_quarter": "Månen är i sista kvarteret: hälften är upplyst, och den blir mindre.",
 "moon_is_waning_crescent": "Månen är en tunn skära som blir mindre – {lit} procent av den är upplyst.",
 "moon_up_until": "Den står på himlen {at_start}, i {dir}, tills den går ner klockan {set}.",
 "moon_up_all": "Den står på himlen {at_start}, i {dir}, och är uppe hela natten.",
 "moon_rises": "Den kommer upp i {dir} klockan {rise}.",
 "moon_not_up": "Den är inte uppe medan det är mörkt i natt.",
 "full_next": "Nästa fullmåne är {day} klockan {time}.",
 "full_next_night": "Nästa fullmåne är natten till {day}, klockan {time}.",
 "full_was": "Det är fullmåne just nu – månen var som fullast {day} klockan {time}.",
 "full_after": "Nästa efter det är {day} klockan {time}.",
 "full_after_night": "Nästa efter det är natten till {day}, klockan {time}.",
 "new_next": "Nästa nymåne är {day} klockan {time}. Då kan man inte se månen alls.",
 "new_next_night": "Nästa nymåne är natten till {day}, klockan {time}. Då kan man inte se månen alls.",
 "title_planets": "Planeterna",
 "planets_intro": "Planeter du kan se i natt med bara ögonen:",
 "planets_intro_one": "En planet du kan se i natt med bara ögonen:",
 "planets_none": "Ingen av de ljusa planeterna är uppe medan det är mörkt i natt.",
 "planet_all": "{Planet} är uppe hela natten: i {dir} {at_start}, och högst i {best_dir} vid ungefär klockan {best}.",
 "planet_evening_all": "{Planet} står {height} i {dir} {at_start} och är uppe hela natten.",
 "planet_evening": "{Planet} står {height} i {dir} {at_start}, till ungefär klockan {last}.",
 "planet_rises": "{Planet} kommer upp i {dir} vid ungefär klockan {first} och står högst i {best_dir} vid ungefär klockan {best}.",
 "planet_morning": "{Planet} är uppe först sent på natten: i {dir} från ungefär klockan {first} tills det blir ljust.",
 "planet_middle": "{Planet} är uppe från ungefär klockan {first} till {last}, högst i {best_dir}.",
 "note_venus": "Den är den ljusaste pricken på himlen efter månen.",
 "note_jupiter": "Den är mycket ljus och blinkar inte som stjärnorna.",
 "note_mars": "Den ser lite rödaktig ut.",
 "note_saturn": "Den ser gulaktig ut – i ett teleskop kan man se dess ringar.",
 "note_mercury": "Den står lågt i skymningen och är svår att få syn på.",
 "planet_not_sun": "Du kan inte se {planet} i natt – just nu står den för nära solen på himlen, så den försvinner i solljuset.",
 "planet_not_day": "Du kan inte se {planet} i natt – den är bara uppe medan det är ljust.",
 "planet_faint": "{Planet} är för svag för att se med bara ögonen. Du behöver en kikare eller ett teleskop – och veta precis var du ska titta.",
 "planet_earth": "Titta ner – du står på den!",
 "clouds": "Alltså om det är klart väder – molnen kan jag inte se.",
 "title_tonight": "Himlen i kväll",
 "tonight_sun_sets": "Solen går ner klockan {set}, och från ungefär klockan {dark} är det mörkt nog att se planeterna.",
 "tonight_sun_was": "Solen gick ner klockan {set}, och från ungefär klockan {dark} är det mörkt nog att se planeterna.",
 "tonight_dark_now": "Det är mörkt nu, och det förblir mörkt till ungefär klockan {end}.",
 "tonight_not_dark": "Det blir inte riktigt mörkt i natt här – sommarnatten är för ljus för att se planeterna.",
 "tonight_meteors_peak": "Och i natt är den bästa natten för {shower}: stjärnfall! Flest kommer sent på kvällen och efter midnatt.",
 "tonight_meteors_soon": "Och håll utkik efter stjärnfall: {shower} är som bäst natten till {night}.",
 "title_meteors": "Stjärnfall",
 "night_date": "morning",
 "shower_quadrantids": "kvadrantiderna", "shower_lyrids": "lyriderna", "shower_eta_aquariids": "eta-akvariderna",
 "shower_perseids": "perseiderna", "shower_orionids": "orioniderna", "shower_leonids": "leoniderna",
 "shower_geminids": "geminiderna", "shower_ursids": "ursiderna",
 "meteors_tonight": "I natt är den bästa natten för {shower}!",
 "meteors_active": "{Shower} pågår nu, och de är som bäst natten till {night}.",
 "meteors_next": "Nästa stora stjärnfallssvärm är {shower}, som bäst natten till {night}.",
 "meteors_named": "{Shower} är som bäst natten till {night}.",
 "meteors_rate": "Under en riktigt mörk himmel, långt från stadens ljus, kan man som bäst se upp till ungefär {n} i timmen. Nära en stad ser man färre.",
 "meteors_evening": "Titta från kvällen – flest kommer efter midnatt.",
 "meteors_late": "Flest kommer sent på natten, efter midnatt.",
 "meteors_south": "Härifrån står de lågt på himlen, så man ser färre än längre söderut.",
 "meteors_moon_bright": "Månen lyser starkt den natten, så du ser färre.",
 "meteors_moon_dark": "Månen är liten eller nere den natten – bra för stjärnfall.",
 "meteors_what": "Stjärnfall är små dammkorn från kometer som brinner upp högt uppe i luften.",
 "title_eclipse": "Förmörkelser",
 "eclipse_moon_partial": "Nästa månförmörkelse som man kan se härifrån är {day}: vid ungefär klockan {time} täcker jordens skugga en del av månen.",
 "eclipse_moon_total": "Nästa månförmörkelse som man kan se härifrån är {day}: vid ungefär klockan {time} täcker jordens skugga hela månen, och den blir mörkt kopparröd.",
 "eclipse_moon_safe": "En månförmörkelse kan du lugnt titta på med bara ögonen.",
 "eclipse_moon_none": "Det finns ingen månförmörkelse att se härifrån de närmaste {years} åren.",
 "eclipse_sun_partial": "Nästa solförmörkelse som man kan se härifrån är {day}: vid ungefär klockan {time} täcker månen ungefär {pct} procent av solen.",
 "eclipse_sun_annular": "Nästa solförmörkelse som man kan se härifrån är {day}: vid ungefär klockan {time} täcker månen solen, så att bara en tunn ring av ljus blir kvar.",
 "eclipse_sun_total": "Nästa solförmörkelse som man kan se härifrån är {day}: vid ungefär klockan {time} täcker månen hela solen, och i några minuter blir dagen natt.",
 "eclipse_sun_safe": "Titta aldrig rakt på solen – inte ens med solglasögon. Använd riktiga solförmörkelseglasögon, eller gör en hålkamera av en kartong.",
 "eclipse_sun_none": "Det finns ingen solförmörkelse att se härifrån de närmaste {years} åren.",
 "clock_hours": "24",
}
F = {
 "subject.voc": ["rymden", "rymdläraren", "astronomi", "himlen", "universum", "planeterna"],
 "q_tonight.voc": ["vad kan jag se på himlen i kväll", "vad kan jag se på himlen i natt", "vad finns på himlen i kväll",
                   "himlen i kväll", "himlen i natt", "natthimlen", "vad kan jag se på himlen"],
 "q_sunset.voc": ["solnedgången", "solnedgång", "solen ner", "går solen ner", "blir det mörkt"],
 "q_sunrise.voc": ["soluppgången", "soluppgång", "solen upp", "går solen upp", "blir det ljust"],
 "q_daylength.voc": ["hur lång är dagen", "dagens längd", "hur många timmar dagsljus"],
 "q_moon_phase.voc": ["månens fas", "månfas", "vilken fas är månen i", "hur ser månen ut", "växer månen", "avtar månen"],
 "q_moon.voc": ["är månen uppe", "var är månen", "när går månen upp", "kan jag se månen", "månen i kväll", "månen i natt"],
 "q_full_moon.voc": ["fullmåne"],
 "q_new_moon.voc": ["nymåne"],
 "q_planets.voc": ["vilka planeter kan jag se", "planeter i kväll", "planeter i natt", "vilka planeter är på himlen",
                   "planeter på himlen"],
 "q_see.voc": ["kan jag se", "var är", "var kan jag se", "när kan jag se"],
 "q_meteors.voc": ["stjärnfall", "meteorsvärm", "meteorer", "geminiderna", "perseiderna", "kvadrantiderna", "lyriderna",
                   "orioniderna", "leoniderna", "ursiderna"],
 "q_eclipse.voc": ["förmörkelse", "förmörkelser"],
 "q_eclipse_sun.voc": ["solförmörkelse", "solförmörkelser"],
 "q_eclipse_moon.voc": ["månförmörkelse", "månförmörkelser", "blodmåne"],
 "day_today.voc": ["i dag", "i kväll"],
 "day_tomorrow.voc": ["i morgon", "imorgon"],
 "name_mercury.voc": ["merkurius"], "name_venus.voc": ["venus"], "name_mars.voc": ["mars"], "name_jupiter.voc": ["jupiter"],
 "name_saturn.voc": ["saturnus"], "name_uranus.voc": ["uranus"], "name_neptune.voc": ["neptunus"], "name_earth.voc": ["jorden"],
 "shower_quadrantids.voc": ["kvadrantiderna"], "shower_lyrids.voc": ["lyriderna"], "shower_eta_aquariids.voc": ["eta akvariderna"],
 "shower_perseids.voc": ["perseiderna"], "shower_orionids.voc": ["orioniderna"], "shower_leonids.voc": ["leoniderna"],
 "shower_geminids.voc": ["geminiderna"], "shower_ursids.voc": ["ursiderna"],
 "tonight.intent": ["vad kan jag se på himlen i kväll", "vad finns på himlen i kväll", "berätta om himlen i kväll",
                    "vad kan jag se på natthimlen", "vad finns på himlen just nu"],
 "sun.intent": ["när går solen ner", "när går solen upp", "när är solnedgången", "när är soluppgången",
                "när går solen ner i morgon", "hur lång är dagen i dag", "när blir det mörkt"],
 "moon.intent": ["vilken fas är månen i", "när är det fullmåne", "när är nästa fullmåne", "när är det nymåne",
                 "var är månen", "när går månen upp", "är det fullmåne i kväll"],
 "planets.intent": ["vilka planeter kan jag se i kväll", "vilka planeter är på himlen",
                    "kan jag se (jupiter|venus|mars|saturnus|merkurius) i kväll", "var är (jupiter|venus|mars|saturnus|merkurius)"],
 "meteors.intent": ["när finns det stjärnfall", "när är nästa meteorsvärm", "finns det stjärnfall i natt",
                    "när är (geminiderna|perseiderna|kvadrantiderna|lyriderna|orioniderna|leoniderna)"],
 "eclipse.intent": ["när är nästa förmörkelse", "när är nästa solförmörkelse", "när är nästa månförmörkelse",
                    "när kan jag se en förmörkelse", "när är det blodmåne"],
}


# Milestone 2: the star map – machine translated from English, not reviewed
TJ.update({
 "title_map": "Stjärnkartan",
 "map_n": "N",
 "map_e": "Ö",
 "map_s": "S",
 "map_w": "V",
 "name_star_polaris": "Polstjärnan",
 "map_intro_now": "Här är himlen över {place} just nu, klockan {time}. Mitten av kartan är rakt ovanför dig, och kanten är horisonten.",
 "map_intro_later": "Här är himlen över {place} i kväll klockan {time}, när det är mörkt. Mitten av kartan är rakt ovanför dig, och kanten är horisonten.",
 "map_hold": "Håll skärmen över huvudet med överkanten mot norr – då stämmer kartan med himlen.",
 "map_planet": "{Planet} är den ljusa pricken {height} i {dir}.",
 "map_figure": "Leta efter {con} {height} i {dir}.",
 "qa_offer_map": "Vill du se det på stjärnkartan?",
 "planet_in": "Just nu står {planet} i stjärnbilden {con}.",
 "con_UMa": "Stora björn",
 "con_UMi": "Lilla björn",
 "con_Cas": "Cassiopeja",
 "con_Cep": "Kefeus",
 "con_Ori": "Orion",
 "con_Cyg": "Svanen",
 "con_Lyr": "Lyran",
 "con_Aql": "Örnen",
 "con_Leo": "Lejonet",
 "con_Tau": "Oxen",
 "con_Gem": "Tvillingarna",
 "con_CMa": "Stora hund",
 "con_CMi": "Lilla hund",
 "con_Sco": "Skorpionen",
 "con_Boo": "Björnvaktaren",
 "con_CrB": "Norra kronan",
 "con_Per": "Perseus",
 "con_And": "Andromeda",
 "con_Peg": "Pegasus",
 "con_Aur": "Kusken",
 "con_Sgr": "Skytten",
 "con_Vir": "Jungfrun",
 "con_Lib": "Vågen",
 "con_Cnc": "Kräftan",
 "con_Ari": "Väduren",
 "con_Psc": "Fiskarna",
 "con_Aqr": "Vattumannen",
 "con_Cap": "Stenbocken",
 "con_Cru": "Södra korset",
 "con_Cen": "Kentauren",
 "con_Oph": "Ormbäraren",
 "con_Cet": "Valfisken"
})
F.update({
 "q_map.voc": [
  "stjärnkarta",
  "stjärnkartan",
  "vilka stjärnbilder kan jag se",
  "stjärnbilder i kväll",
  "visa mig stjärnorna",
  "visa mig himlen"
 ],
 "map.intent": [
  "visa mig stjärnkartan",
  "visa mig stjärnorna",
  "visa mig himlen",
  "vilka stjärnbilder kan jag se i kväll",
  "öppna stjärnkartan"
 ]
})


# Milestone 3: the lessons – machine translated from English, not reviewed
TJ.pop("lessons_later", None)
TJ.update({
 "progress_none": "Vi har inte gått igenom något om rymden än, {name}.",
 "progress_talked": "{name} och jag har gått igenom {topics}.",
 "topic_unknown": "Det ämnet kan jag inte än. Jag kan lära dig om {topics}.",
 "questions_intro": "Nu några små frågor.",
 "chose_right": "Ja, det stämmer!",
 "chose_other": "Inte riktigt – så här är det.",
 "topic_day_night": "dag och natt",
 "talk_day_night_1": "Varje morgon ser det ut som om solen går upp, och varje kväll som om den går ner.",
 "talk_day_night_2": "Men solen flyttar sig inte runt oss. Det är jorden som snurrar – som en stor, långsam snurra.",
 "talk_day_night_3": "När din sida av jorden vänds mot solen är det dag. När den vänds bort är det natt.",
 "q_who_moves": "Åker solen runt jorden varje dag, eller snurrar jorden? Är det {first} eller {second}?",
 "opt_earth_spins": "jorden snurrar",
 "opt_sun_moves": "solen åker runt",
 "step_why_who_moves": "Jorden snurrar. Vi känner det inte, eftersom vi snurrar med – precis som man inte märker att ett tåg rör sig när det går lugnt.",
 "q_one_turn": "Hur lång tid tar det för jorden att snurra ett varv: {first} eller {second}?",
 "opt_one_day": "en dag",
 "opt_one_year": "ett år",
 "step_why_one_turn": "Ett varv tar en dag – 24 timmar. Ett år är den tid det tar för jorden att åka hela vägen runt solen.",
 "hint_day_night": "Tänk på vad som händer från en morgon till nästa.",
 "close_day_night_1": "Så solen står stilla, och det är vi som snurrar – hela tiden, även medan du sover.",
 "topic_moon_phases": "månens faser",
 "talk_moon_phases_1": "Månen lyser inte själv. Den är ett stort, grått klot av sten som solen lyser på.",
 "talk_moon_phases_2": "Månen åker runt jorden. På vägen ser vi mer eller mindre av den sida som solen lyser upp.",
 "talk_moon_phases_3": "Därför växer månen från en tunn skära till fullmåne och blir sedan mindre igen.",
 "q_moon_light": "Var kommer månskenet ifrån: {first} eller {second}?",
 "opt_from_sun": "från solen",
 "opt_own_light": "månens eget ljus",
 "step_why_moon_light": "Det är solljus. Månen fungerar som en stor, grå och dammig spegel som skickar lite av solens ljus ner till oss.",
 "q_full_to_full": "Hur lång tid är det från en fullmåne till nästa: {first} eller {second}?",
 "opt_about_month": "ungefär en månad",
 "opt_one_week": "en vecka",
 "step_why_full_to_full": "Ungefär en månad – 29 och en halv dag. Ordet månad kommer faktiskt från måne.",
 "hint_moon_phases": "Ordet månad har något med månen att göra.",
 "close_moon_phases_1": "Fråga mig i kväll hur månen ser ut, så berättar jag vilken fas den är i.",
 "topic_planets_order": "planeterna",
 "talk_planets_order_1": "Åtta planeter åker runt solen. Här är de, från den som är närmast solen:",
 "talk_planets_order_2": "Merkurius, Venus, jorden, Mars – och sedan de stora: Jupiter, Saturnus, Uranus och Neptunus.",
 "talk_planets_order_3": "De fyra första är små och av sten. De fyra sista är jättar av gas och is.",
 "q_closest_planet": "Vilken planet är närmast solen: {first} eller {second}?",
 "step_why_closest_planet": "Merkurius är närmast. Den åker runt solen på bara 88 dagar. Neptunus är längst ut och tar 165 år.",
 "q_our_planet": "Vilken planet bor vi på: {first} eller {second}?",
 "step_why_our_planet": "Vi bor på jorden, den tredje planeten från solen – inte för varm och inte för kall, med vatten och luft.",
 "hint_planets_order": "Merkurius, Venus, jorden, Mars …",
 "close_planets_order_1": "Kan du säga dem själv? Merkurius, Venus, jorden, Mars, Jupiter, Saturnus, Uranus, Neptunus.",
 "topic_stars_suns": "stjärnorna",
 "talk_stars_suns_1": "Stjärnorna är solar – precis som vår sol, bara så långt bort att de ser ut som små prickar.",
 "talk_stars_suns_2": "Några är mycket större än solen, andra mindre. Ljuset från dem har färdats i många år för att nå dina ögon.",
 "talk_stars_suns_3": "I norr finns en stjärna som står på samma plats hela natten: Polstjärnan. Karlavagnen pekar på den.",
 "q_what_star": "Vad är en stjärna: {first} eller {second}?",
 "opt_far_sun": "en sol långt bort",
 "opt_small_lamp": "en liten lampa på himlen",
 "step_why_what_star": "En stjärna är en sol långt bort. Den närmaste stjärnan efter solen är så långt bort att dess ljus tar fyra år att komma hit.",
 "q_north_star": "Flyttar sig Polstjärnan över himlen under natten: {first} eller {second}?",
 "opt_stays": "den står stilla",
 "opt_moves": "den flyttar sig",
 "step_why_north_star": "Den står stilla. Den står precis ovanför jordens nordpol, så hela himlen ser ut att snurra runt den.",
 "hint_stars_suns": "Vår sol är en av dem.",
 "close_stars_suns_1": "En klar kväll kan du leta efter Karlavagnen – och följa dess två främre stjärnor upp till Polstjärnan.",
 "topic_solar_system": "solsystemet",
 "talk_solar_system_1": "Solsystemet är solen och allt som åker runt den: åtta planeter, deras månar och massor av mindre saker.",
 "talk_solar_system_2": "De fyra inre planeterna är av sten. Jupiter, Saturnus, Uranus och Neptunus är jättar av gas och is, och alla fyra har ringar.",
 "talk_solar_system_3": "Mellan Mars och Jupiter finns massor av stenar som kallas asteroider. Och långt ute finns kometer: klot av is och damm.",
 "talk_solar_system_4": "När en komet kommer nära solen blir isen varm, och kometen får en lång, lysande svans.",
 "q_jupiter_made": "Vad är Jupiter mest gjord av: {first} eller {second}?",
 "opt_gas": "gas",
 "opt_rock": "sten",
 "step_why_jupiter_made": "Mest gas – väte och helium, som solen. Man kan inte stå på Jupiter: det finns inget att stå på.",
 "q_comet_tail": "Vad är en komets svans: {first} eller {second}?",
 "opt_ice_dust": "is och damm",
 "opt_fire": "eld",
 "step_why_comet_tail": "Det är is och damm som solen värmer tills det strömmar ut. Svansen pekar alltid bort från solen.",
 "hint_solar_system": "Tänk på jätteplaneterna och kylan långt ute.",
 "close_solar_system_1": "Prova ”vilken planet?” – jag ger dig en ledtråd, och du gissar planeten.",
 "topic_seasons": "årstiderna",
 "talk_seasons_1": "Jorden lutar lite – den står snett, som en snurra som lutar åt ena sidan.",
 "talk_seasons_2": "På sommaren lutar vår halva av jorden mot solen. Solen kommer högt upp, dagarna är långa, och det blir varmt.",
 "talk_seasons_3": "På vintern lutar vår halva bort. Solen står lågt, och dagarna är korta och kalla.",
 "q_why_summer": "Varför är det sommar: {first} eller {second}?",
 "opt_tilt": "jorden lutar mot solen",
 "opt_closer": "jorden är närmare solen",
 "step_why_why_summer": "På grund av lutningen. Jorden är faktiskt lite närmare solen i januari än i juli.",
 "q_south_summer": "Är det sommar i Australien när det är vinter i Sverige: {first} eller {second}?",
 "opt_true": "ja",
 "opt_false": "nej",
 "step_why_south_summer": "Ja! När vår halva lutar bort från solen lutar den södra halvan mot den. I Australien är julen på sommaren.",
 "hint_seasons": "Tänk på hur jorden lutar.",
 "close_seasons_1": "Årets kortaste dag är runt den 21 december, och den längsta runt den 21 juni.",
 "topic_eclipses": "förmörkelser",
 "talk_eclipses_1": "Ibland står solen, jorden och månen precis på en linje. Då blir det förmörkelse.",
 "talk_eclipses_2": "Vid en månförmörkelse faller jordens skugga på månen, och den kan bli mörkröd.",
 "talk_eclipses_3": "Vid en solförmörkelse glider månen in framför solen och täcker den – lite eller helt.",
 "q_lunar_when": "När kan det bli månförmörkelse: vid {first} eller vid {second}?",
 "opt_full_moon": "fullmåne",
 "opt_new_moon": "nymåne",
 "step_why_lunar_when": "Vid fullmåne – då står jorden mellan solen och månen, så dess skugga kan nå månen. En solförmörkelse kommer vid nymåne.",
 "q_solar_look": "Hur kan man titta på en solförmörkelse: med {first} eller med {second}?",
 "opt_eclipse_glasses": "riktiga solförmörkelseglasögon",
 "opt_sunglasses": "solglasögon",
 "step_why_solar_look": "Bara med riktiga solförmörkelseglasögon eller en hålkamera. Solglasögon skyddar inte ögonen – titta aldrig rakt på solen.",
 "hint_eclipses": "Var måste jorden stå för att dess skugga ska nå månen?",
 "close_eclipses_1": "Fråga mig ”när är nästa förmörkelse?”, så berättar jag om nästa som man kan se härifrån.",
 "topic_shooting_stars": "stjärnfall",
 "talk_shooting_stars_1": "Ett stjärnfall är ingen stjärna. Det är ett pyttelitet dammkorn från rymden, ofta inte större än ett sandkorn.",
 "talk_shooting_stars_2": "Det träffar luften så snabbt att det glöder och brinner upp, högt över oss.",
 "talk_shooting_stars_3": "När jorden åker genom en komets dammspår kommer många på en gång: en meteorsvärm.",
 "q_are_stars": "Är ett stjärnfall en stjärna: {first} eller {second}?",
 "opt_dust": "nej, ett dammkorn",
 "opt_real_stars": "ja, en riktig stjärna",
 "step_why_are_stars": "Det är ett dammkorn. En riktig stjärna är en sol, mycket större än jorden – den kan inte falla ner.",
 "q_how_high": "Hur högt upp brinner ett stjärnfall upp: {first} eller {second}?",
 "opt_about_100_km": "ungefär 100 kilometer upp",
 "opt_in_the_garden": "nere i trädgården",
 "step_why_how_high": "Ungefär 100 kilometer upp – mycket högre än flygplan flyger. De når nästan aldrig marken.",
 "hint_shooting_stars": "Tänk på hur litet det är.",
 "close_shooting_stars_1": "Fråga mig ”när finns det stjärnfall?”, så berättar jag om nästa stora svärm.",
 "topic_constellations": "stjärnbilder",
 "talk_constellations_1": "För länge sedan såg människor bilder i stjärnorna: en björn, en jägare, en svan. Vi kallar dem stjärnbilder.",
 "talk_constellations_2": "I dag finns det 88, och de täcker hela himlen som bitarna i ett pussel.",
 "talk_constellations_3": "De sju ljusa stjärnorna i Stora björn kallas Karlavagnen.",
 "talk_constellations_4": "Stjärnorna i en stjärnbild ser bara ut att vara nära varandra. De flesta är mycket långt från varandra.",
 "q_close_together": "Är stjärnorna i en stjärnbild nära varandra: {first} eller {second}?",
 "opt_far_apart": "nej, långt från varandra",
 "opt_close": "ja, nära varandra",
 "step_why_close_together": "De är långt från varandra. De ser bara nära ut eftersom vi ser dem åt samma håll.",
 "q_find_north": "Hur hittar man Polstjärnan: med {first} eller med {second}?",
 "opt_pointer_stars": "Karlavagnens två främre stjärnor",
 "opt_brightest_star": "den ljusaste stjärnan på himlen",
 "step_why_find_north": "Följ Karlavagnens två främre stjärnor uppåt. Polstjärnan är inte den ljusaste stjärnan – men den står stilla.",
 "hint_constellations": "Karlavagnen kan hjälpa dig.",
 "close_constellations_1": "Säg ”visa mig stjärnkartan”, så visar jag stjärnbilderna över dig i kväll.",
 "topic_spaceflight": "rymdfart",
 "talk_spaceflight_1": "För att komma ut i rymden måste en raket åka väldigt fort – ungefär 28 000 kilometer i timmen.",
 "talk_spaceflight_2": "Den internationella rymdstationen flyger runt jorden ungefär 400 kilometer upp, med astronauter ombord.",
 "talk_spaceflight_3": "Ingen har varit på Mars än. Men robotar på hjul, som kallas rovrar, åker runt där och skickar bilder till oss.",
 "q_mars_drivers": "Vem åker runt på Mars: {first} eller {second}?",
 "opt_robots": "robotar",
 "opt_astronauts": "astronauter",
 "step_why_mars_drivers": "Robotar. Människor har gått på månen, men aldrig på Mars – resan dit skulle ta mer än ett halvår.",
 "q_iss_round": "Hur lång tid tar rymdstationen på sig att åka runt jorden: {first} eller {second}?",
 "opt_ninety_minutes": "ungefär en och en halv timme",
 "step_why_iss_round": "Ungefär en och en halv timme. Astronauterna ser solen gå upp och ner 16 gånger om dagen.",
 "hint_spaceflight": "Rymdstationen åker väldigt, väldigt fort.",
 "close_spaceflight_1": "Kanske flyger någon från din klass till Mars en dag.",
 "topic_how_big": "hur stort och hur långt",
 "talk_how_big_1": "Rymden är så stor att den är svår att föreställa sig. Vi provar med några gissningar.",
 "talk_how_big_2": "Jag frågar, och du väljer ett av tre svar.",
 "q_earths_in_sun": "Hur många jordklot skulle få plats inuti solen: {first}, {second} eller {third}?",
 "opt_a_thousand": "tusen",
 "opt_a_million": "en miljon",
 "opt_a_billion": "en miljard",
 "step_why_earths_in_sun": "Ungefär en miljon – faktiskt 1,3 miljoner. Solen är {sun_wide} gånger så bred som jorden.",
 "hint_earths_in_sun": "Solen är över hundra gånger så bred som jorden.",
 "q_jupiter_earths": "Hur många jordklot skulle man kunna lägga på rad tvärs över Jupiter: {first}, {second} eller {third}?",
 "opt_two": "två",
 "opt_eleven": "elva",
 "opt_a_hundred": "hundra",
 "step_why_jupiter_earths": "Ungefär {jupiter_wide}. Jupiter är den största planeten – alla de andra planeterna skulle få plats i den.",
 "hint_jupiter_earths": "Jupiter är stor, men mycket mindre än solen.",
 "q_walk_moon": "Om man kunde gå till månen utan att stanna, hur lång tid skulle det ta: {first}, {second} eller {third}?",
 "opt_nine_days": "nio dagar",
 "opt_nine_years": "nio år",
 "opt_nine_hundred_years": "niohundra år",
 "step_why_walk_moon": "Ungefär {walk_years} år, dag och natt. Månen är 384 000 kilometer bort.",
 "hint_walk_moon": "Det är väldigt långt – men inte så långt som till solen.",
 "q_light_sun": "Hur lång tid tar solens ljus på sig att nå oss: {first}, {second} eller {third}?",
 "opt_eight_seconds": "åtta sekunder",
 "opt_eight_minutes": "åtta minuter",
 "opt_eight_hours": "åtta timmar",
 "step_why_light_sun": "{sun_minutes} minuter och {sun_seconds} sekunder. När du ser solen ser du den som den var för 8 minuter sedan.",
 "hint_light_sun": "Ljus är det snabbaste som finns, och solen är 150 miljoner kilometer bort.",
 "q_light_moon": "Hur lång tid tar ljuset från månen på sig att nå oss: {first}, {second} eller {third}?",
 "opt_one_second": "ungefär en sekund",
 "opt_one_minute": "en minut",
 "opt_one_hour": "en timme",
 "step_why_light_moon": "Lite mer än en sekund. På den sekunden skulle ljuset hinna sju varv runt jorden.",
 "hint_light_moon": "Månen är mycket närmare än solen.",
 "q_moon_distance": "Hur långt bort är månen: {first}, {second} eller {third}?",
 "opt_km_384": "384 kilometer",
 "opt_km_384_thousand": "384 tusen kilometer",
 "opt_km_384_million": "384 miljoner kilometer",
 "step_why_moon_distance": "Ungefär 384 tusen kilometer. Trettio jordklot skulle få plats på rad mellan oss och månen.",
 "hint_moon_distance": "Astronauterna tog tre dagar på sig att flyga dit.",
 "q_sun_distance": "Hur långt bort är solen: {first}, {second} eller {third}?",
 "opt_km_150_thousand": "150 tusen kilometer",
 "opt_km_150_million": "150 miljoner kilometer",
 "opt_km_150_billion": "150 miljarder kilometer",
 "step_why_sun_distance": "Ungefär 150 miljoner kilometer. Ett flygplan skulle ta ungefär 20 år på sig att flyga dit.",
 "hint_sun_distance": "Den är ungefär 400 gånger så långt bort som månen.",
 "q_mars_age": "Ett år på Mars varar nästan två av våra. Om du är {age} år på jorden, hur gammal är du då på Mars: {first}, {second} eller {third}?",
 "step_why_mars_age": "Ungefär {answer}. Mars tar 687 dagar på sig att åka runt solen, så man har färre födelsedagar där.",
 "hint_mars_age": "Ett Marsår är längre, så man har färre av dem.",
 "close_how_big_1": "Rymden är stor – och vi är bara en liten del av den.",
 "topic_which_planet": "vilken planet",
 "talk_which_planet_1": "Jag tänker på en planet. Jag ger dig en ledtråd, och du gissar vilken det är.",
 "q_planet_red": "Den här planeten ser röd ut, eftersom dess mark är full av rost. Är det {first}, {second} eller {third}?",
 "step_why_planet_red": "Det är Mars – den röda planeten.",
 "hint_planet_red": "Det åker robotar runt på den.",
 "q_planet_rings": "Den här planeten har stora, ljusa ringar av is. Är det {first}, {second} eller {third}?",
 "step_why_planet_rings": "Det är Saturnus. De andra jättarna har också ringar, men Saturnus är de överlägset största och ljusaste.",
 "hint_planet_rings": "Det är den näst största planeten.",
 "q_planet_biggest": "Det här är den största planeten av alla. Är det {first}, {second} eller {third}?",
 "step_why_planet_biggest": "Det är Jupiter – alla de andra planeterna skulle få plats i den.",
 "hint_planet_biggest": "Det är en gasjätte, den femte från solen.",
 "q_planet_home": "Den här planeten har vatten, luft – och dig! Är det {first}, {second} eller {third}?",
 "step_why_planet_home": "Det är förstås jorden.",
 "hint_planet_home": "Titta ner.",
 "q_planet_closest": "Den här planeten är närmast solen. Är det {first}, {second} eller {third}?",
 "step_why_planet_closest": "Det är Merkurius – den minsta planeten och den snabbaste runt solen.",
 "hint_planet_closest": "Det är den första i raden.",
 "q_planet_hottest": "Det här är den varmaste planeten – varm nog att smälta bly. Är det {first}, {second} eller {third}?",
 "step_why_planet_hottest": "Det är Venus. Dess tjocka moln håller kvar värmen, så den är till och med varmare än Merkurius.",
 "hint_planet_hottest": "Det är den ljusaste planeten på vår himmel.",
 "q_planet_on_its_side": "Den här planeten ligger på sidan när den åker runt solen. Är det {first}, {second} eller {third}?",
 "step_why_planet_on_its_side": "Det är Uranus – troligen träffades den av något stort för länge sedan.",
 "hint_planet_on_its_side": "Det är en isjätte, den sjunde från solen.",
 "q_planet_farthest": "Den här planeten är längst bort från solen. Är det {first}, {second} eller {third}?",
 "step_why_planet_farthest": "Det är Neptunus. Den tar 165 år på sig att åka ett varv runt solen.",
 "hint_planet_farthest": "Det är den sista i raden.",
 "q_planet_backwards": "Den här planeten snurrar åt andra hållet, så solen går upp i väster där. Är det {first}, {second} eller {third}?",
 "step_why_planet_backwards": "Det är Venus – och den snurrar så långsamt att ett dygn där är längre än dess år.",
 "hint_planet_backwards": "Det är vår granne, närmare solen.",
 "q_planet_volcano": "Den här planeten har solsystemets största vulkan, nästan tre gånger så hög som Mount Everest. Är det {first}, {second} eller {third}?",
 "step_why_planet_volcano": "Det är Mars. Vulkanen heter Olympus Mons.",
 "hint_planet_volcano": "Det är den röda planeten.",
 "q_planet_red_spot": "Den här planeten har en storm som är större än hela jorden – en jättestor röd fläck. Är det {first}, {second} eller {third}?",
 "step_why_planet_red_spot": "Det är Jupiter. Den stora röda fläcken har rasat i hundratals år.",
 "hint_planet_red_spot": "Det är den största planeten.",
 "q_planet_short_year": "På den här planeten varar ett år bara 88 dagar. Är det {first}, {second} eller {third}?",
 "step_why_planet_short_year": "Det är Merkurius – den är närmast solen, så dess varv är det kortaste.",
 "hint_planet_short_year": "Tänk på den som är närmast solen.",
 "q_planet_windy": "Den här planeten har solsystemets starkaste vindar. Är det {first}, {second} eller {third}?",
 "step_why_planet_windy": "Det är Neptunus – där blåser vinden med över 2 000 kilometer i timmen.",
 "hint_planet_windy": "Det är planeten längst ut.",
 "q_planet_would_float": "Den här planeten är så lätt för sin storlek att den skulle flyta i ett jättebadkar. Är det {first}, {second} eller {third}?",
 "step_why_planet_would_float": "Det är Saturnus – den är lättare än vatten för sin storlek.",
 "hint_planet_would_float": "Den har stora ringar.",
 "close_which_planet_1": "Bra gissat! Fråga mig ”kan jag se Jupiter i kväll?”, så kanske du kan se någon av dem på riktigt."
})
F.update({
 "topic_day_night.voc": [
  "dag och natt",
  "natt och dag"
 ],
 "topic_moon_phases.voc": [
  "månens faser",
  "månfaser"
 ],
 "topic_planets_order.voc": [
  "planeterna",
  "planeter"
 ],
 "topic_stars_suns.voc": [
  "stjärnorna",
  "stjärnor"
 ],
 "topic_solar_system.voc": [
  "solsystemet",
  "kometer"
 ],
 "topic_seasons.voc": [
  "årstiderna",
  "årstider"
 ],
 "topic_eclipses.voc": [
  "förmörkelser",
  "förmörkelse"
 ],
 "topic_shooting_stars.voc": [
  "stjärnfall"
 ],
 "topic_constellations.voc": [
  "stjärnbilder"
 ],
 "topic_spaceflight.voc": [
  "rymdfart",
  "raketer",
  "astronauter"
 ],
 "topic_how_big.voc": [
  "hur stort och hur långt",
  "hur stort",
  "hur långt"
 ],
 "topic_which_planet.voc": [
  "vilken planet",
  "gissa planeten"
 ],
 "opt_earth_spins.voc": [
  "jorden snurrar",
  "jorden"
 ],
 "opt_sun_moves.voc": [
  "solen åker runt",
  "solen"
 ],
 "opt_one_day.voc": [
  "en dag",
  "dag"
 ],
 "opt_one_year.voc": [
  "ett år",
  "år"
 ],
 "opt_from_sun.voc": [
  "från solen",
  "solen"
 ],
 "opt_own_light.voc": [
  "eget ljus",
  "månens eget ljus"
 ],
 "opt_about_month.voc": [
  "ungefär en månad",
  "en månad",
  "månad"
 ],
 "opt_one_week.voc": [
  "en vecka",
  "vecka"
 ],
 "opt_far_sun.voc": [
  "en sol långt bort",
  "en sol"
 ],
 "opt_small_lamp.voc": [
  "en liten lampa",
  "lampa"
 ],
 "opt_stays.voc": [
  "den står stilla",
  "stilla"
 ],
 "opt_moves.voc": [
  "den flyttar sig",
  "flyttar sig"
 ],
 "opt_gas.voc": [
  "gas"
 ],
 "opt_rock.voc": [
  "sten"
 ],
 "opt_ice_dust.voc": [
  "is och damm",
  "is",
  "damm"
 ],
 "opt_fire.voc": [
  "eld"
 ],
 "opt_tilt.voc": [
  "lutar",
  "lutningen"
 ],
 "opt_closer.voc": [
  "närmare solen",
  "närmare"
 ],
 "opt_true.voc": [
  "ja",
  "sant"
 ],
 "opt_false.voc": [
  "nej",
  "falskt"
 ],
 "opt_full_moon.voc": [
  "fullmåne"
 ],
 "opt_new_moon.voc": [
  "nymåne"
 ],
 "opt_eclipse_glasses.voc": [
  "solförmörkelseglasögon",
  "riktiga solförmörkelseglasögon"
 ],
 "opt_sunglasses.voc": [
  "solglasögon"
 ],
 "opt_dust.voc": [
  "ett dammkorn",
  "dammkorn",
  "damm"
 ],
 "opt_real_stars.voc": [
  "en riktig stjärna",
  "riktig stjärna"
 ],
 "opt_about_100_km.voc": [
  "100 kilometer",
  "hundra kilometer",
  "högt upp"
 ],
 "opt_in_the_garden.voc": [
  "i trädgården",
  "trädgården"
 ],
 "opt_far_apart.voc": [
  "långt från varandra",
  "långt"
 ],
 "opt_close.voc": [
  "nära varandra",
  "nära"
 ],
 "opt_pointer_stars.voc": [
  "karlavagnen",
  "främre stjärnor"
 ],
 "opt_brightest_star.voc": [
  "den ljusaste stjärnan",
  "ljusaste"
 ],
 "opt_robots.voc": [
  "robotar",
  "robot",
  "rovrar"
 ],
 "opt_astronauts.voc": [
  "astronauter",
  "människor"
 ],
 "opt_ninety_minutes.voc": [
  "en och en halv timme",
  "nittio minuter",
  "90 minuter"
 ],
 "opt_a_thousand.voc": [
  "tusen",
  "1000"
 ],
 "opt_a_million.voc": [
  "en miljon",
  "miljon"
 ],
 "opt_a_billion.voc": [
  "en miljard",
  "miljard"
 ],
 "opt_two.voc": [
  "två",
  "2"
 ],
 "opt_eleven.voc": [
  "elva",
  "11"
 ],
 "opt_a_hundred.voc": [
  "hundra",
  "100"
 ],
 "opt_nine_days.voc": [
  "nio dagar",
  "dagar"
 ],
 "opt_nine_years.voc": [
  "nio år"
 ],
 "opt_nine_hundred_years.voc": [
  "niohundra år",
  "900 år"
 ],
 "opt_eight_seconds.voc": [
  "åtta sekunder",
  "sekunder"
 ],
 "opt_eight_minutes.voc": [
  "åtta minuter",
  "minuter"
 ],
 "opt_eight_hours.voc": [
  "åtta timmar",
  "timmar"
 ],
 "opt_one_second.voc": [
  "en sekund",
  "sekund"
 ],
 "opt_one_minute.voc": [
  "en minut",
  "minut"
 ],
 "opt_one_hour.voc": [
  "en timme",
  "timme"
 ],
 "opt_km_384.voc": [
  "384 kilometer",
  "bara 384"
 ],
 "opt_km_384_thousand.voc": [
  "384 tusen",
  "tusen"
 ],
 "opt_km_384_million.voc": [
  "384 miljoner",
  "miljoner"
 ],
 "opt_km_150_thousand.voc": [
  "150 tusen",
  "tusen"
 ],
 "opt_km_150_million.voc": [
  "150 miljoner",
  "miljoner"
 ],
 "opt_km_150_billion.voc": [
  "150 miljarder",
  "miljarder"
 ],
 "lesson.intent": [
  "lär mig om rymden",
  "lär mig astronomi",
  "starta rymdläraren",
  "lär mig om {topic}",
  "vi pratar om {topic}",
  "jag vill lära mig om {topic}",
  "vi spelar {topic}"
 ],
 "progress.intent": [
  "vad har vi gått igenom i rymdläraren",
  "vad har jag lärt mig om rymden"
 ]
})

PANEL["space.intro"] = "Himlen där du är. Fråga ”vad kan jag se på himlen i kväll?”, ”när går solen ner?”, ”när är det fullmåne?”, ”kan jag se Jupiter i kväll?”, ”när finns det stjärnfall?” eller ”när är nästa förmörkelse?”. Allt räknas ut på den här enheten för dess plats och tiden just nu – inget hämtas från internet. Säg ”visa mig stjärnkartan” för att se himlen över dig, och ”lär mig om rymden” för lektioner och små gissningslekar om dag och natt, månen, planeterna, stjärnorna och hur stort allting är."


# Milestone 4: levels 3 and 4, star signs, myth or fact, find it tonight – machine translated from English, not reviewed
TJ.update({
 "title_sign": "Solen och stjärntecknen",
 "sign_sun_in": "I dag står solen framför {con}.",
 "sign_same": "Det är också kalenderns stjärntecken just nu: {con}.",
 "sign_calendar": "Kalenderns stjärntecken är just nu {con}.",
 "sign_why": "De stämmer inte överens, eftersom jordaxeln långsamt vinglar som en snurra. Sedan stjärntecknen fick sina namn för över 2000 år sedan har himlen glidit nästan ett helt tecken.",
 "sign_oph": "Ormbäraren är inte ens ett av de tolv stjärntecknen, fast solen går igenom den varje år i slutet av november och i december.",
 "sign_astrology": "Horoskop bygger på stjärntecknen. Det är en gammal tradition som många känner till och tycker är kul, men det är inte vetenskap: stjärnorna bestämmer inte vem du är eller vad som händer dig.",
 "title_find": "Hitta det på himlen",
 "find_intro_now": "Nu går vi ut och hittar något på himlen.",
 "find_intro_later": "I kväll klockan {time}, när det är mörkt, kan du gå ut och hitta de här.",
 "find_eyes": "Ställ dig någonstans mörkt, bort från lampor, och ge ögonen några minuter att vänja sig vid mörkret.",
 "find_nothing": "Det finns inte mycket som är lätt att hitta i kväll. Försök en annan kväll – och fråga mig vad som finns på himlen.",
 "find_moon": "Först månen: titta {height} i {dir}.",
 "find_planet": "Sedan {planet}: en ljus prick som inte blinkar, {height} i {dir}.",
 "find_figure": "Och sedan {con}: titta {height} i {dir}.",
 "find_found_q": "Hittade du den?",
 "find_yes": "Bra gjort!",
 "find_hint_moon": "Den kanske är bakom ett hus eller ett träd. Flytta dig lite, eller titta igen senare i kväll.",
 "find_hint_planet": "{Planet} är ljusare än stjärnorna runt omkring, och ljuset är lugnt medan stjärnorna blinkar.",
 "find_hint_figure": "Leta först efter de ljusaste stjärnorna åt det hållet och sedan efter mönstret mellan dem. Stjärnkartan kan hjälpa – be mig bara visa den.",
 "find_done": "Det var kvällens himmel. Ha det så kul därute!",
 "topic_star_lives": "stjärnornas liv",
 "talk_star_lives_1": "Stjärnor föds i jättestora moln av gas och stoft. Där molnet är tätast drar tyngdkraften ihop det tills det är så varmt i mitten att stjärnan börjar lysa.",
 "talk_star_lives_2": "En stjärna som solen lyser i ungefär tio miljarder år. Vår sol är ungefär halvvägs.",
 "talk_star_lives_3": "Till slut sväller solen upp till en röd jätte, kastar av sig sina yttersta lager och lämnar kvar en liten, het kärna: en vit dvärg.",
 "talk_star_lives_4": "Bara stjärnor som är mycket tyngre än solen slutar i en jättestor explosion, en supernova – och de allra tyngsta lämnar ett svart hål efter sig.",
 "q_star_born": "Var föds stjärnor: {first} eller {second}?",
 "opt_in_clouds": "i moln av gas och stoft",
 "opt_from_planets": "ur planeter",
 "step_why_star_born": "I moln av gas och stoft. Tyngdkraften drar ihop gasen tills det i mitten är så varmt och tätt att väte börjar smälta samman till helium – och stjärnan lyser.",
 "q_sun_end": "Vad blir vår sol allra sist: {first} eller {second}?",
 "opt_white_dwarf": "en vit dvärg",
 "opt_black_hole": "ett svart hål",
 "step_why_sun_end": "En vit dvärg. Solen är alldeles för lätt för att bli ett svart hål – det krävs en stjärna som är många gånger tyngre. Och det händer först om ungefär fem miljarder år.",
 "hint_star_lives": "Tänk på hur tung solen är jämfört med de största stjärnorna.",
 "close_star_lives_1": "Järnet i ditt blod och kalciumet i dina ben bildades i stjärnor som dog långt innan solen föddes. Du är gjord av stjärnstoft.",
 "topic_galaxies": "galaxer och ljusår",
 "talk_galaxies_1": "Solen är en av hundratals miljarder stjärnor i vår galax, Vintergatan – en jättestor, platt spiral som vi bor inuti.",
 "talk_galaxies_2": "En mörk natt kan du se den som ett blekt band över himlen. Bandet är ljuset från miljarder stjärnor, alldeles för långt bort för att se var för sig.",
 "talk_galaxies_3": "Avstånd där ute mäts i ljusår: hur långt ljuset färdas på ett år – nästan tio biljoner kilometer.",
 "talk_galaxies_4": "Den närmaste stora galaxen, Andromeda, ligger två och en halv miljon ljusår bort. Från ett mörkt ställe kan du se den med blotta ögat som en svag liten fläck.",
 "q_light_year": "Är ett ljusår {first} eller {second}?",
 "opt_a_distance": "ett avstånd",
 "opt_a_time": "en tid",
 "step_why_light_year": "Ett avstånd – hur långt ljuset färdas på ett år. Ordet år finns bara där för att säga hur länge ljuset har varit på väg.",
 "q_milky_way_stars": "Hur många stjärnor finns det i Vintergatan: {first} eller {second}?",
 "opt_hundreds_of_billions": "hundratals miljarder",
 "opt_a_few_thousand": "några tusen",
 "step_why_milky_way_stars": "Hundratals miljarder. Med blotta ögat kan du se högst några tusen en mörk natt – en pytteliten del av dem.",
 "hint_galaxies": "Tänk på hur långt ljuset hinner på ett helt år.",
 "close_galaxies_1": "Och Vintergatan är bara en av kanske två biljoner galaxer i det universum vi kan se.",
 "topic_black_holes": "svarta hål",
 "talk_black_holes_1": "Ett svart hål är ett ställe där så mycket materia är hoppressad att tyngdkraften inte släpper ut något – inte ens ljus.",
 "talk_black_holes_2": "Gränsen man inte kan komma tillbaka från kallas händelsehorisonten. Utanför den drar ett svart hål precis som allt annat som är tungt.",
 "talk_black_holes_3": "2019 visade Event Horizon Telescope – radioteleskop över hela jorden som arbetar tillsammans – den första bilden av ett svart håls skugga: en mörk mitt med en glödande ring av het gas runt omkring.",
 "talk_black_holes_4": "Mitt i vår egen galax finns ett svart hål som är fyra miljoner gånger tyngre än solen. Det är långt borta, och vi är helt säkra.",
 "q_bh_light": "Kan ljus komma ut inifrån ett svart hål: {first} eller {second}?",
 "step_why_bh_light": "Nej. Innanför händelsehorisonten hålls till och med ljuset kvar – därför är det svart.",
 "q_bh_picture": "Vad visar den berömda bilden av ett svart hål: {first} eller {second}?",
 "opt_shadow": "dess mörka skugga med glödande gas runt omkring",
 "opt_inside": "hur det ser ut inuti",
 "step_why_bh_picture": "Skuggan med den glödande gasen runt omkring. Ingen kan se in i ett svart hål – inget ljus kommer ut ur det.",
 "hint_black_holes": "Vad säger ordet svart om ljuset?",
 "close_black_holes_1": "Om solen byttes mot ett svart hål som väger lika mycket skulle jorden fortsätta runt det precis som förut – det skulle bara vara mörkt och kallt.",
 "topic_big_bang": "big bang",
 "talk_big_bang_1": "För ungefär 13,8 miljarder år sedan var hela det universum vi kan se hoppressat, otroligt varmt och tätt. Sedan dess har det utvidgats och svalnat.",
 "talk_big_bang_2": "Det vet vi eftersom avlägsna galaxer rör sig bort från oss – ju längre bort, desto snabbare – och eftersom vi fortfarande kan fånga det svaga efterskenet från den heta början, överallt på himlen.",
 "talk_big_bang_3": "Big bang var ingen explosion på ett ställe. Det är själva rymden som sträcker ut sig, överallt på en gång.",
 "q_universe_age": "Hur gammalt är universum: {first} eller {second}?",
 "opt_about_14_billion": "ungefär 14 miljarder år",
 "opt_about_6000": "ungefär 6000 år",
 "step_why_universe_age": "Ungefär 13,8 miljarder år. Jorden är ungefär 4,5 miljarder år – en tredjedel av det.",
 "q_expanding": "Vad stämmer om universum: {first} eller {second}?",
 "opt_getting_bigger": "det blir större",
 "opt_staying_same": "det är lika stort hela tiden",
 "step_why_expanding": "Det blir större. Galaxerna rör sig bort från varandra eftersom rymden mellan dem sträcks ut.",
 "hint_big_bang": "Tänk på galaxerna som rör sig bort från oss.",
 "close_big_bang_1": "När du tittar på Andromeda ser du ljus som lämnade den för två och en halv miljon år sedan. Att se långt ut är att se tillbaka i tiden.",
 "topic_exoplanets": "planeter kring andra stjärnor",
 "talk_exoplanets_1": "Många stjärnor har också planeter. Vi kallar dem exoplaneter, och mer än fem tusen har hittats.",
 "talk_exoplanets_2": "De är alldeles för små och svaga för att synas bredvid sin ljusa stjärna. De flesta hittas för att stjärnan blir en aning svagare varje gång en planet går framför den, eller för att stjärnan vickar lite när planeten drar i den.",
 "talk_exoplanets_3": "Några kanske ligger på precis rätt avstånd från sin stjärna för att vatten ska kunna vara flytande. Om något lever där vet ingen ännu.",
 "q_exo_what": "Vad är en exoplanet: {first} eller {second}?",
 "opt_planet_other_star": "en planet kring en annan stjärna",
 "opt_new_star": "en ny stjärna",
 "step_why_exo_what": "En planet kring en annan stjärna än solen – exo betyder utanför.",
 "q_exo_found": "Hur hittas de flesta exoplaneter: {first} eller {second}?",
 "opt_star_dims": "stjärnan blir lite svagare när planeten går framför",
 "opt_photo_easy": "man tar bara en bild av planeten",
 "step_why_exo_found": "Stjärnan blir lite svagare när planeten går framför. Själva planeten är alldeles för svag för att synas bredvid sin stjärna.",
 "hint_exoplanets": "En planet är pytteliten och mörk bredvid en stjärna.",
 "close_exoplanets_1": "Kanske hittar någon spår av liv på en av dem medan du lever.",
 "topic_star_signs": "stjärntecken",
 "talk_star_signs_1": "Under året ser solen ut att långsamt flytta sig bland stjärnorna. Stjärnbilderna den passerar framför är djurkretsen.",
 "talk_star_signs_2": "De tolv stjärntecknen fick namn efter dem för över 2000 år sedan. Men jordaxeln vinglar långsamt, så i dag står solen nästan en hel stjärnbild längre fram – och den går också genom en trettonde, Ormbäraren.",
 "talk_star_signs_3": "Astrologin säger att tecknen berättar hur man är och vad som ska hända. Det är en gammal tradition, och många tycker att horoskop är kul – men det är inte vetenskap. När det har testats har stjärnorna inte sagt något om människor.",
 "q_sign_matches": "Stämmer ditt stjärntecken i kalendern alltid med stjärnbilden solen stod i när du föddes: {first} eller {second}?",
 "step_why_sign_matches": "Nej – oftast är det stjärnbilden bredvid, eftersom himlen har glidit sedan tecknen fick sina namn. Fråga mig ”var står solen bland stjärnorna?” så säger jag dagens.",
 "q_astrology_science": "Är astrologi vetenskap: {first} eller {second}?",
 "step_why_astrology_science": "Nej. Det är en tradition och en tro, och du får gärna tycka att den är kul. Men i försök har stjärntecken inte kunnat säga något sant om människor.",
 "hint_star_signs": "Tänk på jordaxeln som långsamt vinglar.",
 "close_star_signs_1": "Astronomi handlar om var stjärnorna verkligen står. Och det är spännande nog.",
 "topic_sky_coordinates": "att hitta på himlen",
 "talk_sky_coordinates_1": "Varje stjärna har en adress på himlen: rektascension och deklination – en sorts longitud och latitud på själva himlen.",
 "talk_sky_coordinates_2": "Var du ser den från din trädgård är i stället höjd och riktning: hur många grader över horisonten, och åt vilket håll. Det ändras under natten medan jorden snurrar.",
 "talk_sky_coordinates_3": "Din hand är en linjal: en knytnäve på armslängds avstånd täcker ungefär tio grader, ett finger ungefär en. Från horisonten rakt upp är det nittio grader.",
 "talk_sky_coordinates_4": "Med en kikare börjar man från en ljus stjärna man känner och hoppar från stjärna till stjärna till det man letar efter. Så hittar de flesta.",
 "q_sky_address": "Vad använder astronomer som en stjärnas adress på himlen: {first} eller {second}?",
 "opt_ra_dec": "rektascension och deklination",
 "opt_street_address": "riktningen från ditt hus",
 "step_why_sky_address": "Rektascension och deklination. De är desamma för en stjärna var du än är, medan riktning och höjd ändras med platsen och klockan.",
 "q_fist_degrees": "Hur mycket av himlen täcker en knytnäve på armslängds avstånd: {first} eller {second}?",
 "opt_ten_degrees": "ungefär tio grader",
 "opt_one_degree": "ungefär en grad",
 "step_why_fist_degrees": "Ungefär tio grader. Ett finger är ungefär en grad – dubbelt så brett som fullmånen.",
 "hint_sky_coordinates": "Sträck ut armen och titta.",
 "close_sky_coordinates_1": "Nästa gång jag säger att något står halvhögt är det ungefär fyra, fem knytnävar över horisonten.",
 "topic_how_computed": "hur jag räknar ut himlen",
 "talk_how_computed_1": "Jag slår inte upp något på internet. Jag räknar ut himlen här på enheten, med ett litet bibliotek som heter Astronomy Engine.",
 "talk_how_computed_2": "Det känner planeternas banor som långa talserier som astronomer har räknat fram – modeller som VSOP87 – och räknar ihop var varje planet är i det ögonblick du frågar.",
 "talk_how_computed_3": "Sedan räknar jag om det till var du skulle se den från din plats: jordens snurr, lutningen, till och med hur luften böjer ljuset nere vid horisonten.",
 "talk_how_computed_4": "Stjärnorna kommer från Yale Bright Star Catalogue, och stjärnbilderna har vi ritat själva.",
 "q_where_from": "Hur vet jag var planeterna står: {first} eller {second}?",
 "opt_calculates": "jag räknar ut det från deras banor",
 "opt_internet": "jag frågar internet",
 "step_why_where_from": "Jag räknar ut det från deras banor, här och nu. Därför fungerar det utan internet, och inget om var du är lämnar enheten.",
 "q_how_exact": "Hur exakt är det: {first} eller {second}?",
 "opt_arcminute": "ungefär en bågminut – mycket bättre än ögat kan se",
 "opt_rough": "bara ungefär – ungefär ett helt väderstreck",
 "step_why_how_exact": "Ungefär en bågminut – en trettiondel av månens bredd. Jag avrundar när jag berättar det, eftersom ”lågt i sydväst” är lättare att använda ute.",
 "hint_how_computed": "Tänk på vad som händer när det inte finns något internet.",
 "close_how_computed_1": "Samma sorts räkning skickar rymdsonder till Mars och förutsäger förmörkelser hundratals år framåt.",
 "topic_light_pollution": "ljusföroreningar och mörk himmel",
 "talk_light_pollution_1": "I en stad får gatlyktor och upplysta skyltar himlen att lysa, och de flesta stjärnor försvinner i det.",
 "talk_light_pollution_2": "Under en riktigt mörk himmel kan du se några tusen stjärnor och Vintergatan. I en storstad kanske några dussin.",
 "talk_light_pollution_3": "Ögonen behöver också tid: det tar ungefär tjugo minuter i mörker innan de ser de svaga stjärnorna. En titt på en ljus telefon och du får börja om – rött ljus är snällare.",
 "q_stars_city": "Ser man {first} eller {second} stjärnor i en stad?",
 "opt_fewer": "färre",
 "opt_more": "fler",
 "step_why_stars_city": "Färre. Ljuset från staden lyser upp luften, och de svaga stjärnorna drunknar i det.",
 "q_dark_eyes": "Hur lång tid tar det för ögonen att vänja sig vid mörkret: {first} eller {second}?",
 "opt_twenty_minutes": "ungefär tjugo minuter",
 "step_why_dark_eyes": "Ungefär tjugo minuter – och de fortsätter att bli lite bättre ännu längre.",
 "hint_light_pollution": "Tänk på en natt på landet och en i stan.",
 "close_light_pollution_1": "En mörk himmel är värd att vara rädd om: för stjärnornas skull och för djuren som behöver natten.",
 "topic_myth_fact": "myt eller fakta",
 "talk_myth_fact_1": "Folk säger mycket om rymden. En del är sant, och en del är myter.",
 "talk_myth_fact_2": "Jag säger något, och du säger: myt eller fakta?",
 "opt_myth": "myt",
 "opt_fact": "fakta",
 "hint_myth_fact": "Fundera på om det verkligen kan vara så.",
 "q_myth_dark_side": "Månen har en mörk sida som aldrig får något solljus. {first} eller {second}?",
 "step_why_myth_dark_side": "Myt. Månen har en baksida som vi aldrig ser från jorden, men den får lika mycket solljus som framsidan.",
 "q_myth_great_wall": "Man kan se Kinesiska muren från månen. {first} eller {second}?",
 "step_why_myth_great_wall": "Myt. Muren är lång men mycket smal. Till och med från rymdstationen kan astronauterna knappt se den – och månen är tusen gånger längre bort.",
 "q_myth_seasons_distance": "Det är sommar för att jorden är närmare solen. {first} eller {second}?",
 "step_why_myth_seasons_distance": "Myt. Det beror på att jorden lutar. Jorden är faktiskt närmast solen i början av januari.",
 "q_myth_sun_star": "Solen är en stjärna. {first} eller {second}?",
 "step_why_myth_sun_star": "Fakta. Solen är en helt vanlig stjärna – den ser bara mycket större ut för att den är så nära.",
 "q_myth_same_face": "Månen visar oss alltid samma sida. {first} eller {second}?",
 "step_why_myth_same_face": "Fakta. Månen snurrar ett varv runt sig själv för varje gång den går runt jorden, så samma sida är alltid vänd mot oss.",
 "q_myth_space_silent": "Det finns inget ljud i rymden. {first} eller {second}?",
 "step_why_myth_space_silent": "Fakta. Ljud behöver luft eller något annat att färdas genom, och rymden är nästan tom. Smällarna i filmer är tillagda för skojs skull.",
 "q_myth_sign_personality": "Ditt stjärntecken bestämmer hur du är. {first} eller {second}?",
 "step_why_myth_sign_personality": "Myt. Många tycker att horoskop är kul, men när det har testats säger stjärntecken ingenting om hur människor är.",
 "q_myth_black_hole_vacuum": "Svarta hål suger in allt omkring sig som en dammsugare. {first} eller {second}?",
 "step_why_myth_black_hole_vacuum": "Myt. Långt från ett svart hål drar det precis som en stjärna som väger lika mycket. Saker kan gå runt det utan problem – man måste komma mycket nära för att falla in.",
 "q_myth_twinkle_air": "Stjärnor blinkar på grund av luften. {first} eller {second}?",
 "step_why_myth_twinkle_air": "Fakta. Luften ovanför oss rör sig hela tiden och böjer stjärnljuset lite. Sett från rymden blinkar stjärnorna inte.",
 "q_myth_venus_hotter": "Venus är varmare än Merkurius, fast Merkurius är närmare solen. {first} eller {second}?",
 "step_why_myth_venus_hotter": "Fakta. Venus tjocka luft av koldioxid håller kvar värmen – där är det över 460 grader, dag och natt.",
 "q_myth_north_star_brightest": "Polstjärnan är den ljusaste stjärnan på himlen. {first} eller {second}?",
 "step_why_myth_north_star_brightest": "Myt. Polstjärnan är ganska vanlig i ljusstyrka. Den är berömd för att den står still i norr, inte för att den lyser starkast – det gör Sirius.",
 "q_myth_old_light": "När du tittar på en stjärna ser du den som den såg ut för länge sedan. {first} eller {second}?",
 "step_why_myth_old_light": "Fakta. Ljuset har varit på väg i åratal, ibland i tusentals år. Du tittar tillbaka i tiden.",
 "close_myth_fact_1": "Bra tänkt! Det är alltid värt att fråga: hur vet vi det?"
})
F.update({
 "q_sun_sign.voc": [
  "stjärntecken",
  "stjärntecknet",
  "djurkretsen",
  "var står solen bland stjärnorna",
  "vilken stjärnbild står solen i",
  "horoskop"
 ],
 "topic_star_lives.voc": [
  "stjärnornas liv",
  "hur stjärnor föds",
  "supernovor",
  "vita dvärgar"
 ],
 "topic_galaxies.voc": [
  "galaxer och ljusår",
  "galaxer",
  "vintergatan",
  "ljusår",
  "andromeda"
 ],
 "topic_black_holes.voc": [
  "svarta hål",
  "svart hål"
 ],
 "topic_big_bang.voc": [
  "big bang",
  "universum"
 ],
 "topic_exoplanets.voc": [
  "planeter kring andra stjärnor",
  "exoplaneter",
  "exoplanet",
  "liv i rymden"
 ],
 "topic_star_signs.voc": [
  "stjärntecken",
  "djurkretsen",
  "astrologi",
  "horoskop"
 ],
 "topic_sky_coordinates.voc": [
  "att hitta på himlen",
  "hitta på himlen",
  "koordinater",
  "kikare",
  "teleskop"
 ],
 "topic_how_computed.voc": [
  "hur du räknar ut himlen",
  "hur du räknar",
  "astronomy engine"
 ],
 "topic_light_pollution.voc": [
  "ljusföroreningar",
  "mörk himmel"
 ],
 "topic_myth_fact.voc": [
  "myt eller fakta",
  "myter",
  "myt"
 ],
 "opt_in_clouds.voc": [
  "i moln",
  "moln",
  "gas och stoft"
 ],
 "opt_from_planets.voc": [
  "ur planeter",
  "planeter"
 ],
 "opt_white_dwarf.voc": [
  "en vit dvärg",
  "vit dvärg"
 ],
 "opt_black_hole.voc": [
  "ett svart hål",
  "svart hål"
 ],
 "opt_a_distance.voc": [
  "ett avstånd",
  "avstånd"
 ],
 "opt_a_time.voc": [
  "en tid",
  "tid"
 ],
 "opt_hundreds_of_billions.voc": [
  "hundratals miljarder",
  "miljarder"
 ],
 "opt_a_few_thousand.voc": [
  "några tusen",
  "tusen"
 ],
 "opt_shadow.voc": [
  "skuggan",
  "skugga",
  "glödande gas"
 ],
 "opt_inside.voc": [
  "inuti",
  "hur det ser ut inuti"
 ],
 "opt_about_14_billion.voc": [
  "14 miljarder",
  "fjorton miljarder",
  "miljarder år"
 ],
 "opt_about_6000.voc": [
  "6000",
  "sextusen",
  "6000 år"
 ],
 "opt_getting_bigger.voc": [
  "det blir större",
  "större",
  "utvidgas"
 ],
 "opt_staying_same.voc": [
  "lika stort",
  "det är lika stort"
 ],
 "opt_planet_other_star.voc": [
  "en planet kring en annan stjärna",
  "en planet",
  "planet"
 ],
 "opt_new_star.voc": [
  "en ny stjärna",
  "ny stjärna"
 ],
 "opt_star_dims.voc": [
  "svagare",
  "stjärnan blir svagare"
 ],
 "opt_photo_easy.voc": [
  "en bild",
  "bild",
  "tar en bild"
 ],
 "opt_ra_dec.voc": [
  "rektascension",
  "deklination",
  "rektascension och deklination"
 ],
 "opt_street_address.voc": [
  "riktningen från ditt hus",
  "riktningen",
  "huset"
 ],
 "opt_ten_degrees.voc": [
  "tio grader",
  "10 grader",
  "tio"
 ],
 "opt_one_degree.voc": [
  "en grad",
  "1 grad"
 ],
 "opt_calculates.voc": [
  "du räknar ut det",
  "räknar ut",
  "räknar",
  "banor"
 ],
 "opt_internet.voc": [
  "internet",
  "du frågar internet"
 ],
 "opt_arcminute.voc": [
  "en bågminut",
  "bågminut",
  "mycket exakt",
  "mycket bättre"
 ],
 "opt_rough.voc": [
  "ungefär",
  "bara ungefär"
 ],
 "opt_fewer.voc": [
  "färre",
  "mindre"
 ],
 "opt_more.voc": [
  "fler",
  "mer"
 ],
 "opt_twenty_minutes.voc": [
  "tjugo minuter",
  "20 minuter",
  "minuter"
 ],
 "opt_myth.voc": [
  "myt",
  "en myt",
  "falskt",
  "inte sant"
 ],
 "opt_fact.voc": [
  "fakta",
  "sant",
  "det är sant"
 ],
 "sign.intent": [
  "vad är mitt stjärntecken",
  "vilket stjärntecken är det nu",
  "var står solen bland stjärnorna",
  "vilken stjärnbild står solen i",
  "berätta om stjärntecknen",
  "vilket tecken är det nu"
 ],
 "find.intent": [
  "vad kan jag hitta på himlen i kväll",
  "nu går vi ut och hittar något på himlen",
  "hjälp mig att hitta något på himlen",
  "vad ska jag titta efter i kväll",
  "nu tittar vi på stjärnor"
 ]
})

# every way of asking for the star sign is also heard as the question
F["q_sun_sign.voc"] = list(dict.fromkeys(F["q_sun_sign.voc"] + F["sign.intent"]))
# horoscopes are the horoscope skill's – the star sign question never takes them
F["q_sun_sign.voc"] = [x for x in F["q_sun_sign.voc"] if "horo" not in x]


# NASA pictures and the calm starry screen – machine translated from English, not reviewed
TJ.update({
 "picture_blue_marble": "Här är jorden, så som astronauterna på Apollo 17 såg den på väg till månen.",
 "picture_earthrise": "Här går jorden upp över månen, sedd från Apollo 8 – de första människorna som flög runt månen.",
 "picture_pale_blue_dot": "Den pyttelilla pricken i ljusbandet är jorden, sedd av Voyager 1 från sex miljarder kilometers avstånd.",
 "picture_earth_mars": "Här är jorden och Mars bredvid varandra, ritade i samma skala. Mars är ungefär hälften så bred.",
 "picture_by": "Bild: {credit}",
 "calm_start": "Här är himlen över dig just nu. Den snurrar långsamt, precis som den riktiga. Säg stopp när du vill att den ska försvinna.",
 "calm_no_screen": "Stjärnhimlen behöver en skärm, och den här enheten har ingen."
})
F.update({"calm.intent": ["visa mig stjärnhimlen", "visa natthimlen", "stjärnhimmel", "sätt stjärnorna på skärmen"]})


# Milestone 5: the space station – machine translated from English, not reviewed
TJ.update({
 "title_iss": "Rymdstationen",
 "iss_off": "Jag kan hitta Internationella rymdstationen, men då måste jag hämta dess bana från internet en gång om dagen, och det är avstängt. En vuxen kan slå på det i kontrollpanelen under Rymdläraren.",
 "iss_no_orbit": "Jag kunde inte hämta rymdstationens bana just nu – kanske finns det inget internet. Försök igen senare.",
 "iss_none": "Du kan inte se rymdstationen härifrån de närmaste {days} dagarna: den flyger över när det är ljust eller medan den är i jordens skugga. Fråga mig igen om några dagar.",
 "iss_pass": "Du kan se Internationella rymdstationen klockan {time} {day}.",
 "iss_path": "Den dyker upp i {from_dir}, flyger {height} över himlen och försvinner i {to_dir}. Det tar ungefär {length}.",
 "iss_look": "Den ser ut som en ljus stjärna som rör sig lugnt över himlen – den blinkar inte. Det bor astronauter ombord.",
 "iss_more": "Den flyger över {n} gånger till de närmaste {days} dagarna."
})
F.update({"q_iss.voc": ["rymdstationen", "rymdstation", "iss", "när kan jag se rymdstationen", "när flyger rymdstationen över", "kan jag se rymdstationen i kväll", "var är rymdstationen"], "iss.intent": ["när kan jag se rymdstationen", "när flyger rymdstationen över", "kan jag se rymdstationen i kväll", "var är rymdstationen"]})
PANEL.update({"space.iss": "Internationella rymdstationen", "space.iss.hint": "Hitta rymdstationens passager. Hämtar stationens bana från CelesTrak (celestrak.org) en gång om dagen – inget om enheten eller platsen skickas – och hämtningen syns i nätverksloggen. Avstängt från början."})
TJ["iss_one_more"] = "Den flyger över en gång till de närmaste {days} dagarna."


# Milestone 6: what's happening in the sky – machine translated from English, not reviewed
TJ.update({
 "title_events": "Det här händer på himlen",
 "events_intro": "Det här händer på himlen de närmaste {days} dagarna.",
 "events_none": "Det händer inget särskilt på himlen de närmaste {days} dagarna – men planeterna och månen är alltid värda en titt.",
 "ev_opposition": "{Day} står {Planet} mitt emot solen: den är uppe hela natten och lyser starkast i år.",
 "ev_elong_evening": "{Day} står {Planet} längst från solen, så den är lätt att se lågt i väster efter solnedgången.",
 "ev_elong_morning": "{Day} står {Planet} längst från solen, så den är lätt att se lågt i öster före soluppgången.",
 "ev_pair": "{Day} står {Planet} och {other} nära varandra på himlen – bara {deg} grader isär.",
 "ev_moon_near": "{Day} står månen alldeles bredvid {Planet}.",
 "ev_supermoon": "{Day} är fullmånen en supermåne – närmare än vanligt, ungefär {km} kilometer bort, och lite större och ljusare.",
 "ev_equinox": "{Day} är det dagjämning: dag och natt är lika långa överallt på jorden.",
 "ev_solstice_long": "{Day} är det solstånd och årets längsta dag här.",
 "ev_solstice_short": "{Day} är det solstånd och årets kortaste dag här – sedan blir dagarna längre.",
 "ev_eclipse_moon": "{Day} är det en månförmörkelse som syns härifrån – fråga mig om förmörkelser för att höra mer.",
 "ev_eclipse_sun": "{Day} är det en solförmörkelse som syns härifrån – titta aldrig rakt mot solen. Fråga mig om förmörkelser för att höra mer.",
 "ev_shower": "{Day} är meteorsvärmen {shower} som starkast."
})
F.update({"q_events.voc": ["vad händer på himlen den här månaden", "vad händer snart på himlen", "något spännande på himlen", "händelser på himlen"], "events.intent": ["vad händer på himlen den här månaden", "vad händer snart på himlen", "något spännande på himlen", "händelser på himlen"]})


# Milestone 6: launches, people in space, live and the probes – machine translated from English, not reviewed
TJ.update({
 "title_launches": "Uppskjutningar och landningar",
 "title_people": "Vem är i rymden",
 "title_live": "Live från rymden",
 "title_probes": "Sonderna därute",
 "news_off": "Jag kan berätta om uppskjutningar, landningar och vem som är i rymden, men då måste jag hämta det från internet, och det är avstängt. En vuxen kan slå på det i kontrollpanelen under Rymdläraren.",
 "news_no_net": "Jag kunde inte hämta nyheter från rymden just nu – kanske finns det inget internet. Försök igen senare.",
 "news_source": "Från Launch Library 2 av The Space Devs.",
 "launch_exact": "{Day} klockan {time} lyfter en {rocket} från {where} med {mission}.",
 "launch_day": "{Day} ska en {rocket} lyfta från {where} med {mission} – tiden är inte bestämd än.",
 "launch_crewed": "Det finns människor ombord!",
 "happening": "{Day}: {name}.",
 "people_count": "Det är {n} människor i rymden just nu.",
 "people_iss": "På Internationella rymdstationen: {names}.",
 "people_tiangong": "På den kinesiska rymdstationen Tiangong: {names}.",
 "live_now": "Live just nu: {name}.",
 "live_next": "Nästa sak som sänds live är {Day} klockan {time}: {name}.",
 "live_none": "Jag känner inte till något som sänds live från rymden de närmaste dagarna.",
 "live_where": "Du kan se sändningarna på nätet, till exempel på NASA+ eller rymdorganisationernas YouTube-kanaler.",
 "probes_off": "Jag kan berätta hur långt bort Voyager och de andra sonderna är, men då måste jag hämta det från NASA en gång om dagen, och det är avstängt. En vuxen kan slå på det i kontrollpanelen. Mars kan jag räkna ut själv:",
 "probes_no_net": "Jag kunde inte hämta var sonderna är just nu – kanske finns det inget internet. Försök igen senare.",
 "probes_source": "Avstånden räknas ut av NASA/JPL:s Horizons.",
 "probes_more": "Det finns fler därute – fråga mig om Juice, Psyche, Parker Solar Probe eller James Webb-teleskopet.",
 "probe_where": "{probe} är {dist} från jorden – radiosignalerna tar {light} att nå hit.",
 "probe_mars": "Mars är {dist} från jorden just nu. Där kör robotarna Perseverance och Curiosity omkring, och deras radiosignaler tar {light} att nå hit.",
 "probe_voyager_1_what": "Voyager 1 sköts upp 1977. Den är det mest avlägsna människor någonsin har byggt, och den har lämnat solens bubbla.",
 "probe_voyager_2_what": "Voyager 2 sköts också upp 1977. Den är den enda sond som har besökt Uranus och Neptunus.",
 "probe_new_horizons_what": "New Horizons flög förbi Pluto 2015 och tog de första närbilderna av den.",
 "probe_europa_clipper_what": "Europa Clipper sköts upp 2024. Den är på väg till Jupiters måne Europa, som har ett hav under isen.",
 "probe_juice_what": "Juice är Europas sond till Jupiters ismånar. Den sköts upp 2023.",
 "probe_psyche_what": "Psyche är på väg till en asteroid som kanske är gjord av metall. Den sköts upp 2023.",
 "probe_parker_what": "Parker Solar Probe flyger närmare solen än något före den – och snabbare än något människor har byggt.",
 "probe_jwst_what": "James Webb-rymdteleskopet tittar på de första galaxerna och på planeter kring andra stjärnor. Det sköts upp 2021.",
 "probe_name_voyager_1": "Voyager 1",
 "probe_name_voyager_2": "Voyager 2",
 "probe_name_new_horizons": "New Horizons",
 "probe_name_europa_clipper": "Europa Clipper",
 "probe_name_juice": "Juice",
 "probe_name_psyche": "Psyche",
 "probe_name_parker": "Parker Solar Probe",
 "probe_name_jwst": "James Webb-teleskopet",
 "dist_billion": "{n} miljarder kilometer",
 "dist_million": "{n} miljoner kilometer",
 "decimal_sep": ",",
 "dur_seconds": "{n} sekunder"
})
F.update({"q_launches.voc": ["uppskjutning", "uppskjutningar", "nästa uppskjutning", "landningar", "rymdpromenad", "nyheter från rymden"], "q_people.voc": ["vem är i rymden", "vem är på rymdstationen", "hur många människor är i rymden"], "q_live.voc": ["nasa tv", "nasa live", "live från rymden"], "q_probes.voc": ["rymdsonder", "sonder", "voyager", "new horizons", "europa clipper", "parker solar probe", "james webb", "hur långt är det till mars", "perseverance", "curiosity", "marsrover"], "probe_voyager_1.voc": ["voyager 1", "voyager ett"], "probe_voyager_2.voc": ["voyager 2", "voyager två"], "probe_new_horizons.voc": ["new horizons"], "probe_europa_clipper.voc": ["europa clipper"], "probe_juice.voc": ["juice"], "probe_psyche.voc": ["psyche"], "probe_parker.voc": ["parker"], "probe_jwst.voc": ["james webb", "webbteleskopet", "jwst"], "probe_mars.voc": ["perseverance", "curiosity", "marsrover", "hur långt är det till mars", "hur långt bort är mars"], "launches.intent": ["när är nästa raketuppskjutning", "vad händer i rymden", "berätta om raketuppskjutningar", "finns det några rymdpromenader"], "people.intent": ["vem är i rymden just nu", "vem är på rymdstationen", "hur många människor är i rymden"], "live.intent": ["vad sänder nasa tv", "sänds det något live från rymden", "vad sänder nasa"], "probes.intent": ["var är voyager 1", "var är rymdsonderna", "hur långt bort är voyager", "hur långt är det till mars"]})
PANEL.update({"space.news": "Uppskjutningar, landningar och vem som är i rymden", "space.news.hint": "Hämtar raketuppskjutningar, landningar, rymdpromenader, livesändningar och vem som är i rymden från Launch Library 2 (thespacedevs.com) och sparar dem några timmar – inget om enheten eller platsen skickas, och hämtningarna syns i nätverksloggen. Avstängt från början.", "space.probes": "Sonderna därute", "space.probes.hint": "Hämtar hur långt bort Voyager och de andra sonderna är från NASA/JPL:s Horizons (ssd.jpl.nasa.gov) en gång om dagen – inget om enheten eller platsen skickas, och hämtningarna syns i nätverksloggen. Avstängt från början."})

# every sentence of the intent files is also heard as the question itself
for _v, _i in (("q_launches.voc", "launches.intent"), ("q_people.voc", "people.intent"),
               ("q_live.voc", "live.intent"), ("q_probes.voc", "probes.intent")):
    F[_v] = F[_v] + [x for x in F[_i] if x not in F[_v]]
