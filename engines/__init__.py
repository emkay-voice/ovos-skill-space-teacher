"""The Space Teacher's lessons: talks about the sky and space, with small
questions the teacher explains – and two engines that make questions from
numbers and facts.

Every lesson is teacher-core's Talk (docs/talk.md): a few calm sentences,
some small questions, and the teacher says what is right and why, whatever
was chosen. Only that a topic was gone through is kept.

* **Level 1 – "The Sun, the Moon and the stars"** (about 4–8 years): day and
  night, the Moon's phases, the planets in order, stars are suns.
* **Level 2 – "The solar system and the sky"** (about 9–12 years): the
  planets, moons, asteroids and comets; the seasons; eclipses; shooting
  stars; constellations and their stories; spaceflight.
* **"How big? How far?"** (``how_big``) – questions made from real numbers
  (NUMBERS, from NASA's planetary fact sheets): how many Earths fit in the
  Sun, how long light takes from the Sun, how old you would be on Mars.
* **"Which planet?"** (``which_planet``) – a clue, and three planets to
  choose from.
* **Level 3 – "The universe"** (about 13+): the lives of the stars,
  galaxies and light years, black holes, the Big Bang, exoplanets, and star
  signs – astronomy, with astrology kindly but clearly a tradition.
* **Level 4 – for grown-ups and the curious**: finding your way in the sky,
  how the teacher works out the sky, light pollution.
* **"Myth or fact?"** (``myth_fact``) – a sentence people often hear, and
  whether it's true.

The words are in locale/; an engine knows only ids.
"""
import random

from ovos_teacher_core.engine import BOTH, CHOICE, Engine, Level, Param, Problem, Step

PLANETS = ("mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune")

#: topic -> question -> (what is right, the other choice)
QUESTIONS = {
    # ---- level 1: the Sun, the Moon and the stars ----
    "day_night": {
        "who_moves": ("earth_spins", "sun_moves"),
        "one_turn": ("one_day", "one_year"),
    },
    "moon_phases": {
        "moon_light": ("from_sun", "own_light"),
        "full_to_full": ("about_month", "one_week"),
    },
    "planets_order": {
        "closest_planet": ("mercury", "neptune"),
        "our_planet": ("earth", "mars"),
    },
    "stars_suns": {
        "what_star": ("far_sun", "small_lamp"),
        "north_star": ("stays", "moves"),
    },
    # ---- level 2: the solar system and the sky ----
    "solar_system": {
        "jupiter_made": ("gas", "rock"),
        "comet_tail": ("ice_dust", "fire"),
    },
    "seasons": {
        "why_summer": ("tilt", "closer"),
        "south_summer": ("true", "false"),
    },
    "eclipses": {
        "lunar_when": ("full_moon", "new_moon"),
        "solar_look": ("eclipse_glasses", "sunglasses"),
    },
    "shooting_stars": {
        "are_stars": ("dust", "real_stars"),
        "how_high": ("about_100_km", "in_the_garden"),
    },
    "constellations": {
        "close_together": ("far_apart", "close"),
        "find_north": ("pointer_stars", "brightest_star"),
    },
    "spaceflight": {
        "mars_drivers": ("robots", "astronauts"),
        "iss_round": ("ninety_minutes", "one_day"),
    },
    # ---- level 3: the universe ----
    "star_lives": {
        "star_born": ("in_clouds", "from_planets"),
        "sun_end": ("white_dwarf", "black_hole"),
    },
    "galaxies": {
        "light_year": ("a_distance", "a_time"),
        "milky_way_stars": ("hundreds_of_billions", "a_few_thousand"),
    },
    "black_holes": {
        "bh_light": ("false", "true"),
        "bh_picture": ("shadow", "inside"),
    },
    "big_bang": {
        "universe_age": ("about_14_billion", "about_6000"),
        "expanding": ("getting_bigger", "staying_same"),
    },
    "exoplanets": {
        "exo_what": ("planet_other_star", "new_star"),
        "exo_found": ("star_dims", "photo_easy"),
    },
    "star_signs": {
        "sign_matches": ("false", "true"),
        "astrology_science": ("false", "true"),
    },
    # ---- level 4: for grown-ups and the curious ----
    "sky_coordinates": {
        "sky_address": ("ra_dec", "street_address"),
        "fist_degrees": ("ten_degrees", "one_degree"),
    },
    "how_computed": {
        "where_from": ("calculates", "internet"),
        "how_exact": ("arcminute", "rough"),
    },
    "light_pollution": {
        "stars_city": ("fewer", "more"),
        "dark_eyes": ("twenty_minutes", "one_second"),
    },
}

TALKS_1 = ["day_night", "moon_phases", "planets_order", "stars_suns"]
TALKS_2 = ["solar_system", "seasons", "eclipses", "shooting_stars", "constellations", "spaceflight"]
TALKS_3 = ["star_lives", "galaxies", "black_holes", "big_bang", "exoplanets", "star_signs"]
TALKS_4 = ["sky_coordinates", "how_computed", "light_pollution"]

#: the real numbers "How big? How far?" is made from (NASA planetary fact sheets)
NUMBERS = {
    "sun_diameter_km": 1_392_700, "earth_diameter_km": 12_742, "jupiter_diameter_km": 139_820,
    "moon_distance_km": 384_400, "sun_distance_km": 149_600_000, "light_km_s": 299_792,
    "mars_year_days": 687, "earth_year_days": 365.25,
}

#: how_big: question -> (the right choice, the other two)
HOW_BIG = {
    "earths_in_sun": ("a_million", ("a_thousand", "a_billion")),
    "jupiter_earths": ("eleven", ("two", "a_hundred")),
    "walk_moon": ("nine_years", ("nine_days", "nine_hundred_years")),
    "light_sun": ("eight_minutes", ("eight_seconds", "eight_hours")),
    "light_moon": ("one_second", ("one_minute", "one_hour")),
    "moon_distance": ("km_384_thousand", ("km_384", "km_384_million")),
    "sun_distance": ("km_150_million", ("km_150_thousand", "km_150_billion")),
}

#: which_planet: clue -> the planet it is
CLUES = {
    "red": "mars", "rings": "saturn", "biggest": "jupiter", "home": "earth", "closest": "mercury", "hottest": "venus",
    "on_its_side": "uranus", "farthest": "neptune", "backwards": "venus", "volcano": "mars", "red_spot": "jupiter",
    "short_year": "mercury", "windy": "neptune", "would_float": "saturn",
}

#: myth_fact: statement -> "myth" or "fact"
MYTHS = {
    "dark_side": "myth", "great_wall": "myth", "seasons_distance": "myth", "sun_star": "fact",
    "same_face": "fact", "space_silent": "fact",
    "sign_personality": "myth", "black_hole_vacuum": "myth", "twinkle_air": "fact", "venus_hotter": "fact",
    "north_star_brightest": "myth", "old_light": "fact",
}

LEVEL = {**{t: 1 for t in TALKS_1}, **{t: 2 for t in TALKS_2}, **{t: 3 for t in TALKS_3},
         **{t: 4 for t in TALKS_4}}
#: level -> (grade_from, grade_to) on teacher-core's grade ladder
GRADES = {1: ("p4", "g2"), 2: ("g3", "g6"), 3: ("g7", "g10"), 4: ("a", "a")}


def numbers() -> dict:
    """The numbers the steps say, worked out once from NUMBERS."""
    n = NUMBERS
    ratio = n["sun_diameter_km"] / n["earth_diameter_km"]
    return {"sun_wide": round(ratio), "earths": round(ratio ** 3 / 100_000) / 10,
            "jupiter_wide": round(n["jupiter_diameter_km"] / n["earth_diameter_km"]),
            "walk_years": round(n["moon_distance_km"] / 5 / 24 / 365.25),
            "sun_minutes": int(n["sun_distance_km"] / n["light_km_s"] // 60),
            "sun_seconds": round(n["sun_distance_km"] / n["light_km_s"] % 60),
            "mars_year": round(n["mars_year_days"] / n["earth_year_days"], 2)}


def level_for(grade: str) -> int:
    """Level 4 for grown-ups, 3 from grade 7, 2 from grade 3, else 1."""
    from ovos_teacher_core.grades import GRADE_IDS
    i = GRADE_IDS.index(grade) if grade in GRADE_IDS else 0
    for level in (4, 3, 2):
        if i >= GRADE_IDS.index(GRADES[level][0]):
            return level
    return 1


def level_of(engine, grade: str):
    """The engine's level for a grade: the last one whose grade it has reached
    (the first one for the youngest)."""
    from ovos_teacher_core.grades import GRADE_IDS
    i = GRADE_IDS.index(grade) if grade in GRADE_IDS else 0
    reached = [lv for lv in engine.levels if GRADE_IDS.index(lv.grade) <= i]
    return reached[-1] if reached else engine.levels[0]


def _three(right, others, rng):
    choices = [right, *others]
    rng.shuffle(choices)
    return choices, {"first": choices[0], "second": choices[1], "third": choices[2], "answer": right}


class Questions(Engine):
    """One talk topic's questions. ``id`` is the topic."""
    voice_fit = BOTH

    def __init__(self, topic: str):
        self.id = topic
        self.grade_from, self.grade_to = GRADES[LEVEL[topic]]
        self.params = [Param("questions", "list", choices=list(QUESTIONS[topic]))]
        self.levels = [Level(f"level_{LEVEL[topic]}", self.grade_from, {"questions": list(QUESTIONS[topic])})]

    def make(self, params, rng):
        return self.problem(rng.choice(params["questions"]), rng)

    def problem(self, question: str, rng=None) -> Problem:
        right, other = QUESTIONS[self.id][question]
        if {right, other} == {"true", "false"}:
            choices = ["true", "false"]                  # always in that order
        else:
            choices = [right, other]
            if rng is not None and rng.random() < 0.5:
                choices.reverse()                        # the answer isn't always the first one
        return Problem(question=question, answer=right, kind=CHOICE, choices=choices,
                       data={"first": choices[0], "second": choices[1], "answer": right},
                       steps=[Step("why_" + question)], hints=[Step("hint_" + self.id)])


class HowBig(Engine):
    """"How big? How far?" – how many Earths fit in the Sun, how long light
    takes from the Sun, how old you'd be on Mars. Three choices, one right."""
    id = "how_big"
    voice_fit = BOTH
    grade_from, grade_to = "p4", "g6"
    params = [Param("questions", "list", choices=list(HOW_BIG) + ["mars_age"])]
    levels = [Level("level_1", "p4", {"questions": ["earths_in_sun", "jupiter_earths", "walk_moon"]}),
              Level("level_2", "g3", {"questions": ["light_sun", "light_moon", "moon_distance", "sun_distance",
                                                    "mars_age"]})]

    def make(self, params, rng):
        return self.problem(rng.choice(params["questions"]), rng)

    def problem(self, question: str, rng=None) -> Problem:
        rng = rng or random.Random()
        data = numbers()
        if question == "mars_age":
            age = rng.randint(6, 12)
            right = round(age / data["mars_year"])
            choices, picked = _three(right, (age, age * 2), rng)
            data["age"] = age
        else:
            right, others = HOW_BIG[question]
            choices, picked = _three(right, others, rng)
        data.update(picked)
        return Problem(question=question, answer=right, kind=CHOICE, choices=choices, data=data,
                       steps=[Step("why_" + question, data)], hints=[Step("hint_" + question, data)])


class WhichPlanet(Engine):
    """"Which planet?" – a clue about one planet, and three to choose from."""
    id = "which_planet"
    voice_fit = BOTH
    grade_from, grade_to = "p4", "g6"
    params = [Param("questions", "list", choices=list(CLUES))]
    levels = [Level("level_1", "p4", {"questions": ["red", "rings", "biggest", "home", "closest", "hottest"]}),
              Level("level_2", "g3", {"questions": ["on_its_side", "farthest", "backwards", "volcano", "red_spot",
                                                    "short_year", "windy", "would_float"]})]

    def make(self, params, rng):
        return self.problem(rng.choice(params["questions"]), rng)

    def problem(self, clue: str, rng=None) -> Problem:
        rng = rng or random.Random()
        right = CLUES[clue]
        choices, data = _three(right, rng.sample([p for p in PLANETS if p not in (right, "earth")], 2), rng)
        return Problem(question="planet_" + clue, answer=right, kind=CHOICE, choices=choices, data=data,
                       steps=[Step("why_planet_" + clue, data)], hints=[Step("hint_planet_" + clue, data)])


class MythFact(Engine):
    """"Myth or fact?" – a sentence people often hear, and whether it is true."""
    id = "myth_fact"
    voice_fit = BOTH
    grade_from, grade_to = "g3", "a"
    params = [Param("questions", "list", choices=list(MYTHS))]
    levels = [Level("level_2", "g3", {"questions": ["dark_side", "great_wall", "seasons_distance", "sun_star",
                                                    "same_face", "space_silent"]}),
              Level("level_3", "g7", {"questions": ["sign_personality", "black_hole_vacuum", "twinkle_air",
                                                    "venus_hotter", "north_star_brightest", "old_light"]})]

    def make(self, params, rng):
        return self.problem(rng.choice(params["questions"]), rng)

    def problem(self, statement: str, rng=None) -> Problem:
        choices = ["myth", "fact"]                       # always in that order
        data = {"first": choices[0], "second": choices[1], "answer": MYTHS[statement]}
        return Problem(question="myth_" + statement, answer=MYTHS[statement], kind=CHOICE, choices=choices,
                       data=data, steps=[Step("why_myth_" + statement, data)], hints=[Step("hint_myth_fact", data)])


TALKS = TALKS_1 + TALKS_2 + TALKS_3 + TALKS_4
#: level -> the order a learner goes through it – the engines among the talks
ORDER = {1: ["day_night", "moon_phases", "planets_order", "which_planet", "stars_suns", "how_big"],
         2: ["solar_system", "which_planet", "seasons", "eclipses", "myth_fact", "shooting_stars", "how_big",
             "constellations", "spaceflight"],
         3: ["star_lives", "galaxies", "myth_fact", "black_holes", "star_signs", "big_bang", "exoplanets"],
         4: ["sky_coordinates", "how_computed", "star_signs", "light_pollution", "black_holes", "big_bang",
             "myth_fact"]}
TOPICS = TALKS_1 + ["which_planet"] + TALKS_2 + ["how_big", "myth_fact"] + TALKS_3 + TALKS_4
#: how many questions one talk of an engine asks (it has more than that)
ASK = {"how_big": 4, "which_planet": 4, "myth_fact": 4}


def all_engines():
    return [Questions(t) for t in TALKS] + [HowBig(), WhichPlanet(), MythFact()]
