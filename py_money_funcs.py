"""مولّد تلقائياً — مكتبة py_money لـ APL.

مكتبة money للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية money، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_MONEY_FUNCS = {
    "موني_كورينسي_كورينسي": "money.currency.Currency",
    "موني_كورينسي_كورينسي_هيلبير": "money.currency.CurrencyHelper",
    "موني_كورينسي_كورينسي_هيلبير_ديسيمال_بريسيسيون_فور_كورينسي": "money.currency.CurrencyHelper.decimal_precision_for_currency",
    "موني_كورينسي_كورينسي_هيلبير_سوب_ونيت_فور_كورينسي": "money.currency.CurrencyHelper.sub_unit_for_currency",
    "موني_موني_موني": "money.money.Money",
    "موني_موني_موني_فروم_سوب_ونيتس": "money.money.Money.from_sub_units",
    "موني_موني_موني_فورمات": "money.money.Money.format",
    "موني_يكسيبتيونس_كورينسي_ميسماتش_خطأ": "money.exceptions.CurrencyMismatchError",
    "موني_يكسيبتيونس_ينفاليد_اماونت_خطأ": "money.exceptions.InvalidAmountError",
    "موني_يكسيبتيونس_ينفاليد_وبيراند_خطأ": "money.exceptions.InvalidOperandError",
}

PY_MONEY_CONSTS = {
    "موني_موني_ROUND_HALF_UP": "money.money.ROUND_HALF_UP",
}

IMPORT_MODULES = ['money', 'money.currency', 'money.exceptions', 'money.money']
IMPORT_CHECK = r"(?<![\w.])(?:money)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_MONEY_HELP = [
    "# py_money - مكتبة money للغة APL",
]

_PY_MONEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_money_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_MONEY_CONSTS:
        return PY_MONEY_CONSTS[word]
    if word in PY_MONEY_FUNCS:
        return PY_MONEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_MONEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_MONEY_TOKEN.sub(_py_money_replace, text)
