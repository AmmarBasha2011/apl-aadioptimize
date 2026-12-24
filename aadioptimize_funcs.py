"""مولّد تلقائياً — مكتبة aadioptimize لـ APL.

مكتبة aadioptimize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aadioptimize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AADIOPTIMIZE_FUNCS = {
    "اديوبتيميز_وبتيميز_باوندجريد": "aadioptimize.optimize.boundgreed",
    "اديوبتيميز_وبتيميز_ديستانك": "aadioptimize.optimize.distance",
    "اديوبتيميز_وبتيميز_كروسوفير": "aadioptimize.optimize.crossover",
    "اديوبتيميز_وبتيميز_موتاتيون": "aadioptimize.optimize.mutation",
    "اديوبتيميز_وبتيميز_مين": "aadioptimize.optimize.main",
    "اديوبتيميز_وبتيميز_ينيت_DE": "aadioptimize.optimize.initDE",
}

AADIOPTIMIZE_CONSTS = {
    "اديوبتيميز_وبتيميز_N": "aadioptimize.optimize.N",
}

IMPORT_MODULES = ['aadioptimize', 'aadioptimize.optimize']
IMPORT_CHECK = r"(?<![\w.])(?:aadioptimize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AADIOPTIMIZE_HELP = [
    "# aadioptimize - مكتبة aadioptimize للغة APL",
]

_AADIOPTIMIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aadioptimize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AADIOPTIMIZE_CONSTS:
        return AADIOPTIMIZE_CONSTS[word]
    if word in AADIOPTIMIZE_FUNCS:
        return AADIOPTIMIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AADIOPTIMIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AADIOPTIMIZE_TOKEN.sub(_aadioptimize_replace, text)
