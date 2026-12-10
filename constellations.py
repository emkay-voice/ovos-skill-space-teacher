"""The constellation figures on the star map – our own lines, drawn between
stars by their Bayer names ("Alp UMa" is Dubhe), so no one else's line data
is used. The constellations themselves are the IAU's 88; which one a point in
the sky is in comes from Astronomy Engine (the IAU boundaries).

These are simple figures that are easy to find – the classic stick figures of
a school star chart, not any particular atlas. The zodiac's twelve are all
here, so the planets and the Sun always stand in one we draw.
"""

#: IAU abbreviation -> lines between Bayer names ("Alp And" may be used in Peg's square)
LINES = {
    "UMa": [("Eta", "Zet"), ("Zet", "Eps"), ("Eps", "Del"), ("Del", "Alp"), ("Alp", "Bet"), ("Bet", "Gam"),
            ("Gam", "Del")],
    "UMi": [("Alp", "Del"), ("Del", "Eps"), ("Eps", "Zet"), ("Zet", "Eta"), ("Eta", "Gam"), ("Gam", "Bet"),
            ("Bet", "Zet")],
    "Cas": [("Eps", "Del"), ("Del", "Gam"), ("Gam", "Alp"), ("Alp", "Bet")],
    "Cep": [("Alp", "Bet"), ("Bet", "Gam"), ("Gam", "Iot"), ("Iot", "Zet"), ("Zet", "Alp"), ("Alp", "Iot")],
    "Ori": [("Alp", "Gam"), ("Alp", "Zet"), ("Gam", "Del"), ("Del", "Eps"), ("Eps", "Zet"), ("Zet", "Kap"),
            ("Del", "Bet"), ("Alp", "Lam"), ("Gam", "Lam")],
    "Cyg": [("Alp", "Gam"), ("Gam", "Eta"), ("Eta", "Bet"), ("Del", "Gam"), ("Gam", "Eps")],
    "Lyr": [("Alp", "Zet"), ("Zet", "Del"), ("Del", "Gam"), ("Gam", "Bet"), ("Bet", "Zet")],
    "Aql": [("Gam", "Alp"), ("Alp", "Bet"), ("Alp", "Del"), ("Del", "Lam"), ("Del", "Zet")],
    "Leo": [("Alp", "Eta"), ("Eta", "Gam"), ("Gam", "Zet"), ("Zet", "Mu"), ("Mu", "Eps"), ("Gam", "Del"),
            ("Del", "Bet"), ("Bet", "The"), ("The", "Alp")],
    "Tau": [("Gam", "Del"), ("Del", "Eps"), ("Eps", "Bet"), ("Gam", "The"), ("The", "Alp"), ("Alp", "Zet")],
    "Gem": [("Alp", "Bet"), ("Alp", "Tau"), ("Tau", "Eps"), ("Eps", "Mu"), ("Bet", "Del"), ("Del", "Zet"),
            ("Zet", "Gam")],
    "CMa": [("Bet", "Alp"), ("Alp", "Del"), ("Del", "Eps"), ("Del", "Eta")],
    "CMi": [("Alp", "Bet")],
    "Sco": [("Bet", "Del"), ("Del", "Pi"), ("Del", "Sig"), ("Sig", "Alp"), ("Alp", "Tau"), ("Tau", "Eps"),
            ("Eps", "Mu"), ("Mu", "Zet"), ("Zet", "Eta"), ("Eta", "The"), ("The", "Iot"), ("Iot", "Kap"),
            ("Kap", "Lam")],
    "Boo": [("Alp", "Eps"), ("Eps", "Del"), ("Del", "Bet"), ("Bet", "Gam"), ("Gam", "Rho"), ("Rho", "Alp")],
    "CrB": [("Iot", "Eps"), ("Eps", "Gam"), ("Gam", "Alp"), ("Alp", "Bet"), ("Bet", "The")],
    "Per": [("Alp", "Del"), ("Alp", "Gam"), ("Alp", "Bet"), ("Del", "Eps"), ("Eps", "Zet")],
    "And": [("Alp", "Del"), ("Del", "Bet"), ("Bet", "Gam"), ("Bet", "Mu")],
    "Peg": [("Alp", "Bet"), ("Bet", "Alp And"), ("Alp And", "Gam"), ("Gam", "Alp"), ("Alp", "Zet"),
            ("Zet", "The"), ("The", "Eps")],
    "Aur": [("Alp", "Bet"), ("Bet", "The"), ("The", "Bet Tau"), ("Bet Tau", "Iot"), ("Iot", "Eps"), ("Eps", "Alp")],
    "Sgr": [("Gam", "Del"), ("Del", "Eps"), ("Eps", "Zet"), ("Zet", "Phi"), ("Phi", "Del"), ("Del", "Lam"),
            ("Lam", "Phi"), ("Phi", "Sig"), ("Sig", "Tau"), ("Tau", "Zet")],
    "Vir": [("Alp", "Gam"), ("Gam", "Eps"), ("Gam", "Eta"), ("Eta", "Bet")],
    "Lib": [("Alp", "Bet"), ("Bet", "Gam"), ("Alp", "Sig")],
    "Cnc": [("Alp", "Del"), ("Del", "Gam"), ("Gam", "Iot"), ("Del", "Bet")],
    "Ari": [("Alp", "Bet"), ("Bet", "Gam")],
    "Psc": [("Alp", "Omi"), ("Omi", "Eta"), ("Alp", "Nu"), ("Nu", "Ome"), ("Ome", "Iot"), ("Iot", "Gam")],
    "Aqr": [("Alp", "Bet"), ("Alp", "Gam"), ("Gam", "Zet"), ("Zet", "Eta"), ("Alp", "The"), ("The", "Lam"),
            ("Lam", "Del")],
    "Cap": [("Alp", "Bet"), ("Bet", "Psi"), ("Psi", "Ome"), ("Ome", "Zet"), ("Zet", "Del"), ("Del", "Gam"),
            ("Gam", "Alp")],
    "Cru": [("Alp", "Gam"), ("Bet", "Del")],
    "Cen": [("Alp", "Bet"), ("Bet", "Eps"), ("Eps", "Zet")],
}

#: the brightest stars with a name of their own (said the same in every language,
#: except the North Star, which has a name in each: name_star_polaris)
STARS = {"Alp CMa": "Sirius", "Alp Lyr": "Vega", "Alp Boo": "Arcturus", "Alp Aur": "Capella", "Bet Ori": "Rigel",
         "Alp CMi": "Procyon", "Alp Ori": "Betelgeuse", "Alp Aql": "Altair", "Alp Tau": "Aldebaran",
         "Alp Sco": "Antares", "Alp Vir": "Spica", "Bet Gem": "Pollux", "Alp Cyg": "Deneb", "Alp Leo": "Regulus",
         "Alp Gem": "Castor", "Alp UMi": "polaris", "Alp Cen": "Alpha Centauri", "Alp Per": "Mirfak",
         "Bet Per": "Algol", "Alp PsA": "Fomalhaut"}


def resolve(abbr: str, name: str) -> str:
    """"Alp" in UMa -> "Alp UMa"; "Alp And" stays."""
    return name if " " in name else f"{name} {abbr}"
