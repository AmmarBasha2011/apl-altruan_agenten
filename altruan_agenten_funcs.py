"""مولّد تلقائياً — مكتبة altruan_agenten لـ APL.

مكتبة altruan_agenten للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية altruan_agenten، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALTRUAN_AGENTEN_FUNCS = {
    "مكتبة_بروتوكول_جيتزت": "altruan_agenten.protokoll.jetzt",
    "مكتبة_بروتوكول_جيجينبروب": "altruan_agenten.protokoll.gegenprobe",
    "مكتبة_بروتوكول_دوكومينت": "altruan_agenten.protokoll.dokument",
    "مكتبة_بروتوكول_ساملونج": "altruan_agenten.protokoll.sammlung",
    "مكتبة_بروتوكول_ستاتوس_اوس_فيرجليتش": "altruan_agenten.protokoll.status_aus_vergleich",
    "مكتبة_بروتوكول_ستشلويسيل": "altruan_agenten.protokoll.schluessel",
    "مكتبة_بروتوكول_ستشون_فيرميركت": "altruan_agenten.protokoll.schon_vermerkt",
    "مكتبة_بروتوكول_فيرميركين": "altruan_agenten.protokoll.vermerken",
    "مكتبة_بروتوكول_فيرويرفين": "altruan_agenten.protokoll.verwerfen",
    "مكتبة_بروتوكول_كوت": "altruan_agenten.protokoll.quote",
    "مكتبة_بروتوكول_نيوي_كويل_يد": "altruan_agenten.protokoll.neue_quell_id",
    "مكتبة_ستشالتير_اكتيف": "altruan_agenten.schalter.aktiv",
    "مكتبة_ستشالتير_اوس_ومجيبونج": "altruan_agenten.schalter.aus_umgebung",
    "مكتبة_ستشالتير_جيتزت": "altruan_agenten.schalter.jetzt",
    "مكتبة_ستشالتير_ريجيستريرين": "altruan_agenten.schalter.registrieren",
    "مكتبة_ستشالتير_ساملونج": "altruan_agenten.schalter.sammlung",
    "مكتبة_ستشالتير_ستاند": "altruan_agenten.schalter.stand",
    "مكتبة_ستشالتير_كاتالوج": "altruan_agenten.schalter.katalog",
    "مكتبة_ستشالتير_كاتالوج_سيتزين": "altruan_agenten.schalter.katalog_setzen",
}

ALTRUAN_AGENTEN_CONSTS = {
    "مكتبة_بروتوكول_اسيندينج": "altruan_agenten.protokoll.ASCENDING",
    "مكتبة_بروتوكول_داتينبانك": "altruan_agenten.protokoll.DATENBANK",
    "مكتبة_بروتوكول_ستاتوس_فورجيستشلاجين": "altruan_agenten.protokoll.STATUS_VORGESCHLAGEN",
    "مكتبة_بروتوكول_ستاتوس_فيرورفين": "altruan_agenten.protokoll.STATUS_VERWORFEN",
    "مكتبة_بروتوكول_ستاتوس_كوريجيرت": "altruan_agenten.protokoll.STATUS_KORRIGIERT",
    "مكتبة_بروتوكول_ستاتوس_ويبيرنومين": "altruan_agenten.protokoll.STATUS_UEBERNOMMEN",
    "مكتبة_بروتوكول_كوليكتيون": "altruan_agenten.protokoll.COLLECTION",
    "مكتبة_ستشالتير_ART_اوفجاب": "altruan_agenten.schalter.ART_AUFGABE",
    "مكتبة_ستشالتير_ART_تيلستشريت": "altruan_agenten.schalter.ART_TEILSCHRITT",
    "مكتبة_ستشالتير_اسيندينج": "altruan_agenten.schalter.ASCENDING",
    "مكتبة_ستشالتير_داتينبانك": "altruan_agenten.schalter.DATENBANK",
    "مكتبة_ستشالتير_كوليكتيون": "altruan_agenten.schalter.COLLECTION",
}

IMPORT_MODULES = ['altruan_agenten', 'altruan_agenten.protokoll', 'altruan_agenten.schalter']
IMPORT_CHECK = r"(?<![\w.])(?:altruan_agenten)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALTRUAN_AGENTEN_HELP = [
    "# altruan_agenten - مكتبة altruan_agenten للغة APL",
]

_ALTRUAN_AGENTEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _altruan_agenten_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALTRUAN_AGENTEN_CONSTS:
        return ALTRUAN_AGENTEN_CONSTS[word]
    if word in ALTRUAN_AGENTEN_FUNCS:
        return ALTRUAN_AGENTEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALTRUAN_AGENTEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALTRUAN_AGENTEN_TOKEN.sub(_altruan_agenten_replace, text)
