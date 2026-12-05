"""مولّد تلقائياً — مكتبة fastapi_etag لـ APL.

مكتبة fastapi_etag للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_etag، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_ETAG_FUNCS = {
    "فاستابي_يتاج_ديبيندينسي_أضف_استثناء_هاندلير": "fastapi_etag.dependency.add_exception_handler",
    "فاستابي_يتاج_ديبيندينسي_بريكونديتيون_فيليد": "fastapi_etag.dependency.PreconditionFailed",
    "فاستابي_يتاج_ديبيندينسي_ذاكرة_مؤقتة_هيت": "fastapi_etag.dependency.CacheHit",
    "فاستابي_يتاج_ديبيندينسي_هيدير_نوع": "fastapi_etag.dependency.HeaderType",
    "فاستابي_يتاج_ديبيندينسي_يتاج": "fastapi_etag.dependency.Etag",
    "فاستابي_يتاج_ديبيندينسي_يتاج_بريكونديتيون_فيليد_استثناء_هاندلير": "fastapi_etag.dependency.etag_precondition_failed_exception_handler",
    "فاستابي_يتاج_ديبيندينسي_يتاج_ذاكرة_مؤقتة_هيت_استثناء_هاندلير": "fastapi_etag.dependency.etag_cache_hit_exception_handler",
    "فاستابي_يتاج_ديبيندينسي_يتاج_هل_موديفيد": "fastapi_etag.dependency.Etag.is_modified",
    "فاستابي_يتاج_يكسامبل_جلب_هيلو_يتاج": "fastapi_etag.example.get_hello_etag",
    "فاستابي_يتاج_يكسامبل_هيلو": "fastapi_etag.example.hello",
}

FASTAPI_ETAG_CONSTS = {
}

IMPORT_MODULES = ['fastapi_etag', 'fastapi_etag.dependency', 'fastapi_etag.example']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_etag)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_ETAG_HELP = [
    "# fastapi_etag - مكتبة fastapi_etag للغة APL",
]

_FASTAPI_ETAG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_etag_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_ETAG_CONSTS:
        return FASTAPI_ETAG_CONSTS[word]
    if word in FASTAPI_ETAG_FUNCS:
        return FASTAPI_ETAG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_ETAG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_ETAG_TOKEN.sub(_fastapi_etag_replace, text)
