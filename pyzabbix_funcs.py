"""مولّد تلقائياً — مكتبة pyzabbix لـ APL.

مكتبة pyzabbix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyzabbix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYZABBIX_FUNCS = {
    "بيزابيكس_ابي_زابيكس_API": "pyzabbix.api.ZabbixAPI",
    "بيزابيكس_ابي_زابيكس_API_ابي_فيرسيون": "pyzabbix.api.ZabbixAPI.api_version",
    "بيزابيكس_ابي_زابيكس_API_استثناء": "pyzabbix.api.ZabbixAPIException",
    "بيزابيكس_ابي_زابيكس_API_تشيك_اوثينتيكاتيون": "pyzabbix.api.ZabbixAPI.check_authentication",
    "بيزابيكس_ابي_زابيكس_API_دو_ريكويست": "pyzabbix.api.ZabbixAPI.do_request",
    "بيزابيكس_ابي_زابيكس_API_كونفيمبورت": "pyzabbix.api.ZabbixAPI.confimport",
    "بيزابيكس_ابي_زابيكس_API_لوجين": "pyzabbix.api.ZabbixAPI.login",
    "بيزابيكس_ابي_زابيكس_API_ميثود": "pyzabbix.api.ZabbixAPIMethod",
    "بيزابيكس_ابي_زابيكس_API_وبجيكت": "pyzabbix.api.ZabbixAPIObject",
    "بيزابيكس_ابي_زابيكس_API_وبجيكت_كلاس": "pyzabbix.api.ZabbixAPIObjectClass",
}

PYZABBIX_CONSTS = {
}

IMPORT_MODULES = ['pyzabbix', 'pyzabbix.api']
IMPORT_CHECK = r"(?<![\w.])(?:pyzabbix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYZABBIX_HELP = [
    "# pyzabbix - مكتبة pyzabbix للغة APL",
]

_PYZABBIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyzabbix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYZABBIX_CONSTS:
        return PYZABBIX_CONSTS[word]
    if word in PYZABBIX_FUNCS:
        return PYZABBIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYZABBIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYZABBIX_TOKEN.sub(_pyzabbix_replace, text)
