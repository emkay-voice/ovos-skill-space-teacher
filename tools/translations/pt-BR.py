"""Portuguese (Brazil) – machine translated from English, not reviewed (review.json).
Starts from pt-PT and changes what Brazil says differently (você, Vênus, Netuno …)."""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("pt_PT_base", Path(__file__).with_name("pt-PT.py"))
_pt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_pt)

SKILL = {"name": "Professor do espaço",
         "description": "O céu onde você está, por voz: o que dá para ver hoje à noite, o nascer e o pôr do sol, a fase da Lua e a próxima lua cheia, os planetas, as estrelas cadentes e os eclipses – calculado no aparelho para o seu lugar e a sua hora, sem internet. Os textos ainda não foram revisados por um astrônomo nem por um professor de ciências.",
         "examples": ["O que eu posso ver no céu hoje à noite?", "Que horas o sol se põe?", "Quando é a próxima lua cheia?",
                      "Dá para ver Júpiter hoje à noite?", "Quando tem estrelas cadentes?", "Quando é o próximo eclipse do Sol?"]}
PANEL = {"space.title": "Professor do espaço",
         "space.intro": "O céu onde você está. Pergunte “o que eu posso ver no céu hoje à noite?”, “que horas o sol se põe?”, “quando é lua cheia?”, “dá para ver Júpiter hoje à noite?”, “quando tem estrelas cadentes?” ou “quando é o próximo eclipse?”. Tudo é calculado neste aparelho para o lugar dele e a hora atual – nada é buscado na internet. Mais para frente vêm lições sobre os planetas, as estrelas e o universo, e um mapa do céu.",
         "space.not_reviewed": "Os textos ainda não foram lidos por um astrônomo nem por um professor de ciências, e 12 dos 14 idiomas são tradução automática. É uma versão alfa: leia o guia e avise a gente se algo estiver errado. A loja do Emkay marca como não revisado.",
         "space.place": "O lugar é a localização deste aparelho (Localização nas configurações). Sem localização – ou com a padrão do OpenVoiceOS, Lawrence no Kansas, que ninguém escolheu – o professor diz que não sabe onde você está, em vez de responder para o céu errado. Nada sobre onde você mora ou olha é guardado."}
TJ = dict(_pt.TJ)
TJ.update({
 "lessons_later": "Minhas lições sobre o espaço ainda não estão prontas. Mas você já pode me perguntar o que tem no céu hoje à noite, quando o sol se põe, quando é lua cheia ou quando tem estrelas cadentes.",
 "title_no_place": "Onde você está?",
 "no_place": "Não sei onde você está, então não consigo calcular o seu céu – o céu parece diferente de cada lugar da Terra. Coloque a sua cidade no painel de controle, em Localização, e aí eu posso te contar.",
 "dir_n": "ao norte", "dir_ne": "a nordeste", "dir_e": "a leste", "dir_se": "a sudeste", "dir_s": "ao sul",
 "dir_sw": "a sudoeste", "dir_w": "a oeste", "dir_nw": "a noroeste",
 "name_mercury": "Mercúrio", "name_venus": "Vênus", "name_uranus": "Urano", "name_neptune": "Netuno",
 "sun_set": "O sol se põe às {time} {day}.",
 "sun_set_past": "O sol se pôs às {time} hoje.",
 "sun_set_next": "Amanhã ele se põe às {time}.",
 "sun_times": "O sol nasce às {rise} e se põe às {set}.",
 "sun_up_all": "O sol não se põe {day} – aqui é o sol da meia-noite.",
 "sun_down_all": "O sol não nasce {day} – aqui é a noite polar.",
 "moon_is_waxing_crescent": "A Lua é um crescente fino que está crescendo – {lit} por cento dela está iluminada.",
 "moon_is_first_quarter": "A Lua está em quarto crescente: metade está iluminada, e ela está crescendo.",
 "moon_is_waxing_gibbous": "A Lua está crescendo e quase cheia – {lit} por cento dela está iluminada.",
 "moon_is_waning_gibbous": "A Lua acabou de ficar cheia e está diminuindo – {lit} por cento dela está iluminada.",
 "moon_is_last_quarter": "A Lua está em quarto minguante: metade está iluminada, e ela está minguando.",
 "moon_is_waning_crescent": "A Lua é um crescente fino que está diminuindo – {lit} por cento dela está iluminada.",
 "moon_not_up": "Ela não está no céu enquanto está escuro hoje à noite.",
 "new_next": "A próxima lua nova é {day} às {time}. Aí não dá para ver a Lua.",
 "new_next_night": "A próxima lua nova é de madrugada, {day}, às {time}. Aí não dá para ver a Lua.",
 "planets_intro": "Planetas que você pode ver hoje à noite a olho nu:",
 "planets_intro_one": "Um planeta que você pode ver hoje à noite a olho nu:",
 "planets_none": "Nenhum dos planetas brilhantes está no céu enquanto está escuro hoje à noite.",
 "planet_all": "{Planet} aparece a noite toda: {dir} {at_start}, e no ponto mais alto {best_dir} por volta das {best}.",
 "planet_morning": "{Planet} só aparece tarde da noite: {dir} a partir das {first}, mais ou menos, até clarear.",
 "planet_middle": "{Planet} aparece mais ou menos das {first} às {last}, no ponto mais alto {best_dir}.",
 "note_saturn": "Parece amarelado – com um telescópio dá para ver os anéis dele.",
 "planet_not_sun": "Você não consegue ver {planet} hoje à noite – agora ele está perto demais do Sol no céu e some na luz dele.",
 "planet_not_day": "Você não consegue ver {planet} hoje à noite – ele só está no céu de dia.",
 "planet_faint": "{Planet} é fraco demais para ver a olho nu. Você precisa de binóculos ou de um telescópio – e saber exatamente para onde olhar.",
 "planet_earth": "Olhe para baixo – você está em cima dela!",
 "clouds": "Se o céu estiver limpo, claro – as nuvens eu não consigo ver.",
 "title_tonight": "O céu hoje à noite",
 "tonight_sun_sets": "O sol se põe às {set}, e a partir das {dark}, mais ou menos, já fica escuro o bastante para ver os planetas.",
 "tonight_sun_was": "O sol se pôs às {set}, e a partir das {dark}, mais ou menos, já fica escuro o bastante para ver os planetas.",
 "tonight_dark_now": "Agora está escuro, e vai continuar escuro até umas {end}.",
 "tonight_not_dark": "Hoje à noite não fica escuro de verdade aqui – a noite de verão é clara demais para ver os planetas.",
 "tonight_meteors_peak": "E hoje à noite é a melhor noite para as {shower}: estrelas cadentes! A maioria passa no fim da noite e depois da meia-noite.",
 "tonight_meteors_soon": "E fique de olho nas estrelas cadentes: as {shower} estão no auge na noite de {night}.",
 "shower_orionids": "Oriônidas", "shower_leonids": "Leônidas",
 "meteors_active": "As {shower} estão acontecendo agora, e estão no auge na noite de {night}.",
 "meteors_rate": "Debaixo de um céu bem escuro, longe das luzes da cidade, dá para ver no máximo umas {n} por hora. Perto de uma cidade a gente vê menos.",
 "meteors_evening": "Olhe a partir do começo da noite – a maioria passa depois da meia-noite.",
 "meteors_south": "Daqui elas ficam baixas no céu, então a gente vê menos do que mais ao sul.",
 "meteors_moon_bright": "A Lua está bem brilhante nessa noite, então você vai ver menos.",
 "meteors_moon_dark": "A Lua está pequena ou fora do céu nessa noite – bom para estrelas cadentes.",
 "meteors_what": "Estrelas cadentes são grãozinhos de poeira de cometas que queimam lá no alto do ar.",
 "eclipse_moon_safe": "Dá para olhar um eclipse da Lua a olho nu – é totalmente seguro.",
 "eclipse_sun_safe": "Nunca olhe direto para o Sol – nem com óculos escuros. Use óculos de eclipse de verdade, ou faça uma câmara escura com uma caixa.",
})
F = dict(_pt.F)
F.update({
 "q_tonight.voc": ["céu de hoje à noite", "o que eu posso ver no céu hoje à noite", "o que posso ver no céu hoje à noite", "o que tem no céu hoje à noite",
                   "o céu hoje à noite", "o céu noturno", "o que eu posso ver no céu", "o que tem no céu agora"],
 "q_see.voc": ["posso ver", "dá para ver", "onde está", "onde posso ver", "quando posso ver"],
 "q_planets.voc": ["que planetas eu posso ver", "que planetas posso ver", "planetas hoje à noite", "que planetas tem no céu",
                   "planetas no céu"],
 "q_moon_phase.voc": ["fase da lua", "fase lunar", "em que fase está a lua", "qual a fase da lua", "como está a lua",
                      "a lua está crescendo", "a lua está minguando"],
 "q_meteors.voc": ["estrela cadente", "estrelas cadentes", "chuva de estrelas", "chuva de meteoros", "meteoros", "gemínidas",
                   "perseidas", "quadrântidas", "líridas", "oriônidas", "leônidas", "úrsidas"],
 "day_today.voc": ["hoje", "hoje à noite"],
 "name_venus.voc": ["vênus", "venus"], "name_uranus.voc": ["urano"], "name_neptune.voc": ["netuno"],
 "shower_orionids.voc": ["oriônidas"], "shower_leonids.voc": ["leônidas"],
 "tonight.intent": ["o que eu posso ver no céu hoje à noite", "o que tem no céu hoje à noite", "me fala do céu de hoje à noite",
                    "o que dá para ver no céu noturno", "o que tem no céu agora"],
 "sun.intent": ["que horas o sol se põe", "que horas o sol nasce", "quando é o pôr do sol", "quando é o nascer do sol",
                "que horas o sol se põe amanhã", "quanto dura o dia hoje", "quando escurece"],
 "planets.intent": ["que planetas eu posso ver hoje à noite", "que planetas tem no céu",
                    "dá para ver (júpiter|vênus|marte|saturno|mercúrio) hoje à noite", "onde está (júpiter|vênus|marte|saturno|mercúrio)"],
 "meteors.intent": ["quando tem estrelas cadentes", "quando é a próxima chuva de estrelas", "tem estrelas cadentes hoje à noite",
                    "quando são as (gemínidas|perseidas|quadrântidas|líridas|oriônidas|leônidas)"],
 "moon.intent": ["em que fase está a lua", "quando é lua cheia", "quando é a próxima lua cheia", "quando é lua nova",
                 "onde está a lua", "quando a lua nasce", "hoje é lua cheia"],
 "q_explain.voc": ["o que é", "o que acontece", "por que", "como acontece", "como ocorre", "explique", "explica"],
 "eclipse.intent": ["quando é o próximo eclipse", "quando é o próximo eclipse do sol", "quando é o próximo eclipse da lua",
                    "quando eu posso ver um eclipse", "quando tem lua de sangue", "o que é um eclipse do sol", "o que é um eclipse da lua", "por que acontece um eclipse do sol", "como acontece um eclipse da lua"],
})


# Milestone 2: the star map – machine translated from English, not reviewed
TJ.update({
 "title_map": "Mapa do céu",
 "map_n": "N",
 "map_e": "E",
 "map_s": "S",
 "map_w": "O",
 "name_star_polaris": "a Estrela Polar",
 "map_intro_now": "Aqui está o céu sobre {place} agora, às {time}. O centro do mapa fica bem em cima de você, e a borda é o horizonte.",
 "map_intro_later": "Aqui está o céu sobre {place} hoje à noite às {time}, quando já está escuro. O centro do mapa fica bem em cima de você, e a borda é o horizonte.",
 "map_hold": "Segure a tela acima da cabeça com a parte de cima virada para o norte – assim o mapa combina com o céu.",
 "map_planet": "{Planet} é o ponto brilhante, {height} {dir}.",
 "map_figure": "Procure {con}, {height} {dir}.",
 "qa_offer_map": "Quer ver no mapa do céu?",
 "planet_in": "Agora {planet} está na constelação: {con}.",
 "con_UMa": "a Ursa Maior",
 "con_UMi": "a Ursa Menor",
 "con_Cas": "Cassiopeia",
 "con_Cep": "Cefeu",
 "con_Ori": "Órion",
 "con_Cyg": "o Cisne",
 "con_Lyr": "a Lira",
 "con_Aql": "a Águia",
 "con_Leo": "o Leão",
 "con_Tau": "o Touro",
 "con_Gem": "Gêmeos",
 "con_CMa": "o Cão Maior",
 "con_CMi": "o Cão Menor",
 "con_Sco": "o Escorpião",
 "con_Boo": "o Boieiro",
 "con_CrB": "a Coroa Boreal",
 "con_Per": "Perseu",
 "con_And": "Andrômeda",
 "con_Peg": "Pégaso",
 "con_Aur": "o Cocheiro",
 "con_Sgr": "o Sagitário",
 "con_Vir": "a Virgem",
 "con_Lib": "a Balança",
 "con_Cnc": "Câncer",
 "con_Ari": "Áries",
 "con_Psc": "os Peixes",
 "con_Aqr": "o Aquário",
 "con_Cap": "o Capricórnio",
 "con_Cru": "o Cruzeiro do Sul",
 "con_Cen": "o Centauro",
 "con_Oph": "o Ofiúco",
 "con_Cet": "a Baleia"
})
F.update({
 "q_map.voc": [
  "mapa do céu",
  "que constelações eu posso ver",
  "constelações hoje à noite",
  "me mostra as estrelas",
  "me mostra o céu"
 ],
 "map.intent": [
  "me mostra o mapa do céu",
  "me mostra as estrelas",
  "me mostra o céu",
  "que constelações eu posso ver hoje à noite",
  "abre o mapa do céu"
 ]
})


# Milestone 3: the lessons – machine translated from English, not reviewed
TJ.pop("lessons_later", None)
TJ.update({
 "step_why_who_moves": "A Terra gira. A gente não sente porque gira junto com ela – como num trem que anda macio, você não percebe que ele está se mexendo.",
 "talk_moon_phases_1": "A Lua não brilha sozinha. É uma grande bola de rocha cinza iluminada pelo sol.",
 "step_why_moon_light": "É luz do sol. A Lua é como um grande espelho cinza e poeirento que nos manda um pouco da luz do sol.",
 "talk_planets_order_2": "Mercúrio, Vênus, a Terra, Marte – e depois os grandes: Júpiter, Saturno, Urano e Netuno.",
 "step_why_closest_planet": "Mercúrio é o mais próximo. Dá a volta ao sol em apenas 88 dias. Netuno é o mais distante e demora 165 anos.",
 "step_why_our_planet": "Vivemos na Terra, o terceiro planeta a partir do sol – nem quente demais nem frio demais, com água e ar.",
 "hint_planets_order": "Mercúrio, Vênus, a Terra, Marte …",
 "close_planets_order_1": "Você consegue dizer todos? Mercúrio, Vênus, a Terra, Marte, Júpiter, Saturno, Urano, Netuno.",
 "talk_stars_suns_2": "Algumas são muito maiores que o sol, outras menores. A luz delas viajou muitos anos até chegar aos seus olhos.",
 "talk_solar_system_1": "O sistema solar é o sol e tudo o que gira em volta dele: oito planetas, as luas deles e muitas coisas menores.",
 "talk_solar_system_2": "Os quatro planetas de dentro são de rocha. Júpiter, Saturno, Urano e Netuno são gigantes de gás e gelo, e todos os quatro têm anéis.",
 "step_why_jupiter_made": "Principalmente de gás – hidrogênio e hélio, como o sol. Você não consegue ficar em pé em Júpiter: não tem onde pisar.",
 "talk_seasons_1": "A Terra está um pouquinho inclinada – como um pião que tomba para um lado.",
 "opt_eclipse_glasses": "óculos de eclipse de verdade",
 "step_why_solar_look": "Só com óculos de eclipse de verdade ou com uma câmara escura de orifício. Óculos de sol não protegem os olhos – nunca olhe direto para o sol.",
 "opt_real_stars": "sim, uma estrela de verdade",
 "step_why_are_stars": "É um grão de poeira. Uma estrela de verdade é um sol, muito maior do que a Terra – não pode cair.",
 "opt_about_100_km": "a uns 100 quilômetros",
 "step_why_how_high": "A uns 100 quilômetros – muito mais alto do que voam os aviões. Quase nunca chegam ao chão.",
 "talk_constellations_2": "Hoje há 88, e cobrem o céu todo como as peças de um quebra-cabeça.",
 "talk_spaceflight_1": "Para chegar ao espaço, um foguete tem que ir muito rápido – uns 28 000 quilômetros por hora.",
 "talk_spaceflight_2": "A Estação Espacial Internacional gira em volta da Terra a uns 400 quilômetros de altura, com astronautas lá dentro.",
 "talk_spaceflight_3": "Ninguém foi a Marte ainda. Mas robôs com rodas, chamados rovers, andam por lá e mandam fotos para a gente.",
 "opt_a_billion": "um bilhão",
 "hint_jupiter_earths": "Júpiter é grande, mas muito menor do que o sol.",
 "step_why_walk_moon": "Uns {walk_years} anos, dia e noite. A Lua está a 384 000 quilômetros.",
 "hint_light_sun": "A luz é a coisa mais rápida que existe, e o sol está a 150 milhões de quilômetros.",
 "opt_km_384": "384 quilômetros",
 "opt_km_384_thousand": "384 mil quilômetros",
 "opt_km_384_million": "384 milhões de quilômetros",
 "step_why_moon_distance": "Uns 384 mil quilômetros. Caberiam trinta Terras em fila entre nós e a Lua.",
 "opt_km_150_thousand": "150 mil quilômetros",
 "opt_km_150_million": "150 milhões de quilômetros",
 "opt_km_150_billion": "150 bilhões de quilômetros",
 "step_why_sun_distance": "Uns 150 milhões de quilômetros. Um avião levaria uns 20 anos para chegar lá.",
 "close_how_big_1": "O espaço é enorme – e nós somos só um pedacinho dele.",
 "hint_planet_biggest": "É um gigante gasoso, o quinto a partir do sol.",
 "step_why_planet_closest": "É Mercúrio – o planeta menor e o mais rápido à volta do sol.",
 "step_why_planet_hottest": "É Vênus. As nuvens grossas guardam o calor, por isso é ainda mais quente do que Mercúrio.",
 "step_why_planet_on_its_side": "É Urano – provavelmente alguma coisa grande bateu nele muito tempo atrás.",
 "hint_planet_on_its_side": "É um gigante de gelo, o sétimo a partir do sol.",
 "step_why_planet_farthest": "É Netuno. Ele leva 165 anos para dar uma volta no sol.",
 "step_why_planet_backwards": "É Vênus – e gira tão devagar que um dia lá dura mais do que o seu ano.",
 "q_planet_volcano": "Este planeta tem o maior vulcão do sistema solar, quase três vezes mais alto do que o Everest. É {first}, {second} ou {third}?",
 "step_why_planet_windy": "É Netuno – lá o vento sopra a mais de 2000 quilômetros por hora.",
 "close_which_planet_1": "Boa, acertou! Me pergunte «dá para ver Júpiter hoje à noite?» e talvez você veja um de verdade.",
 "topic_unknown": "Ainda não conheço esse tema. Posso te ensinar {topics}.",
 "talk_day_night_2": "Mas o sol não gira em volta da gente. É a Terra que gira – como um pião grande e lento.",
 "talk_day_night_3": "Quando o seu lado da Terra se vira para o sol, é dia. Quando se vira para o outro lado, é noite.",
 "hint_day_night": "Pense no que acontece de uma manhã para a outra.",
 "close_day_night_1": "Então o sol está parado, e somos nós que giramos – o tempo todo, até enquanto você dorme.",
 "talk_moon_phases_2": "A Lua gira em volta da Terra. No caminho, a gente vê mais ou menos do lado que o sol ilumina.",
 "close_moon_phases_1": "Me pergunte hoje à noite como está a Lua e eu te digo em que fase ela está.",
 "talk_planets_order_1": "Oito planetas giram em volta do sol. Aqui estão eles, começando pelo mais próximo:",
 "talk_stars_suns_3": "No norte tem uma estrela que fica no mesmo lugar a noite toda: a estrela Polar. A Ursa Maior aponta para ela.",
 "opt_small_lamp": "uma lampadinha no céu",
 "q_north_star": "A estrela Polar se mexe no céu durante a noite: {first} ou {second}?",
 "opt_moves": "se mexe",
 "step_why_north_star": "Fica parada. Ela está bem em cima do polo norte da Terra, então o céu todo parece girar em volta dela.",
 "close_stars_suns_1": "Numa noite limpa, procure as estrelas da Ursa Maior – e siga as duas estrelas da frente para cima até a Polar.",
 "talk_solar_system_3": "Entre Marte e Júpiter tem um monte de rochas chamadas asteroides. E bem longe tem cometas: bolas de gelo e poeira.",
 "talk_solar_system_4": "Quando um cometa chega perto do sol, o gelo esquenta e aparece nele uma cauda comprida e brilhante.",
 "hint_solar_system": "Pense nos planetas gigantes e no frio lá longe.",
 "close_solar_system_1": "Experimente «que planeta?» – eu te dou uma pista e você adivinha o planeta.",
 "q_why_summer": "Por que é verão: {first} ou {second}?",
 "opt_tilt": "a Terra se inclina para o sol",
 "talk_seasons_2": "No verão, a nossa metade da Terra se inclina para o sol. O sol sobe alto, os dias são longos e faz calor.",
 "talk_seasons_3": "No inverno, a nossa metade se inclina para o outro lado. O sol fica baixo, e os dias são curtos e frios.",
 "q_south_summer": "É verão na Austrália quando aqui é inverno: {first} ou {second}?",
 "step_why_south_summer": "Sim! Quando a nossa metade se afasta do sol, a metade sul se inclina para ele. Na Austrália, o Natal é no verão.",
 "hint_seasons": "Pense em como a Terra está inclinada.",
 "talk_eclipses_1": "Às vezes o sol, a Terra e a Lua ficam bem em linha. Aí acontece um eclipse.",
 "talk_eclipses_3": "Num eclipse do sol, a Lua passa na frente do sol e cobre ele – um pouco ou todo.",
 "close_eclipses_1": "Me pergunte «quando é o próximo eclipse?» e eu te conto do próximo que dá para ver daqui.",
 "talk_shooting_stars_2": "Ele entra no ar tão rápido que fica em brasa e queima, bem lá no alto.",
 "q_how_high": "Em que altura uma estrela cadente queima: {first} ou {second}?",
 "hint_shooting_stars": "Pense em como ele é pequenininho.",
 "close_shooting_stars_1": "Me pergunte «quando tem estrelas cadentes?» e eu te conto da próxima grande chuva.",
 "talk_constellations_1": "Muito tempo atrás, as pessoas viam desenhos nas estrelas: um urso, um caçador, um cisne. A gente chama de constelações.",
 "talk_constellations_3": "As sete estrelas brilhantes da Ursa Maior formam uma figura bem conhecida, que lembra uma panela.",
 "opt_pointer_stars": "as duas estrelas da frente da Ursa Maior",
 "step_why_find_north": "Siga para cima as duas estrelas da frente da Ursa Maior. A Polar não é a estrela mais brilhante – mas ela não se mexe.",
 "hint_constellations": "A Ursa Maior pode te ajudar.",
 "close_constellations_1": "Diga «me mostra o mapa do céu» e eu te mostro as constelações em cima de você hoje à noite.",
 "q_iss_round": "Quanto tempo a estação espacial leva para dar a volta na Terra: {first} ou {second}?",
 "step_why_iss_round": "Mais ou menos uma hora e meia. Os astronautas veem o sol nascer e se pôr 16 vezes por dia.",
 "close_spaceflight_1": "Quem sabe um dia alguém da sua turma vai para Marte.",
 "talk_how_big_1": "O espaço é tão grande que é difícil imaginar. Vamos tentar com umas adivinhações.",
 "talk_how_big_2": "Eu pergunto e você escolhe uma de três respostas.",
 "q_one_turn": "Quanto tempo a Terra leva para dar uma volta em torno de si mesma: {first} ou {second}?",
 "step_why_one_turn": "Uma volta dura um dia – 24 horas. Um ano é o tempo que a Terra leva para dar a volta inteira no sol.",
 "q_walk_moon": "Se você pudesse ir a pé até a Lua sem parar, quanto tempo levaria: {first}, {second} ou {third}?",
 "q_light_sun": "Quanto tempo a luz do sol leva para chegar até nós: {first}, {second} ou {third}?",
 "step_why_light_sun": "{sun_minutes} minutos e {sun_seconds} segundos. Quando você vê o sol, vê ele como era 8 minutos atrás.",
 "q_light_moon": "Quanto tempo a luz da Lua leva para chegar até nós: {first}, {second} ou {third}?",
 "step_why_light_moon": "Pouco mais de um segundo. Nesse segundo, a luz poderia dar sete voltas na Terra.",
 "hint_moon_distance": "Os astronautas levaram três dias para chegar lá voando.",
 "q_mars_age": "Um ano em Marte dura quase dois dos nossos. Se você tem {age} anos na Terra, quantos anos você tem em Marte: {first}, {second} ou {third}?",
 "step_why_mars_age": "Uns {answer}. Marte leva 687 dias para dar a volta no sol, então lá a gente faz menos aniversários.",
 "hint_mars_age": "Um ano marciano é mais longo, então você tem menos.",
 "talk_which_planet_1": "Estou pensando num planeta. Eu te dou uma pista e você adivinha qual é.",
 "hint_planet_red": "Tem robôs andando por lá.",
 "q_planet_home": "Este planeta tem água, ar – e você! É {first}, {second} ou {third}?",
 "hint_planet_home": "Olhe para baixo.",
 "hint_planet_short_year": "Pense no que está mais perto do sol.",
 "q_planet_farthest": "Este planeta é o mais distante do sol. É {first}, {second} ou {third}?",
 "step_why_mars_drivers": "Robôs. Pessoas já andaram na Lua, mas nunca em Marte – a viagem levaria mais de meio ano."
})
F.update({
 "topic_spaceflight.voc": [
  "as viagens espaciais",
  "foguetes",
  "astronautas"
 ],
 "opt_moves.voc": [
  "se mexe",
  "mexe"
 ],
 "opt_tilt.voc": [
  "se inclina",
  "inclinada"
 ],
 "opt_small_lamp.voc": [
  "uma lampadinha",
  "lâmpada"
 ],
 "opt_pointer_stars.voc": [
  "a ursa maior",
  "estrelas da frente"
 ],
 "opt_km_384.voc": [
  "384 quilômetros",
  "só 384"
 ],
 "opt_about_100_km.voc": [
  "100 quilômetros",
  "cem quilômetros"
 ],
 "opt_km_150_billion.voc": [
  "150 bilhões",
  "bilhões"
 ],
 "opt_a_billion.voc": [
  "um bilhão",
  "bilhão"
 ],
 "lesson.intent": [
  "me ensina sobre o espaço",
  "me ensina astronomia",
  "começa o professor do espaço",
  "me ensina {topic}",
  "vamos falar de {topic}",
  "quero aprender {topic}",
  "vamos jogar {topic}"
 ]
})

PANEL["space.intro"] = "O céu onde você está. Pergunte “o que eu posso ver no céu hoje à noite?”, “que horas o sol se põe?”, “quando é lua cheia?”, “dá para ver Júpiter hoje à noite?”, “quando tem estrelas cadentes?” ou “quando é o próximo eclipse?”. Tudo é calculado neste aparelho para o lugar dele e a hora atual – nada é buscado na internet. Diga «me mostra o mapa do céu» para ver o céu em cima de você, e «me ensina sobre o espaço» para lições e pequenas adivinhações sobre o dia e a noite, a Lua, os planetas, as estrelas e o tamanho de tudo."


# Milestone 4: levels 3 and 4, star signs, myth or fact, find it tonight – machine translated from English, not reviewed
TJ.update({
 "find_hint_moon": "Talvez ela esteja atrás de uma casa ou de uma árvore. Mude um pouquinho de lugar ou olhe de novo mais tarde.",
 "talk_star_lives_2": "Uma estrela como o Sol brilha por cerca de dez bilhões de anos. O nosso Sol está mais ou menos na metade.",
 "step_why_star_born": "Em nuvens de gás e poeira. A gravidade junta o gás até que no centro fica tão quente e denso que o hidrogênio se funde em hélio – e a estrela brilha.",
 "step_why_sun_end": "Numa anã branca. O Sol é leve demais para se tornar um buraco negro – é preciso uma estrela muitas vezes mais pesada. E isso só vai acontecer daqui a cerca de cinco bilhões de anos.",
 "talk_galaxies_3": "Lá fora, as distâncias medem-se em anos-luz: o que a luz percorre num ano – quase dez trilhões de quilômetros.",
 "talk_galaxies_4": "A grande galáxia mais próxima, Andrômeda, fica a dois milhões e meio de anos-luz. De um lugar escuro dá para ver a olho nu como uma manchinha tênue.",
 "close_galaxies_1": "E a Via Láctea é só uma de talvez dois trilhões de galáxias no universo que conseguimos ver.",
 "talk_big_bang_1": "Há cerca de 13,8 bilhões de anos, todo o universo que conseguimos ver estava apertado, incrivelmente quente e denso. Desde então expande-se e arrefece.",
 "opt_about_14_billion": "cerca de 14 bilhões de anos",
 "step_why_universe_age": "Cerca de 13,8 bilhões de anos. A Terra tem cerca de 4,5 bilhões de anos – um terço disso.",
 "close_big_bang_1": "Quando você olha para Andrômeda, vê luz que saiu de lá há dois milhões e meio de anos. Olhar para longe é olhar para o passado.",
 "talk_exoplanets_2": "Eles são pequenos e fracos demais para aparecer ao lado da estrela brilhante. A maioria é encontrada porque a estrela fica um pouquinho mais fraca toda vez que um planeta passa na frente dela, ou porque a estrela balança um pouco quando o planeta a puxa.",
 "opt_photo_easy": "é só tirar uma foto do planeta",
 "q_sky_address": "O que os astrônomos usam como endereço de uma estrela no céu: {first} ou {second}?",
 "talk_how_computed_2": "Ela conhece as órbitas dos planetas como longas séries de números calculadas por astrônomos – modelos como o VSOP87 – e soma onde cada planeta está no momento em que você pergunta.",
 "talk_light_pollution_1": "Numa cidade, os postes de luz e os letreiros iluminados fazem o céu brilhar, e a maioria das estrelas desaparece.",
 "talk_light_pollution_3": "Os olhos também precisam de tempo: levam cerca de vinte minutos no escuro até verem as estrelas fracas. Uma olhada num celular brilhante e você começa tudo de novo – a luz vermelha é mais suave para eles.",
 "topic_myth_fact": "mito ou fato",
 "talk_myth_fact_2": "Eu falo uma coisa, e você me diz: mito ou fato?",
 "opt_fact": "fato",
 "step_why_myth_sun_star": "Fato. O Sol é uma estrela perfeitamente normal – só parece muito maior porque está muito perto.",
 "step_why_myth_same_face": "Fato. A Lua dá uma volta em torno de si mesma a cada volta que dá na Terra, por isso é sempre a mesma face que fica virada para nós.",
 "step_why_myth_space_silent": "Fato. O som precisa de ar ou de outra coisa para viajar, e o espaço está quase vazio. Os estrondos dos filmes são acrescentados para dar emoção.",
 "step_why_myth_twinkle_air": "Fato. O ar em cima de nós se mexe o tempo todo e curva um pouco a luz das estrelas. Vistas do espaço, as estrelas não cintilam.",
 "q_myth_venus_hotter": "Vênus é mais quente do que Mercúrio, embora Mercúrio esteja mais perto do Sol. {first} ou {second}?",
 "step_why_myth_venus_hotter": "Fato. O ar espesso de dióxido de carbono de Vênus guarda o calor – lá estão mais de 460 graus, de dia e de noite.",
 "step_why_myth_north_star_brightest": "Mito. A Polar tem um brilho bastante normal. É famosa porque fica parada a norte, não porque brilhe mais – essa é Sirius.",
 "step_why_myth_old_light": "Fato. A luz viajou durante anos, às vezes milhares de anos. Você está olhando para o passado.",
 "sign_astrology": "Os horóscopos são baseados nos signos do zodíaco. É uma tradição antiga que muita gente conhece e curte, mas não é ciência: as estrelas não decidem quem você é nem o que vai acontecer com você.",
 "title_find": "Encontre no céu",
 "find_intro_now": "Vamos lá fora encontrar alguma coisa no céu agora mesmo.",
 "find_intro_later": "Hoje à noite às {time}, quando estiver escuro, você pode ir lá fora encontrar isto.",
 "find_eyes": "Fique num lugar escuro, longe das luzes, e dê aos seus olhos uns minutos para se acostumarem ao escuro.",
 "find_nothing": "Hoje à noite não tem muita coisa fácil de encontrar. Tente outra noite – e me pergunte o que tem no céu.",
 "find_moon": "Primeiro a Lua: olhe {height} {dir}.",
 "find_figure": "E depois {con}: olhe {height} {dir}.",
 "find_found_q": "Você encontrou?",
 "find_hint_figure": "Procure primeiro as estrelas mais brilhantes nessa direção e depois o desenho entre elas. O mapa do céu pode ajudar – é só me pedir para mostrar.",
 "find_done": "Esse é o céu de hoje à noite. Boa observação!",
 "talk_star_lives_1": "As estrelas nascem em nuvens enormes de gás e poeira. Onde a nuvem é mais densa, a gravidade junta tudo até que o centro fica tão quente que a estrela começa a brilhar.",
 "hint_star_lives": "Pense no peso do Sol comparado com as maiores estrelas.",
 "close_star_lives_1": "O ferro do seu sangue e o cálcio dos seus ossos foram feitos em estrelas que morreram muito antes de o Sol nascer. Você é feito de poeira de estrelas.",
 "talk_galaxies_2": "Numa noite escura, você vê a Via Láctea como uma faixa pálida atravessando o céu. Essa faixa é a luz de bilhões de estrelas, longe demais para ver uma por uma.",
 "step_why_milky_way_stars": "Centenas de bilhões. A olho nu você vê no máximo uns milhares numa noite escura – uma parte minúscula.",
 "hint_galaxies": "Pense em até onde a luz pode chegar num ano inteiro.",
 "talk_black_holes_1": "Um buraco negro é um lugar onde tem tanta matéria espremida que a gravidade não deixa sair nada – nem a luz.",
 "talk_black_holes_3": "Em 2019, o Event Horizon Telescope – radiotelescópios do mundo todo trabalhando juntos – mostrou a primeira imagem da sombra de um buraco negro: um centro escuro com um anel de gás quente e brilhante em volta.",
 "opt_shadow": "a sombra escura dele com gás brilhante em volta",
 "step_why_bh_picture": "A sombra com o gás brilhante em volta. Ninguém consegue ver dentro de um buraco negro – não sai luz nenhuma de lá.",
 "hint_black_holes": "O que a palavra negro diz sobre a luz?",
 "close_black_holes_1": "Se o Sol fosse trocado por um buraco negro com o mesmo peso, a Terra continuaria girando em volta dele do mesmo jeito – só que estaria escuro e frio.",
 "q_expanding": "O que é verdade sobre o universo: {first} ou {second}?",
 "opt_getting_bigger": "está ficando maior",
 "step_why_expanding": "Está ficando maior. As galáxias se afastam umas das outras porque o espaço entre elas se estica.",
 "hint_big_bang": "Pense nas galáxias que se afastam de nós.",
 "opt_planet_other_star": "um planeta em volta de outra estrela",
 "step_why_exo_what": "Um planeta em volta de uma estrela que não é o Sol – exo quer dizer fora.",
 "opt_star_dims": "a estrela fica um pouco mais fraca quando o planeta passa na frente",
 "step_why_exo_found": "A estrela fica um pouco mais fraca quando o planeta passa na frente. O planeta em si é fraco demais para aparecer ao lado da estrela.",
 "close_exoplanets_1": "Quem sabe alguém encontre sinais de vida em um deles enquanto você estiver vivo.",
 "talk_star_signs_3": "A astrologia diz que os signos contam como você é e o que vai acontecer. É uma tradição antiga, e muita gente curte o horóscopo – mas não é ciência. Quando foi testada, as estrelas não disseram nada sobre as pessoas.",
 "q_sign_matches": "O seu signo do calendário sempre combina com a constelação onde o Sol estava quando você nasceu: {first} ou {second}?",
 "step_why_sign_matches": "Não – quase sempre é a constelação do lado, porque o céu deslizou desde que os signos ganharam nome. Me pergunte «onde está o Sol entre as estrelas?» que eu te digo a de hoje.",
 "step_why_astrology_science": "Não. É uma tradição e uma crença, e você pode curtir à vontade. Mas nos testes, os signos não conseguiram dizer nada de verdadeiro sobre as pessoas.",
 "hint_star_signs": "Pense no eixo da Terra, que oscila devagar.",
 "talk_sky_coordinates_1": "Cada estrela tem um endereço no céu: ascensão reta e declinação – uma espécie de longitude e latitude no próprio céu.",
 "talk_sky_coordinates_2": "Onde você vê a estrela do seu quintal é, em vez disso, altura e direção: quantos graus acima do horizonte e para que lado. Isso muda durante a noite enquanto a Terra gira.",
 "talk_sky_coordinates_3": "A sua mão é uma régua: um punho com o braço esticado cobre cerca de dez graus, um dedo cerca de um. Do horizonte até bem em cima da cabeça são noventa graus.",
 "talk_sky_coordinates_4": "Com um binóculo, você começa numa estrela brilhante que conhece e vai pulando de estrela em estrela até o que está procurando. É assim que a maioria se orienta.",
 "opt_street_address": "a direção a partir da sua casa",
 "step_why_sky_address": "Ascensão reta e declinação. Elas são as mesmas para uma estrela onde quer que você esteja, enquanto a direção e a altura mudam com o lugar e a hora.",
 "hint_sky_coordinates": "Estique o braço e olhe.",
 "close_sky_coordinates_1": "Da próxima vez que eu disser que algo está a meia altura, são uns quatro ou cinco punhos acima do horizonte.",
 "talk_how_computed_1": "Eu não procuro nada na internet. Eu calculo o céu aqui no aparelho, com uma pequena biblioteca chamada Astronomy Engine.",
 "talk_how_computed_3": "Depois calculo onde você veria o planeta do seu lugar: a rotação da Terra, a inclinação, e até o jeito como o ar curva a luz perto do horizonte.",
 "talk_how_computed_4": "As estrelas vêm do Yale Bright Star Catalogue, e as constelações fomos nós que desenhamos.",
 "q_where_from": "Como eu sei onde estão os planetas: {first} ou {second}?",
 "step_why_where_from": "Calculo a partir das órbitas deles, aqui mesmo. Por isso funciona sem internet, e nada sobre onde você está sai do aparelho.",
 "step_why_how_exact": "Cerca de um minuto de arco – um trinta avos da largura da Lua. Eu arredondo quando te digo, porque «baixo a sudoeste» é mais fácil de usar lá fora.",
 "hint_how_computed": "Pense no que acontece quando não tem internet.",
 "talk_light_pollution_2": "Debaixo de um céu bem escuro dá para ver uns milhares de estrelas e a Via Láctea. Numa cidade grande, talvez umas poucas dezenas.",
 "q_stars_city": "Numa cidade dá para ver {first} ou {second} estrelas?",
 "q_dark_eyes": "Quanto tempo os olhos levam para se acostumar ao escuro: {first} ou {second}?",
 "hint_light_pollution": "Pense numa noite no campo e em outra na cidade.",
 "talk_myth_fact_1": "Fala-se muita coisa sobre o espaço. Algumas são verdade, e outras são mitos.",
 "hint_myth_fact": "Pense se pode mesmo ser assim.",
 "q_myth_great_wall": "Dá para ver a Grande Muralha da China da Lua. {first} ou {second}?",
 "q_myth_same_face": "A Lua sempre mostra a mesma face para nós. {first} ou {second}?",
 "q_myth_sign_personality": "O seu signo decide como você é. {first} ou {second}?",
 "q_myth_black_hole_vacuum": "Os buracos negros sugam tudo em volta como um aspirador de pó. {first} ou {second}?",
 "step_why_myth_black_hole_vacuum": "Mito. Longe de um buraco negro, ele puxa igual a uma estrela com o mesmo peso. As coisas podem girar em volta dele sem problema – é preciso chegar muito perto para cair dentro.",
 "q_myth_old_light": "Quando você olha para uma estrela, vê a estrela como ela era muito tempo atrás. {first} ou {second}?",
 "close_myth_fact_1": "Boa! Sempre vale a pena perguntar: como a gente sabe disso?"
})
F.update({
 "sign.intent": [
  "qual é o meu signo",
  "que signo é agora",
  "onde está o sol entre as estrelas",
  "em que constelação está o sol",
  "me fala dos signos do zodíaco",
  "qual é o signo do zodíaco agora"
 ],
 "find.intent": [
  "o que eu posso encontrar no céu hoje à noite",
  "vamos lá fora encontrar alguma coisa no céu",
  "me ajuda a encontrar alguma coisa no céu",
  "o que eu devo procurar hoje à noite",
  "vamos ver as estrelas"
 ],
 "topic_how_computed.voc": [
  "como você calcula o céu",
  "como você calcula",
  "astronomy engine"
 ],
 "opt_street_address.voc": [
  "a direção a partir da sua casa",
  "direção",
  "casa"
 ]
})

# every way of asking for the star sign is also heard as the question
F["q_sun_sign.voc"] = list(dict.fromkeys(F["q_sun_sign.voc"] + F["sign.intent"]))
# horoscopes are the horoscope skill's – the star sign question never takes them
F["q_sun_sign.voc"] = [x for x in F["q_sun_sign.voc"] if "horo" not in x]


# NASA pictures and the calm starry screen – machine translated from English, not reviewed
TJ.update({
 "picture_blue_marble": "Aqui está a Terra, do jeito que os astronautas da Apollo 17 viram a caminho da Lua.",
 "picture_earthrise": "Aqui a Terra nasce sobre a Lua, vista da Apollo 8 – as primeiras pessoas a dar a volta na Lua.",
 "picture_pale_blue_dot": "Aquele pontinho na faixa de luz é a Terra, vista pela Voyager 1 a seis bilhões de quilômetros.",
 "picture_earth_mars": "Aqui estão a Terra e Marte lado a lado, na mesma escala. Marte tem mais ou menos metade da largura.",
 "picture_by": "Imagem: {credit}",
 "calm_start": "Este é o céu em cima de você agora. Ele gira devagar, igual ao de verdade. Diga pare quando quiser tirar.",
 "calm_no_screen": "O céu estrelado precisa de uma tela, e este aparelho não tem."
})
F.update({"calm.intent": ["me mostra o céu estrelado", "mostra o céu noturno", "céu estrelado", "coloca as estrelas na tela"]})


# Milestone 5: the space station – machine translated from English, not reviewed
TJ.update({
 "title_iss": "A estação espacial",
 "iss_off": "Eu consigo encontrar a Estação Espacial Internacional, mas para isso preciso baixar a órbita dela da internet uma vez por dia, e isso está desligado. Um adulto pode ligar no painel de controle, no professor do espaço.",
 "iss_no_orbit": "Não consegui baixar a órbita da estação espacial agora – talvez não tenha internet. Tente mais tarde.",
 "iss_none": "Nos próximos {days} dias não dá para ver a estação espacial daqui: ela passa de dia ou na sombra da Terra. Me pergunte de novo daqui a uns dias.",
 "iss_pass": "Você pode ver a Estação Espacial Internacional às {time} {day}.",
 "iss_path": "Ela aparece {from_dir}, atravessa o céu {height} e some {to_dir}. Leva cerca de {length}.",
 "iss_look": "Ela parece uma estrela brilhante se movendo devagar pelo céu – não pisca. Moram astronautas a bordo.",
 "iss_more": "Ela passa mais {n} vezes nos próximos {days} dias."
})
F.update({"q_iss.voc": ["estação espacial", "a estação espacial", "a iss", "iss", "quando eu posso ver a estação espacial", "quando passa a estação espacial", "dá para ver a estação espacial hoje à noite", "onde está a estação espacial"], "iss.intent": ["quando eu posso ver a estação espacial", "quando passa a estação espacial", "dá para ver a estação espacial hoje à noite", "onde está a estação espacial"]})
PANEL.update({"space.iss": "A Estação Espacial Internacional", "space.iss.hint": "Encontrar as passagens da estação espacial. Baixa a órbita da estação do CelesTrak (celestrak.org) uma vez por dia – nada sobre este aparelho ou o local é enviado – e o pedido aparece no registro de rede. Desligado no início."})
TJ["iss_one_more"] = "Ela passa mais uma vez nos próximos {days} dias."


# Milestone 6: what's happening in the sky – machine translated from English, not reviewed
TJ.update({
 "title_events": "O que acontece no céu",
 "events_intro": "É isto que acontece no céu nos próximos {days} dias.",
 "events_none": "Nos próximos {days} dias não acontece nada de especial no céu – mas os planetas e a Lua sempre valem uma olhada.",
 "ev_opposition": "{Day}, {Planet} está bem na frente do Sol: dá para ver a noite toda e ele brilha mais do que no resto do ano.",
 "ev_elong_evening": "{Day}, {Planet} está o mais longe possível do Sol: é fácil de ver baixo, a oeste, depois do pôr do sol.",
 "ev_elong_morning": "{Day}, {Planet} está o mais longe possível do Sol: é fácil de ver baixo, a leste, antes do nascer do sol.",
 "ev_pair": "{Day}, {Planet} e {other} estão bem juntos no céu – a apenas {deg} graus.",
 "ev_moon_near": "{Day}, a Lua está bem do lado de {Planet}.",
 "ev_supermoon": "{Day}, a lua cheia é uma superlua – mais perto do que o normal, a cerca de {km} quilômetros, e um pouco maior e mais brilhante.",
 "ev_equinox": "{Day} é o equinócio: o dia e a noite duram o mesmo em toda a Terra.",
 "ev_solstice_long": "{Day} é o solstício e o dia mais longo do ano aqui.",
 "ev_solstice_short": "{Day} é o solstício e o dia mais curto do ano aqui – depois os dias ficam maiores.",
 "ev_eclipse_moon": "{Day} tem um eclipse da Lua que dá para ver daqui – me pergunte sobre eclipses para saber mais.",
 "ev_eclipse_sun": "{Day} tem um eclipse do Sol que dá para ver daqui – nunca olhe direto para o Sol. Me pergunte sobre eclipses para saber mais.",
 "ev_shower": "{Day}, as estrelas cadentes das {shower} estão no auge."
})
F.update({"q_events.voc": ["o que acontece no céu este mês", "o que vai acontecer no céu", "alguma coisa legal no céu", "eventos no céu"], "events.intent": ["o que acontece no céu este mês", "o que vai acontecer no céu", "alguma coisa legal no céu", "eventos no céu"]})


# Milestone 6: launches, people in space, live and the probes – machine translated from English, not reviewed
TJ.update({
 "title_launches": "Lançamentos e pousos",
 "title_people": "Quem está no espaço",
 "title_live": "Ao vivo do espaço",
 "title_probes": "As sondas lá fora",
 "news_off": "Posso te contar sobre lançamentos, pousos e quem está no espaço, mas preciso buscar isso na internet, e isso está desligado. Um adulto pode ligar no painel de controle, no Professor do espaço.",
 "news_no_net": "Não consegui buscar notícias do espaço agora – talvez não tenha internet. Tente de novo mais tarde.",
 "news_source": "Da Launch Library 2 da The Space Devs.",
 "launch_exact": "{Day} às {time}, um {rocket} decola de {where} com {mission}.",
 "launch_day": "{Day}, um {rocket} deve decolar de {where} com {mission} – o horário ainda não foi definido.",
 "launch_crewed": "Tem gente a bordo!",
 "happening": "{Day}: {name}.",
 "people_count": "Agora tem {n} pessoas no espaço.",
 "people_iss": "Na Estação Espacial Internacional: {names}.",
 "people_tiangong": "Na estação espacial chinesa Tiangong: {names}.",
 "live_now": "Ao vivo agora: {name}.",
 "live_next": "A próxima transmissão ao vivo é {Day} às {time}: {name}.",
 "live_none": "Não sei de nada transmitido ao vivo do espaço nos próximos dias.",
 "live_where": "Você pode ver as transmissões na internet, por exemplo no NASA+ ou nos canais de YouTube das agências espaciais.",
 "probes_off": "Posso te dizer a que distância estão a Voyager e as outras sondas, mas preciso pedir isso para a NASA uma vez por dia, e isso está desligado. Um adulto pode ligar no painel de controle. Marte eu consigo calcular sozinho:",
 "probes_no_net": "Não consegui saber onde estão as sondas agora – talvez não tenha internet. Tente de novo mais tarde.",
 "probes_more": "Tem mais lá fora – me pergunte sobre a Juice, a Psyche, a sonda solar Parker ou o telescópio James Webb.",
 "probe_where": "{probe} está a {dist} da Terra – os sinais de rádio dela levam {light} para chegar até nós.",
 "probe_mars": "Marte está agora a {dist} da Terra. Lá andam os robôs Perseverance e Curiosity, e os sinais de rádio deles levam {light} para chegar até nós.",
 "probe_voyager_1_what": "A Voyager 1 foi lançada em 1977. É a coisa mais distante que o ser humano já fez, e já saiu da bolha do Sol.",
 "probe_voyager_2_what": "A Voyager 2 também foi lançada em 1977. É a única sonda que visitou Urano e Netuno.",
 "probe_new_horizons_what": "A New Horizons passou por Plutão em 2015 e tirou as primeiras fotos de perto.",
 "probe_europa_clipper_what": "A Europa Clipper foi lançada em 2024. Ela está indo para Europa, uma lua de Júpiter com um oceano embaixo do gelo.",
 "probe_juice_what": "A Juice é a sonda europeia para as luas geladas de Júpiter. Foi lançada em 2023.",
 "probe_psyche_what": "A Psyche está indo para um asteroide que talvez seja de metal. Foi lançada em 2023.",
 "probe_parker_what": "A sonda solar Parker passa mais perto do Sol do que qualquer coisa antes dela – e mais rápido do que tudo que o ser humano já fez.",
 "dist_billion": "{n} bilhões de quilômetros",
 "dist_million": "{n} milhões de quilômetros"
})
F.update({"q_launches.voc": ["lançamento de foguete", "lançamentos", "próximo lançamento", "pousos", "caminhada espacial", "notícias do espaço"], "q_live.voc": ["nasa tv", "nasa ao vivo", "ao vivo do espaço"], "launches.intent": ["quando é o próximo lançamento de foguete", "o que está acontecendo no espaço", "me fale de lançamentos de foguetes", "tem alguma caminhada espacial"], "live.intent": ["o que está passando na nasa tv", "tem alguma coisa ao vivo do espaço", "o que a nasa está transmitindo"]})
PANEL.update({"space.news": "Lançamentos, pousos e quem está no espaço", "space.news.hint": "Busca lançamentos de foguetes, pousos, caminhadas espaciais, transmissões ao vivo e quem está no espaço na Launch Library 2 (thespacedevs.com) e guarda por algumas horas – nada sobre este aparelho ou o local é enviado, e os pedidos aparecem no registro de rede. Desligado no começo.", "space.probes.hint": "Busca uma vez por dia a distância da Voyager e das outras sondas no Horizons da NASA/JPL (ssd.jpl.nasa.gov) – nada sobre este aparelho ou o local é enviado, e os pedidos aparecem no registro de rede. Desligado no começo.", "space.probes": "As sondas lá fora"})

# every sentence of the intent files is also heard as the question itself
for _v, _i in (("q_launches.voc", "launches.intent"), ("q_people.voc", "people.intent"),
               ("q_live.voc", "live.intent"), ("q_probes.voc", "probes.intent")):
    F[_v] = F[_v] + [x for x in F[_i] if x not in F[_v]]
