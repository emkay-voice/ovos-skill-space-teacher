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
