"""مولّد تلقائياً — مكتبة icd9cms لـ APL.

مكتبة icd9cms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icd9cms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICD9CMS_FUNCS = {
    "يكد_9_كمس_يكد_9_سكراب": "icd9cms.icd9.scrape",
    "يكد_9_كمس_يكد_9_سيرتش": "icd9cms.icd9.search",
    "يكد_9_كمس_يكد_9_نود": "icd9cms.icd9.Node",
    "يكد_9_كمس_يكد_9_نود_انسيستورس": "icd9cms.icd9.Node.ancestors",
    "يكد_9_كمس_يكد_9_نود_ديسيندانتس": "icd9cms.icd9.Node.descendants",
}

ICD9CMS_CONSTS = {
}

IMPORT_MODULES = ['icd9cms', 'icd9cms.icd9']
IMPORT_CHECK = r"(?<![\w.])(?:icd9cms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICD9CMS_HELP = [
    "# icd9cms - مكتبة icd9cms للغة APL",
]

_ICD9CMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icd9cms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICD9CMS_CONSTS:
        return ICD9CMS_CONSTS[word]
    if word in ICD9CMS_FUNCS:
        return ICD9CMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICD9CMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICD9CMS_TOKEN.sub(_icd9cms_replace, text)
